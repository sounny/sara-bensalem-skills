"""Helpers for the Sara Bensalem skills MCP server.

Keeps tool-call validation, manifest-named wrappers, and schema clarifications
next to server.py. Skill scripts stay the source of the actual calculations.
"""

import os
import sys
import types
import html

UNIMPLEMENTED_JOURNEY_PRESETS = (
    "temperate_museum",
    "desert_sanctuary",
    "urban_courtyard",
)

CANVAS_FORMATS = (
    "LANDSCAPE_16_9",
    "DOUBLE_A3",
    "PORTRAIT_A4",
    "PRINT_MONOGRAPH",
)

# Older tool schemas used these names. They resolve to a real CanvasFormat.
CANVAS_FORMAT_ALIASES = {
    "SPREAD_A4_LANDSCAPE": "DOUBLE_A3",
    "SINGLE_A4_PORTRAIT": "PORTRAIT_A4",
}

LAYOUT_ARCHETYPES = (
    "THE_PASSPORT",
    "THE_CONSTRUCTIVE_PROOF",
    "THE_SPATIAL_ANATOMY",
    "THE_CARTOGRAPHIC_CONTEXT",
    "THE_ENVIRONMENTAL_ENGINE",
    "THE_TECTONIC_TRIPTYCH",
    "THE_PROCESS_MATRIX",
    "THE_SCENOGRAPHIC_SPREAD",
    "THE_URBAN_TERRITORY",
    "THE_TYPOGRAPHIC_INDEX",
)

MONOGRAPH_ASPECTS = ("16:9", "2:1", "1:1", "4:3", "a4_landscape")
MONOGRAPH_COLUMNS = (6, 8, 9, 10, 12, 16)

GRILL_PERSONAS = (
    "full",
    "technical",
    "recruiter",
    "spatial",
    "environmental",
    "visual",
    "constructive_lead",
    "constructive",
    "hiring_director",
    "hiring",
    "spatial_chair",
    "environmental_auditor",
    "visual_curator",
    "curator",
)

TOOL_ALIASES = {
    "extract_design_pdf": "extract_design_system_pdf",
    "compile": "compile_publication_monograph",
    "preflight_audit": "audit_publication_preflight",
}

SKILL_MCP_TOOLS = {
    "portfolio-monograph": [
        "compile_monograph_spread",
        "audit_portfolio",
        "list_portfolio_looks",
        "get_architectural_movement",
        "orchestrate_case_study",
        "portfolio_forensic_linter",
    ],
    "constructive-detail": ["build_1_20_wall_section"],
    "spatial-anatomy": ["validate_pmr_and_egress"],
    "bioclimatic-flows": ["calculate_bioclimatic_flows"],
    "interior-joinery": ["generate_1_5_joinery"],
    "grill-my-design": ["grill_my_design"],
    "spatial-choreography": [
        "model_spatial_journey",
        "generate_spatial_journey",
        "audit_courtyard_shading",
    ],
    "spatial-stitch": [
        "create_project",
        "get_project",
        "list_projects",
        "generate_spread_from_text",
        "edit_spreads",
        "generate_variants",
        "get_spread",
        "audit_spread",
        "generate_spatial_stitch_spread",
        "generate_monograph_spread",
        "audit_spatial_spread",
        "audit_monograph_spread",
    ],
    "design-md-extractor": [
        "extract_design_pdf",
        "extract_design_system_pdf",
        "extract_design_web",
        "extract_design_tokens",
        "prepare_stitch_payloads",
    ],
    "editorial-studio": [
        "compile",
        "compile_publication_monograph",
        "preflight_audit",
        "audit_publication_preflight",
    ],
}

EDIT_SPREADS_LIMITATION = (
    "The instruction was stored on the spread and stamped as a text annotation "
    "on the SVG. SpreadGenerator accepts a prompt but does not draw it, and it "
    "has no element editor, so geometric changes such as moving a plan between "
    "columns are not applied. svg_geometry_edited is false."
)


def tool_error(message, **details):
    payload = {"status": "error", "error": message}
    payload.update(details)
    return payload


def normalize_call(tool_name, arguments, tools):
    """Return (canonical_name, arguments, early_error)."""
    if not isinstance(tool_name, str) or not tool_name.strip():
        return None, None, tool_error(
            "Tool name must be a non-empty string.",
            available_tools=[t["name"] for t in tools],
        )
    if arguments is None:
        arguments = {}
    if not isinstance(arguments, dict):
        return None, None, tool_error(
            "Tool arguments must be a JSON object.",
            tool=tool_name,
            received_type=type(arguments).__name__,
        )
    names = [t["name"] for t in tools]
    if tool_name not in names:
        return None, None, tool_error(
            f"Tool '{tool_name}' not found.",
            tool=tool_name,
            available_tools=names,
        )
    return TOOL_ALIASES.get(tool_name, tool_name), arguments, None


def _present(arguments, keys):
    for key in keys:
        if key in arguments and arguments[key] is not None:
            return arguments[key]
    return None


def require_number(arguments, keys, label):
    if not any(key in arguments and arguments[key] is not None for key in keys):
        return None, tool_error(
            f"Missing required number '{label}'.",
            accepted_fields=list(keys),
        )
    raw = _present(arguments, keys)
    if isinstance(raw, bool) or not isinstance(raw, (int, float, str)):
        return None, tool_error(
            f"'{label}' must be a number.",
            received=raw if not isinstance(raw, (bytes, bytearray)) else repr(raw),
            accepted_fields=list(keys),
        )
    try:
        return float(raw), None
    except (TypeError, ValueError):
        return None, tool_error(
            f"'{label}' must be a number, got {raw!r}.",
            accepted_fields=list(keys),
        )


def optional_number(arguments, keys, label, default=None):
    if not any(key in arguments and arguments[key] is not None for key in keys):
        return default, None
    return require_number(arguments, keys, label)


def require_text(arguments, keys, label):
    raw = _present(arguments, keys)
    if not isinstance(raw, str) or not raw.strip():
        return None, tool_error(
            f"'{label}' is required and must be a non-empty string.",
            accepted_fields=list(keys),
        )
    return raw.strip(), None


def optional_int(arguments, keys, label, default, minimum=None, maximum=None):
    if not any(key in arguments and arguments[key] is not None for key in keys):
        return default, None
    number, err = require_number(arguments, keys, label)
    if err:
        return None, err
    if abs(number - round(number)) > 1e-9:
        return None, tool_error(f"'{label}' must be an integer, got {number}.")
    value = int(round(number))
    if minimum is not None and value < minimum:
        return None, tool_error(f"'{label}' must be >= {minimum}, got {value}.")
    if maximum is not None and value > maximum:
        return None, tool_error(f"'{label}' must be <= {maximum}, got {value}.")
    return value, None


def resolve_canvas_format(raw):
    if raw is None:
        return "LANDSCAPE_16_9", None, None
    if not isinstance(raw, str):
        return None, None, tool_error(
            "format must be a string.",
            received_type=type(raw).__name__,
            valid_formats=list(CANVAS_FORMATS),
            legacy_aliases=CANVAS_FORMAT_ALIASES,
        )
    name = raw.strip()
    if name in CANVAS_FORMATS:
        return name, None, None
    if name in CANVAS_FORMAT_ALIASES:
        return CANVAS_FORMAT_ALIASES[name], name, None
    return None, None, tool_error(
        f"Unknown canvas format '{name}'.",
        valid_formats=list(CANVAS_FORMATS),
        legacy_aliases=CANVAS_FORMAT_ALIASES,
        not_implemented=["SQUARE_1_1"],
    )


def reject_unimplemented_journey_preset(arguments):
    for key in ("preset", "sequence_name", "sequence"):
        raw = arguments.get(key)
        if isinstance(raw, str) and raw.strip().lower() in UNIMPLEMENTED_JOURNEY_PRESETS:
            return tool_error(
                (
                    f"Named journey preset '{raw.strip()}' is not implemented in "
                    "spatial_journey_matrix.py. That script only has DEFAULT_ZONES "
                    "and colon-delimited sequences "
                    "('Name:lux:dba:height_m:material:title,...')."
                ),
                field=key,
                unimplemented_presets=list(UNIMPLEMENTED_JOURNEY_PRESETS),
            )
    return None


def exception_result(tool_name, exc):
    message = f"{type(exc).__name__}: {exc}"
    hint = "Check the tool input schema and the path you passed."
    text = str(exc)
    if "No module named 'pydantic'" in text:
        hint = "Install pydantic (see mcp-server/requirements.txt) to run grill and spatial-stitch tools."
    elif "No module named 'fitz'" in text or "No module named 'pymupdf'" in text:
        hint = "Install PyMuPDF to run PDF extraction, portfolio audit, and preflight tools."
    elif "No module named 'PIL'" in text or "No module named 'pillow'" in text.lower():
        hint = "Install Pillow to run extract_design_tokens."
    elif "playwright" in text.lower():
        hint = (
            "extract_design_web needs the playwright package and a Chromium browser. "
            "The tool does not invent design tokens when the browser cannot run."
        )
    return tool_error(message, tool=tool_name, hint=hint)


def _insert_skill_path(skill_dir):
    skill_dir = os.path.abspath(skill_dir)
    conflicting = {
        "models",
        "critique_engine",
        "typologies",
        "render_traps",
        "redline_stamp",
        "spread_generator",
        "auditor",
        "variant_engine",
        "grid_system",
        "project_manager",
        "design_system",
        "exporters",
    }
    for name in list(sys.modules):
        if name not in conflicting:
            continue
        mod = sys.modules[name]
        mod_file = os.path.abspath(getattr(mod, "__file__", "") or "")
        if mod_file and not mod_file.startswith(skill_dir + os.sep):
            del sys.modules[name]
    if skill_dir in sys.path:
        sys.path.remove(skill_dir)
    sys.path.insert(0, skill_dir)
    return skill_dir


def _load_project_manager(stitch_dir):
    """Load ProjectManager even though project_manager.py omits typing imports.

    The class body annotates Dict/List/Optional. On Python 3.12 those
    annotations are evaluated at class definition, so a normal import raises
    NameError. The source is executed with the missing import prepended.
    The skill file itself is not modified.
    """
    _insert_skill_path(stitch_dir)
    module_name = "sara_stitch_project_manager"
    cached = sys.modules.get(module_name)
    if cached is not None and getattr(cached, "__stitch_dir__", None) == stitch_dir:
        return cached
    path = os.path.join(stitch_dir, "project_manager.py")
    with open(path, "r", encoding="utf-8") as handle:
        source = handle.read()
    if "typing" not in source:
        source = "from typing import Any, Dict, List, Optional\n" + source
    module = types.ModuleType(module_name)
    module.__file__ = path
    module.__package__ = ""
    module.__stitch_dir__ = stitch_dir
    sys.modules[module_name] = module
    exec(compile(source, path, "exec"), module.__dict__)
    return module


def _model_dump(obj):
    if hasattr(obj, "model_dump"):
        return obj.model_dump(mode="json")
    return obj.dict()


def _update_model(obj, changes):
    if hasattr(obj, "model_copy"):
        return obj.model_copy(update=changes)
    return obj.copy(update=changes)


def _stitch_storage(arguments, skills_dir):
    raw = arguments.get("storage_dir")
    if raw is None or raw == "":
        return os.path.join(skills_dir, "spatial-stitch", "data")
    if not isinstance(raw, str):
        return None
    return raw


def _passport_from_arguments(arguments, title, ProjectPassport):
    raw = arguments.get("passport")
    data = {}
    if raw is not None:
        if not isinstance(raw, dict):
            return None, tool_error("passport must be an object of ProjectPassport fields.")
        data.update(raw)
    if title and "title" not in data:
        data["title"] = title
    if arguments.get("location") and "location" not in data:
        data["location"] = arguments["location"]
    role = arguments.get("candidate_role") or arguments.get("role")
    if role and "candidate_role" not in data:
        data["candidate_role"] = role
    fields = getattr(ProjectPassport, "model_fields", None) or getattr(ProjectPassport, "__fields__", {})
    allowed = set(fields.keys())
    unknown = sorted(key for key in data.keys() if key not in allowed)
    # role is a documented alias of candidate_role, not a model field.
    unknown = [key for key in unknown if key != "role"]
    filtered = {key: value for key, value in data.items() if key in allowed}
    if "role" in data and "candidate_role" not in filtered:
        filtered["candidate_role"] = data["role"]
    try:
        passport = ProjectPassport(**filtered) if filtered else ProjectPassport()
    except Exception as exc:
        return None, tool_error(
            f"Could not build a ProjectPassport: {type(exc).__name__}: {exc}",
            unknown_fields=unknown,
            accepted_fields=sorted(allowed),
        ), unknown
    return passport, None, unknown


def _open_stitch(arguments, skills_dir):
    storage = _stitch_storage(arguments, skills_dir)
    if storage is None:
        return None, None, None, tool_error("storage_dir must be a string path when provided.")
    stitch_dir = os.path.join(skills_dir, "spatial-stitch", "engine")
    if not os.path.isdir(stitch_dir):
        return None, None, None, tool_error(
            "spatial-stitch engine directory is missing.",
            expected=stitch_dir,
        )
    _insert_skill_path(stitch_dir)
    from models import CanvasFormat, CreativeRange, LayoutArchetype, ProjectPassport
    pm_module = _load_project_manager(stitch_dir)
    from pathlib import Path
    manager = pm_module.ProjectManager(storage_dir=Path(storage))
    return manager, ProjectPassport, (CanvasFormat, LayoutArchetype, CreativeRange), None


def handle_create_project(arguments, skills_dir):
    name, err = require_text(arguments, ("name", "title"), "name")
    if err:
        return err
    manager, ProjectPassport, enums, err = _open_stitch(arguments, skills_dir)
    if err:
        return err
    CanvasFormat = enums[0]
    fmt, alias, err = resolve_canvas_format(arguments.get("format", "LANDSCAPE_16_9"))
    if err:
        return err
    description = arguments.get("description") or ""
    if not isinstance(description, str):
        return tool_error("description must be a string.")
    passport, err, ignored_fields = _passport_from_arguments(arguments, name, ProjectPassport)
    if err:
        return err
    project = manager.create_project(
        name=name,
        description=description,
        format=CanvasFormat[fmt],
        passport=passport,
    )
    result = {
        "status": "success",
        "project": _model_dump(project),
        "storage_dir": str(manager.storage_dir),
        "format": fmt,
    }
    if alias:
        result["format_requested"] = alias
        result["format_resolved"] = fmt
    if ignored_fields:
        result["ignored_passport_fields"] = ignored_fields
    return result


def handle_get_project(arguments, skills_dir):
    project_id, err = require_text(arguments, ("projectId", "project_id"), "projectId")
    if err:
        return err
    manager, _, _, err = _open_stitch(arguments, skills_dir)
    if err:
        return err
    project = manager.get_project(project_id)
    if project is None:
        return tool_error(
            f"Project '{project_id}' was not found in {manager.storage_dir}.",
            available_project_ids=sorted(manager.projects.keys()),
            storage_dir=str(manager.storage_dir),
        )
    return {
        "status": "success",
        "project": _model_dump(project),
        "storage_dir": str(manager.storage_dir),
    }


def handle_list_projects(arguments, skills_dir):
    manager, _, _, err = _open_stitch(arguments, skills_dir)
    if err:
        return err
    projects = [_model_dump(project) for project in manager.list_projects()]
    return {
        "status": "success",
        "count": len(projects),
        "projects": projects,
        "storage_dir": str(manager.storage_dir),
    }


def handle_generate_spread_from_text(arguments, skills_dir):
    project_id, err = require_text(arguments, ("projectId", "project_id"), "projectId")
    if err:
        return err
    prompt, err = require_text(arguments, ("prompt",), "prompt")
    if err:
        return err
    manager, ProjectPassport, enums, err = _open_stitch(arguments, skills_dir)
    if err:
        return err
    CanvasFormat, LayoutArchetype, _ = enums
    project = manager.get_project(project_id)
    if project is None:
        return tool_error(
            f"Project '{project_id}' was not found. Create it with create_project before generating a spread.",
            available_project_ids=sorted(manager.projects.keys()),
            storage_dir=str(manager.storage_dir),
        )
    archetype = arguments.get("archetype", "THE_CONSTRUCTIVE_PROOF")
    if archetype not in LayoutArchetype.__members__:
        return tool_error(
            f"Unknown archetype '{archetype}'.",
            valid_archetypes=list(LAYOUT_ARCHETYPES),
        )
    fmt, alias, err = resolve_canvas_format(arguments.get("format", project.canvas_format.value))
    if err:
        return err
    _insert_skill_path(os.path.join(skills_dir, "spatial-stitch", "engine"))
    from spread_generator import SpreadGenerator
    from auditor import PortfolioAuditor
    spread = SpreadGenerator().generate(
        project_id=project_id,
        prompt=prompt,
        archetype=LayoutArchetype[archetype],
        format=CanvasFormat[fmt],
        passport=project.passport or ProjectPassport(),
        spread_number=len(project.spread_ids) + 1,
    )
    audit = PortfolioAuditor().audit(spread, project.passport)
    spread = _update_model(spread, {
        "audit_score": audit.total_score,
        "audit_notes": [
            f"{score.category_name}: {score.awarded_points}/{score.max_points}"
            for score in audit.category_scores
        ],
    })
    manager.save_spread(spread)
    result = {
        "status": "success",
        "spread": _model_dump(spread),
        "audit_score": audit.total_score,
        "storage_dir": str(manager.storage_dir),
        "prompt_drawn_in_svg": False,
        "note": (
            "The prompt is stored on the spread record. Current plate renderers "
            "do not draw that prompt into the SVG."
        ),
    }
    if alias:
        result["format_requested"] = alias
        result["format_resolved"] = fmt
    return result


def handle_get_spread(arguments, skills_dir):
    spread_id, err = require_text(arguments, ("spreadId", "spread_id"), "spreadId")
    if err:
        return err
    manager, _, _, err = _open_stitch(arguments, skills_dir)
    if err:
        return err
    spread = manager.get_spread(spread_id)
    if spread is None:
        return tool_error(
            f"Spread '{spread_id}' was not found in {manager.storage_dir}.",
            storage_dir=str(manager.storage_dir),
        )
    return {
        "status": "success",
        "spread": _model_dump(spread),
        "storage_dir": str(manager.storage_dir),
    }


def handle_edit_spreads(arguments, skills_dir):
    project_id, err = require_text(arguments, ("projectId", "project_id"), "projectId")
    if err:
        return err
    prompt, err = require_text(arguments, ("prompt",), "prompt")
    if err:
        return err
    raw_ids = _present(arguments, ("selectedSpreadIds", "selected_spread_ids", "spread_ids"))
    if not isinstance(raw_ids, list) or not raw_ids:
        return tool_error(
            "selectedSpreadIds must be a non-empty array of spread ids.",
            accepted_fields=["selectedSpreadIds", "selected_spread_ids", "spread_ids"],
        )
    if not all(isinstance(item, str) and item.strip() for item in raw_ids):
        return tool_error("Every selectedSpreadIds entry must be a non-empty string.")
    manager, _, _, err = _open_stitch(arguments, skills_dir)
    if err:
        return err
    project = manager.get_project(project_id)
    if project is None:
        return tool_error(
            f"Project '{project_id}' was not found.",
            available_project_ids=sorted(manager.projects.keys()),
            storage_dir=str(manager.storage_dir),
        )
    edits = []
    for spread_id in raw_ids:
        spread = manager.get_spread(spread_id)
        if spread is None:
            edits.append({
                "spread_id": spread_id,
                "status": "error",
                "error": f"Spread '{spread_id}' was not found.",
            })
            continue
        if spread.project_id != project_id:
            edits.append({
                "spread_id": spread_id,
                "status": "error",
                "error": (
                    f"Spread '{spread_id}' belongs to project '{spread.project_id}', "
                    f"not '{project_id}'."
                ),
            })
            continue
        previous_prompt = spread.prompt or ""
        stored_prompt = (previous_prompt + "\n" + prompt).strip()
        note = html.escape(prompt)
        annotation = (
            '<g id="mcp-edit-annotation">'
            '<text x="64" y="24" font-family="IBM Plex Mono, monospace" '
            'font-size="12" fill="#9A3412">'
            f"EDIT INSTRUCTION (not a geometric change): {note}"
            "</text></g>"
        )
        svg = spread.svg_content or ""
        if "</svg>" in svg:
            new_svg = svg.replace("</svg>", annotation + "</svg>", 1)
            annotated = True
        else:
            new_svg = svg
            annotated = False
        updated = updated_spread(spread, stored_prompt, new_svg)
        manager.save_spread(updated)
        edits.append({
            "spread_id": spread_id,
            "status": "annotated" if annotated else "prompt_stored",
            "svg_annotation_applied": annotated,
            "svg_geometry_edited": False,
            "prompt_stored": stored_prompt,
        })
    failed = [item for item in edits if item.get("status") == "error"]
    return {
        "status": "error" if failed and len(failed) == len(edits) else "success",
        "project_id": project_id,
        "edits": edits,
        "svg_geometry_edited": False,
        "limitation": EDIT_SPREADS_LIMITATION,
        "storage_dir": str(manager.storage_dir),
    }


def updated_spread(spread, prompt, svg):
    return _update_model(spread, {"prompt": prompt, "svg_content": svg})


def handle_generate_variants(arguments, skills_dir):
    project_id, err = require_text(arguments, ("projectId", "project_id"), "projectId")
    if err:
        return err
    spread_id, err = require_text(arguments, ("spreadId", "spread_id"), "spreadId")
    if err:
        return err
    count, err = optional_int(
        arguments, ("variantCount", "variant_count"), "variantCount", default=3, minimum=1, maximum=4
    )
    if err:
        return err
    creative = arguments.get("creativeRange", arguments.get("creative_range", "EXPLORE"))
    if not isinstance(creative, str):
        return tool_error("creativeRange must be a string.", valid=["REFINE", "EXPLORE", "REIMAGINE"])
    manager, ProjectPassport, enums, err = _open_stitch(arguments, skills_dir)
    if err:
        return err
    CreativeRange = enums[2]
    if creative not in CreativeRange.__members__:
        return tool_error(
            f"Unknown creativeRange '{creative}'.",
            valid=["REFINE", "EXPLORE", "REIMAGINE"],
        )
    project = manager.get_project(project_id)
    if project is None:
        return tool_error(
            f"Project '{project_id}' was not found.",
            available_project_ids=sorted(manager.projects.keys()),
            storage_dir=str(manager.storage_dir),
        )
    spread = manager.get_spread(spread_id)
    if spread is None:
        return tool_error(f"Spread '{spread_id}' was not found.", storage_dir=str(manager.storage_dir))
    if spread.project_id != project_id:
        return tool_error(
            f"Spread '{spread_id}' belongs to project '{spread.project_id}', not '{project_id}'."
        )
    _insert_skill_path(os.path.join(skills_dir, "spatial-stitch", "engine"))
    from variant_engine import VariantEngine
    variants = VariantEngine().generate_variants(
        base_spread=spread,
        passport=project.passport or ProjectPassport(),
        creative_range=CreativeRange[creative],
        variant_count=count,
    )
    saved = []
    for variant in variants:
        manager.save_spread(variant)
        saved.append(_model_dump(variant))
    return {
        "status": "success",
        "project_id": project_id,
        "source_spread_id": spread_id,
        "creative_range": creative,
        "count": len(saved),
        "variants": saved,
        "storage_dir": str(manager.storage_dir),
    }


def handle_audit_spread(arguments, skills_dir):
    spread_id, err = require_text(arguments, ("spreadId", "spread_id"), "spreadId")
    if err:
        return err
    manager, ProjectPassport, _, err = _open_stitch(arguments, skills_dir)
    if err:
        return err
    spread = manager.get_spread(spread_id)
    if spread is None:
        return tool_error(f"Spread '{spread_id}' was not found.", storage_dir=str(manager.storage_dir))
    project = manager.get_project(spread.project_id)
    _insert_skill_path(os.path.join(skills_dir, "spatial-stitch", "engine"))
    from auditor import PortfolioAuditor
    report = PortfolioAuditor().audit(spread, project.passport if project else ProjectPassport())
    return {
        "status": "success",
        "audit": _model_dump(report),
        "total_score": report.total_score,
        "storage_dir": str(manager.storage_dir),
    }


def handle_orchestrate_case_study(arguments, skills_dir):
    output_dir, err = require_text(arguments, ("output_dir", "output_path"), "output_dir")
    if err:
        return err
    title = arguments.get("title") or "Pavillon Tectonique"
    if not isinstance(title, str) or not title.strip():
        return tool_error("title must be a non-empty string when provided.")
    location = arguments.get("location") or "Strasbourg, France [48°35'N, 07°45'E]"
    role = arguments.get("role") or "Lead Design Architect & Tectonic Specifier"
    if not isinstance(location, str) or not isinstance(role, str):
        return tool_error("location and role must be strings.")
    scripts = os.path.join(skills_dir, "portfolio-monograph", "scripts")
    wall_dir = os.path.join(skills_dir, "constructive-detail", "scripts")
    climate_dir = os.path.join(skills_dir, "bioclimatic-flows", "scripts")
    _insert_skill_path(wall_dir)
    from wall_section_builder import ASSEMBLY_PRESETS
    _insert_skill_path(climate_dir)
    from bioclimatic_calculator import CLIMATE_PRESETS
    assembly = arguments.get("assembly", "granite_hemp")
    zone = arguments.get("zone", arguments.get("climate_zone", "temperate_strasbourg"))
    if assembly not in ASSEMBLY_PRESETS:
        return tool_error(
            f"Unknown assembly '{assembly}'.",
            valid_assemblies=sorted(ASSEMBLY_PRESETS.keys()),
        )
    if zone not in CLIMATE_PRESETS:
        return tool_error(
            f"Unknown bioclimatic zone '{zone}'.",
            valid_zones=sorted(CLIMATE_PRESETS.keys()),
        )
    door, err = optional_int(arguments, ("door", "door_clear_width", "door_mm"), "door", default=900, minimum=1)
    if err:
        return err
    vestibule, err = optional_int(
        arguments, ("vestibule", "vestibule_diameter", "vestibule_mm"), "vestibule", default=1500, minimum=1
    )
    if err:
        return err
    corridor, err = optional_int(
        arguments, ("corridor", "corridor_width", "corridor_mm"), "corridor", default=1400, minimum=1
    )
    if err:
        return err
    _insert_skill_path(scripts)
    from orchestrate_case_study import orchestrate
    summary = orchestrate(
        title=title.strip(),
        location=location,
        role=role,
        assembly=assembly,
        zone=zone,
        door_mm=door,
        vestibule_mm=vestibule,
        corridor_mm=corridor,
        output_dir=output_dir,
    )
    if isinstance(summary, dict):
        summary.setdefault("status", "success")
        summary["output_dir"] = output_dir
        expected = [
            "01_wall_section_1_20.svg",
            "02_plan_1_100.svg",
            "03_bioclimatic_vectors.svg",
            "04_spatial_journey.svg",
            "05_interior_joinery_1_5.svg",
            "06_monograph_spread.svg",
            "07_critique_dossier.json",
            "case_study_dossier.html",
        ]
        summary["files_written"] = [
            name for name in expected if os.path.isfile(os.path.join(output_dir, name))
        ]
        summary["journey_cli_note"] = (
            "spatial_journey_matrix.py exits 1 when its own verdict is REVISE, "
            "after it has already written the SVG. orchestrate_case_study.py logs "
            "that exit as a command failure even when 04_spatial_journey.svg exists."
        )
    return summary


def handle_portfolio_forensic_linter(arguments, skills_dir):
    pdf_path, err = require_text(arguments, ("pdf_path", "pdf", "file_path"), "pdf_path")
    if err:
        return err
    if not os.path.isfile(pdf_path):
        return tool_error(f"PDF file not found: {pdf_path}", pdf_path=pdf_path)
    scripts = os.path.join(skills_dir, "portfolio-monograph", "scripts")
    _insert_skill_path(scripts)
    from portfolio_forensic_linter import audit_portfolio_pdf
    report = audit_portfolio_pdf(pdf_path)
    if isinstance(report, dict) and "error" in report and "status" not in report:
        report["status"] = "error"
    elif isinstance(report, dict) and "status" not in report:
        report["status"] = "success"
    return report


def handle_extract_design_web(arguments, skills_dir):
    url, err = require_text(arguments, ("url", "target_url"), "url")
    if err:
        return err
    from urllib.parse import urlparse
    parsed = urlparse(url)
    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        return tool_error(
            "url must be an absolute http or https URL. No design tokens were extracted.",
            received=url,
        )
    timeout, err = optional_int(
        arguments, ("timeout_ms", "timeout"), "timeout_ms", default=30000, minimum=1000, maximum=120000
    )
    if err:
        return err
    scripts = os.path.join(skills_dir, "design-md-extractor", "scripts")
    _insert_skill_path(scripts)
    try:
        from extract_from_web import extract_web_design
    except ImportError as exc:
        return tool_error(
            "extract_design_web could not import its extractor.",
            detail=f"{type(exc).__name__}: {exc}",
            hint="Install playwright and Chromium. The tool does not invent tokens when they are missing.",
        )
    try:
        extracted = extract_web_design(url, timeout_ms=timeout)
    except Exception as exc:
        return exception_result("extract_design_web", exc)
    if not isinstance(extracted, dict):
        return tool_error(
            "extract_web_design returned a non-object result.",
            received_type=type(extracted).__name__,
        )
    extracted.setdefault("status", "success")
    return extracted


def handle_prepare_stitch_payloads(arguments, skills_dir):
    design_md, err = require_text(
        arguments, ("design_md_path", "design_md", "path"), "design_md_path"
    )
    if err:
        return err
    if not os.path.isfile(design_md):
        return tool_error(f"DESIGN.md not found: {design_md}", design_md_path=design_md)
    project_id = arguments.get("project_id", arguments.get("projectId"))
    if project_id is not None and not isinstance(project_id, str):
        return tool_error("project_id must be a string when provided.")
    ds_json = arguments.get("ds_json_path")
    if ds_json is not None and not isinstance(ds_json, str):
        return tool_error("ds_json_path must be a string when provided.")
    scripts = os.path.join(skills_dir, "design-md-extractor", "scripts")
    _insert_skill_path(scripts)
    from stitch_bridge import prepare_stitch_payloads
    try:
        payloads = prepare_stitch_payloads(design_md, project_id=project_id, ds_json_path=ds_json)
    except Exception as exc:
        return exception_result("prepare_stitch_payloads", exc)
    if isinstance(payloads, dict):
        payloads.setdefault("status", "success")
        payloads["design_md_path"] = design_md
    return payloads


def _set_property(tools, tool_name, prop_name, schema):
    for tool in tools:
        if tool.get("name") == tool_name:
            tool["inputSchema"].setdefault("properties", {})[prop_name] = schema
            return


def _set_description(tools, tool_name, description):
    for tool in tools:
        if tool.get("name") == tool_name:
            tool["description"] = description
            return


def _append_tool(tools, tool):
    names = {item.get("name") for item in tools}
    if tool["name"] not in names:
        tools.append(tool)


def additional_tools():
    return [
        {
            "name": "orchestrate_case_study",
            "description": (
                "Runs portfolio-monograph/scripts/orchestrate_case_study.py and writes a "
                "seven-plate HTML dossier (wall section, plan, bioclimatic plate, spatial "
                "journey, joinery, monograph spread, grill JSON). Requires output_dir so "
                "files are not written to the process working directory. Unknown assembly "
                "or climate zone returns an error before any plate is generated."
            ),
            "inputSchema": {
                "type": "object",
                "properties": {
                    "title": {"type": "string", "description": "Project title. Default: Pavillon Tectonique."},
                    "location": {"type": "string", "description": "Project location string."},
                    "role": {"type": "string", "description": "Candidate role printed on the dossier."},
                    "assembly": {
                        "type": "string",
                        "description": "constructive-detail assembly preset key.",
                    },
                    "zone": {
                        "type": "string",
                        "description": "bioclimatic-flows climate preset key. Alias field: climate_zone.",
                    },
                    "climate_zone": {"type": "string", "description": "Alias of zone."},
                    "door": {"type": "integer", "description": "Door clear width in mm. Default 900."},
                    "vestibule": {"type": "integer", "description": "Vestibule diameter in mm. Default 1500."},
                    "corridor": {"type": "integer", "description": "Corridor width in mm. Default 1400."},
                    "output_dir": {
                        "type": "string",
                        "description": "Directory that will receive the SVG plates, critique JSON, and case_study_dossier.html.",
                    },
                },
                "required": ["output_dir"],
            },
        },
        {
            "name": "portfolio_forensic_linter",
            "description": (
                "Runs portfolio_forensic_linter.audit_portfolio_pdf on one PDF. "
                "Reports flattened-raster traps, consumer metadata, ligature corruption, "
                "BIM title-block leaks, unit schisms, and the script's own verdict. "
                "A missing path returns an error and does not invent a score."
            ),
            "inputSchema": {
                "type": "object",
                "properties": {
                    "pdf_path": {"type": "string", "description": "Path to the portfolio PDF."},
                    "pdf": {"type": "string", "description": "Alias of pdf_path."},
                    "file_path": {"type": "string", "description": "Alias of pdf_path."},
                },
                "required": ["pdf_path"],
            },
        },
        {
            "name": "extract_design_web",
            "description": (
                "Runs design-md-extractor/scripts/extract_from_web.py against one absolute "
                "http or https URL using Playwright. If Playwright or Chromium is not "
                "available, returns an error. It does not invent palettes or fonts."
            ),
            "inputSchema": {
                "type": "object",
                "properties": {
                    "url": {"type": "string", "description": "Absolute http or https URL."},
                    "target_url": {"type": "string", "description": "Alias of url."},
                    "timeout_ms": {
                        "type": "integer",
                        "description": "Navigation timeout in milliseconds (1000-120000). Default 30000.",
                    },
                },
                "required": ["url"],
            },
        },
        {
            "name": "prepare_stitch_payloads",
            "description": (
                "Runs stitch_bridge.prepare_stitch_payloads. Reads a real DESIGN.md file "
                "and returns the base64 upload payload and, when a sibling or explicit "
                "design-system.json exists, the create_design_system payload. Does not "
                "call Google Stitch and does not invent a design system."
            ),
            "inputSchema": {
                "type": "object",
                "properties": {
                    "design_md_path": {"type": "string", "description": "Path to DESIGN.md."},
                    "design_md": {"type": "string", "description": "Alias of design_md_path."},
                    "project_id": {"type": "string", "description": "Stitch project id placed in the payload. Not uploaded."},
                    "projectId": {"type": "string", "description": "Alias of project_id."},
                    "ds_json_path": {"type": "string", "description": "Optional design-system.json path."},
                },
                "required": ["design_md_path"],
            },
        },
        {
            "name": "create_project",
            "description": (
                "Creates a spatial-stitch portfolio project via ProjectManager. "
                "format must be LANDSCAPE_16_9, DOUBLE_A3, PORTRAIT_A4, or PRINT_MONOGRAPH. "
                "Legacy aliases SPREAD_A4_LANDSCAPE and SINGLE_A4_PORTRAIT resolve to "
                "DOUBLE_A3 and PORTRAIT_A4. passport.role is stored as candidate_role. "
                "Optional storage_dir isolates the JSON store; the default is "
                "skills/spatial-stitch/data."
            ),
            "inputSchema": {
                "type": "object",
                "properties": {
                    "name": {"type": "string", "description": "Project name. Alias field: title."},
                    "title": {"type": "string", "description": "Alias of name."},
                    "description": {"type": "string"},
                    "format": {"type": "string", "enum": list(CANVAS_FORMATS) + list(CANVAS_FORMAT_ALIASES)},
                    "passport": {"type": "object", "description": "ProjectPassport fields. role maps to candidate_role."},
                    "storage_dir": {"type": "string", "description": "Override for the project JSON directory."},
                },
                "required": ["name"],
            },
        },
        {
            "name": "get_project",
            "description": "Loads one spatial-stitch project by id from the project store. Unknown ids return an error and the ids that do exist.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "projectId": {"type": "string"},
                    "project_id": {"type": "string", "description": "Alias of projectId."},
                    "storage_dir": {"type": "string"},
                },
                "required": ["projectId"],
            },
        },
        {
            "name": "list_projects",
            "description": "Lists spatial-stitch projects in the store. An empty store returns count 0 and an empty projects array.",
            "inputSchema": {
                "type": "object",
                "properties": {"storage_dir": {"type": "string"}},
                "required": [],
            },
        },
        {
            "name": "generate_spread_from_text",
            "description": (
                "Generates one vector spread with SpreadGenerator, audits it, and saves it "
                "on the given project. The prompt is stored on the spread. Current plate "
                "renderers do not draw that prompt into the SVG; the response says so. "
                "Unknown project, archetype, or format returns an error."
            ),
            "inputSchema": {
                "type": "object",
                "properties": {
                    "projectId": {"type": "string"},
                    "project_id": {"type": "string", "description": "Alias of projectId."},
                    "prompt": {"type": "string", "description": "Stored on the spread. Not drawn by the current SVG renderers."},
                    "archetype": {"type": "string", "enum": list(LAYOUT_ARCHETYPES)},
                    "format": {"type": "string", "enum": list(CANVAS_FORMATS) + list(CANVAS_FORMAT_ALIASES)},
                    "storage_dir": {"type": "string"},
                },
                "required": ["projectId", "prompt"],
            },
        },
        {
            "name": "edit_spreads",
            "description": (
                "Stores an editing instruction on existing spreads and stamps it as an SVG "
                "text annotation. This is not a geometric editor: SpreadGenerator does not "
                "apply instructions such as moving a plan between columns. The response "
                "sets svg_geometry_edited to false and includes that limitation. Unknown "
                "project or spread ids return errors."
            ),
            "inputSchema": {
                "type": "object",
                "properties": {
                    "projectId": {"type": "string"},
                    "project_id": {"type": "string", "description": "Alias of projectId."},
                    "selectedSpreadIds": {"type": "array", "items": {"type": "string"}},
                    "selected_spread_ids": {"type": "array", "items": {"type": "string"}, "description": "Alias of selectedSpreadIds."},
                    "prompt": {"type": "string", "description": "Instruction to store and annotate. It does not change plate geometry."},
                    "storage_dir": {"type": "string"},
                },
                "required": ["projectId", "selectedSpreadIds", "prompt"],
            },
        },
        {
            "name": "generate_variants",
            "description": (
                "Calls VariantEngine.generate_variants for one saved spread. "
                "creativeRange is REFINE, EXPLORE, or REIMAGINE. variantCount is 1 to 4 "
                "(default 3). Unknown ids or ranges return an error."
            ),
            "inputSchema": {
                "type": "object",
                "properties": {
                    "projectId": {"type": "string"},
                    "project_id": {"type": "string"},
                    "spreadId": {"type": "string"},
                    "spread_id": {"type": "string"},
                    "creativeRange": {"type": "string", "enum": ["REFINE", "EXPLORE", "REIMAGINE"]},
                    "creative_range": {"type": "string", "description": "Alias of creativeRange."},
                    "variantCount": {"type": "integer", "description": "1 to 4. Default 3."},
                    "variant_count": {"type": "integer", "description": "Alias of variantCount."},
                    "storage_dir": {"type": "string"},
                },
                "required": ["projectId", "spreadId"],
            },
        },
        {
            "name": "get_spread",
            "description": "Returns the stored spread record, including its SVG and HTML. Unknown ids return an error.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "spreadId": {"type": "string"},
                    "spread_id": {"type": "string"},
                    "storage_dir": {"type": "string"},
                },
                "required": ["spreadId"],
            },
        },
        {
            "name": "audit_spread",
            "description": (
                "Runs PortfolioAuditor on a stored spatial-stitch spread id. "
                "This is the project-store audit. To audit a loose SVG file, use "
                "audit_spatial_spread or audit_monograph_spread."
            ),
            "inputSchema": {
                "type": "object",
                "properties": {
                    "spreadId": {"type": "string"},
                    "spread_id": {"type": "string"},
                    "storage_dir": {"type": "string"},
                },
                "required": ["spreadId"],
            },
        },
    ]


def alias_tools(tools):
    by_name = {tool["name"]: tool for tool in tools}
    aliases = [
        ("extract_design_pdf", "extract_design_system_pdf"),
        ("compile", "compile_publication_monograph"),
        ("preflight_audit", "audit_publication_preflight"),
    ]
    created = []
    for alias, target in aliases:
        if alias in by_name or target not in by_name:
            continue
        base = by_name[target]
        created.append({
            "name": alias,
            "description": f"Alias of {target}. {base['description']}",
            "inputSchema": base["inputSchema"],
        })
    return created


def apply_schema_clarifications(tools):
    """Add manifest tools and correct schemas that disagree with the scripts."""
    _set_description(
        tools,
        "list_portfolio_looks",
        "Returns every entry in skills/portfolio-monograph/resources/portfolio_looks_library.json, "
        "including palette, typography, and grid. Pass look_id for one entry. An unknown look_id "
        "returns an error and the ids that exist.",
    )
    _set_description(
        tools,
        "compile_monograph_spread",
        "Compiles a Swiss monograph SVG with monograph_compiler.generate_monograph_svg. "
        "look should be an id from portfolio_looks_library.json. An unknown look still "
        "renders the compiler's built-in default plate and the response includes a warning. "
        "aspect must be 16:9, 2:1, 1:1, 4:3, or a4_landscape. columns must be 6, 8, 9, 10, 12, or 16.",
    )
    _set_description(
        tools,
        "generate_spatial_journey",
        "Generates a spatial-journey SVG from spatial_journey_matrix.py. Omit zones to use "
        "that script's DEFAULT_ZONES. Pass zones as objects or as colon-delimited strings "
        "Name:lux:dba:height_m:material:title. Named presets temperate_museum, "
        "desert_sanctuary, and urban_courtyard are not implemented and return an error.",
    )
    _set_description(
        tools,
        "model_spatial_journey",
        "Same engine as generate_spatial_journey. Prefer this name; generate_spatial_journey "
        "remains accepted. DEFAULT_ZONES are used when zones and a colon-delimited sequence "
        "are both omitted. Unimplemented preset names return an error instead of a silent default.",
    )
    for name in ("generate_monograph_spread", "generate_spatial_stitch_spread"):
        _set_description(
            tools,
            name,
            "Writes one spatial-stitch SVG (or HTML when the path ends in .html) without "
            "saving a project. archetype must be one of the 10 LayoutArchetype names. "
            "format must be a CanvasFormat name. Legacy aliases: SPREAD_A4_LANDSCAPE -> "
            "DOUBLE_A3, SINGLE_A4_PORTRAIT -> PORTRAIT_A4. SQUARE_1_1 is not a canvas and "
            "returns an error. For a stored project spread, use generate_spread_from_text.",
        )
        _set_property(
            tools,
            name,
            "archetype",
            {
                "type": "string",
                "enum": list(LAYOUT_ARCHETYPES),
                "description": "LayoutArchetype member name. Unknown names return an error.",
            },
        )
        _set_property(
            tools,
            name,
            "format",
            {
                "type": "string",
                "enum": list(CANVAS_FORMATS) + list(CANVAS_FORMAT_ALIASES),
                "description": (
                    "CanvasFormat name. SPREAD_A4_LANDSCAPE resolves to DOUBLE_A3 and "
                    "SINGLE_A4_PORTRAIT resolves to PORTRAIT_A4. The response names the "
                    "resolved format when an alias is used."
                ),
            },
        )
        _set_property(
            tools,
            name,
            "location",
            {"type": "string", "description": "ProjectPassport location. Default: Strasbourg, France."},
        )
        _set_property(
            tools,
            name,
            "role",
            {"type": "string", "description": "Stored as ProjectPassport.candidate_role when provided."},
        )
        _set_property(
            tools,
            name,
            "prompt",
            {
                "type": "string",
                "description": "Passed to SpreadGenerator and stored on the spread object. Current renderers do not draw it.",
            },
        )
    journey_preset = {
        "type": "string",
        "description": (
            "Not a working preset. temperate_museum, desert_sanctuary, and urban_courtyard "
            "return an error. Use zones, or a colon-delimited sequence in sequence_name."
        ),
    }
    _set_property(tools, "generate_spatial_journey", "preset", journey_preset)
    _set_property(tools, "model_spatial_journey", "preset", journey_preset)
    _set_property(
        tools,
        "grill_my_design",
        "persona",
        {
            "type": "string",
            "enum": list(GRILL_PERSONAS),
            "description": (
                "Jury focus. full is the full tribunal. technical/constructive_lead, "
                "recruiter/hiring_director, spatial/spatial_chair, "
                "environmental/environmental_auditor, and visual/visual_curator/curator "
                "select one persona. Any other string returns an error."
            ),
        },
    )
    _set_property(
        tools,
        "grill_my_design",
        "typology",
        {
            "type": "string",
            "description": (
                "Optional ArchitecturalTypology value: residential_villa, high_rise_commercial, "
                "cultural_museum, adaptive_reuse, mass_timber, riparian_waterfront, "
                "urban_masterplan, general_commercial. Unknown values return an error."
            ),
        },
    )
    _set_property(
        tools,
        "grill_my_design",
        "round",
        {"type": "integer", "enum": [1, 2, 3], "description": "Interrogation round 1, 2, or 3."},
    )
    _set_property(
        tools,
        "grill_my_design",
        "output_svg",
        {"type": "string", "description": "Optional path for the SVG crit stamp."},
    )
    _set_property(
        tools,
        "grill_my_design",
        "return_questions",
        {"type": "boolean", "description": "When true, include ask_questions_payload from GrillEngine."},
    )
    _set_property(
        tools,
        "grill_my_design",
        "answers",
        {
            "type": "object",
            "description": "Optional map of dimension name to defense text. Passed to evaluate_defense.",
        },
    )
    _set_property(
        tools,
        "build_1_20_wall_section",
        "layers",
        {
            "type": "string",
            "description": (
                "Custom layers parsed by parse_custom_layers: "
                "'Name:thick_mm:lambda:mu,Name2:thick:lambda:mu'. When set, assembly is ignored."
            ),
        },
    )
    _set_property(
        tools,
        "build_1_20_wall_section",
        "name",
        {"type": "string", "description": "Display name used with custom layers."},
    )
    _set_property(
        tools,
        "calculate_bioclimatic_flows",
        "window_height_m",
        {"type": "number", "description": "Window height used for overhang depth. Default 2.4."},
    )
    _set_property(
        tools,
        "validate_pmr_and_egress",
        "travel_distance_m",
        {"type": "number", "description": "Egress travel distance in metres. Statutory maximum in the script is 30. Default 24."},
    )
    _set_property(
        tools,
        "validate_pmr_and_egress",
        "door_clear_mm",
        {"type": "number", "description": "Alias of door_clear_width."},
    )
    _set_property(
        tools,
        "validate_pmr_and_egress",
        "vestibule_dia",
        {"type": "number", "description": "Alias of vestibule_diameter."},
    )
    _set_property(
        tools,
        "generate_1_5_joinery",
        "shadow_reveal_mm",
        {"type": "number", "description": "Overrides the preset shadow reveal, in mm."},
    )
    _set_property(
        tools,
        "generate_1_5_joinery",
        "carcase_mm",
        {"type": "number", "description": "Overrides carcase thickness, in mm."},
    )
    _set_property(
        tools,
        "generate_1_5_joinery",
        "door_leaf_mm",
        {"type": "number", "description": "Overrides door leaf thickness, in mm."},
    )
    _set_property(
        tools,
        "generate_1_5_joinery",
        "deflection_mm",
        {"type": "number", "description": "Live-load deflection headroom, in mm."},
    )
    _set_property(
        tools,
        "generate_1_5_joinery",
        "hardware",
        {"type": "string", "description": "Hardware specification string."},
    )
    _set_property(
        tools,
        "compile_publication_monograph",
        "bleed",
        {"type": "string", "description": "Bleed passed to compile_document. Default 3mm."},
    )
    _set_property(
        tools,
        "compile_publication_monograph",
        "profile",
        {"type": "string", "description": "ICC profile name passed to compile_document. Default FOGRA51."},
    )
    _set_property(
        tools,
        "compile_publication_monograph",
        "benchmark",
        {"type": "boolean", "description": "When true, ask compile_document for benchmark timings."},
    )
    _set_property(
        tools,
        "compile_publication_monograph",
        "timeout_sec",
        {"type": "number", "description": "Compilation timeout in seconds. Default 30."},
    )
    _set_property(
        tools,
        "audit_publication_preflight",
        "icc_profile",
        {"type": "string", "description": "Target ICC name passed to audit_pdf. Default FOGRA51. Alias field: icc."},
    )
    _set_property(
        tools,
        "audit_publication_preflight",
        "max_tac",
        {"type": "number", "description": "Total area coverage limit. Default 320."},
    )
    _set_property(
        tools,
        "audit_publication_preflight",
        "min_dpi",
        {"type": "number", "description": "Minimum raster DPI. Default 300."},
    )
    _set_property(
        tools,
        "audit_publication_preflight",
        "safety_margin_mm",
        {"type": "number", "description": "Margin safety buffer in mm. Default 5."},
    )
    _set_property(
        tools,
        "extract_design_tokens",
        "max_colors",
        {"type": "integer", "description": "Palette size passed to extract_palette_from_image. Integer from 2 to 16. Default 8."},
    )
    _set_description(
        tools,
        "audit_courtyard_shading",
        "Audits courtyard self-shading with spatial_journey_matrix.audit_courtyard. "
        "courtyard_height and courtyard_width are required positive metres "
        "(aliases height_m and width_m). solar_altitude_deg defaults to 65 and must be "
        "greater than 0 and less than 90. Non-numeric or missing dimensions return an error.",
    )
    for tool in additional_tools():
        _append_tool(tools, tool)
    for tool in alias_tools(tools):
        _append_tool(tools, tool)
