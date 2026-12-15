#!/usr/bin/env python3
"""
Sara Bensalem Skills MCP Server (2026 Enhanced Edition)
Exposes physical architectural design, portfolio auditing, 1:20 constructive detailing,
bioclimatic thermodynamics, 1:5 joinery, and Socratic design crits via the Model Context Protocol (MCP stdio JSON-RPC).
Distilled from empirical analysis of 20+ premier international spatial portfolios.
Author: Sara Bensalem <sara@sarabensalem.com>
Strasbourg Atelier [48°35'05"N 07°45'02"E]
Website: https://skills.sarabensalem.com
"""

import sys
import json
import os
import contextlib

import runtime

# Ensure UTF-8 output
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(SCRIPT_DIR)
SKILLS_DIR = os.path.join(BASE_DIR, "skills")

# Load bundled archetypes and rubric
def load_json_resource(filename, fallback):
    p = os.path.join(SKILLS_DIR, "portfolio-monograph", "resources", filename)
    if not os.path.exists(p):
        p = os.path.join(SKILLS_DIR, "portfolio-design", "resources", filename)
    if os.path.exists(p):
        with open(p, "r", encoding="utf-8") as f:
            return json.load(f)
    return fallback

ARCHETYPES = load_json_resource("archetypes.json", [])
RUBRIC = load_json_resource("rubric_100pt.json", {})

TOOLS = [
    {
        "name": "list_sara_skills",
        "description": "Lists all available physical architectural skills in the Sara Bensalem Skills Studio (skills.sarabensalem.com).",
        "inputSchema": {
            "type": "object",
            "properties": {},
            "required": []
        }
    },
    {
        "name": "audit_portfolio",
        "description": "Performs an automated technical audit of an architectural portfolio PDF against the Sara Bensalem 100-Point Rubric, evaluating multi-scalar presence and detecting 'render traps'.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "pdf_path": {"type": "string", "description": "Absolute path to the portfolio PDF file to audit."}
            },
            "required": ["pdf_path"]
        }
    },
    {
        "name": "grill_my_design",
        "description": "Runs an unsparing Socratic critique jury (Harvard GSD / Foster + Partners hiring standards) across 5 personas to detect thermal bridges, egress bottlenecks, scalar disconnects, and recruiter trust risks.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "submission_text": {"type": "string", "description": "Project statement, portfolio description, or design rationale."},
                "persona": {"type": "string", "enum": ["full", "technical", "recruiter", "spatial", "environmental", "visual"], "description": "Jury persona to emphasize."}
            },
            "required": ["submission_text"]
        }
    },
    {
        "name": "build_1_20_wall_section",
        "description": "Generates a buildable 1:20 constructive wall section drawing with Glaser U-value calculation, thermal breaks, and material callouts across 6 empirical assemblies.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "assembly": {"type": "string", "enum": ["granite_hemp", "tropical_timber", "terracotta_cavity", "nubian_sandstone", "alpine_monocoque", "commercial_curtain"], "description": "Assembly preset type."},
                "output_path": {"type": "string", "description": "Target SVG output file path."}
            },
            "required": []
        }
    },
    {
        "name": "validate_pmr_and_egress",
        "description": "Audits floor plans for French PMR / US ADA wheelchair compliance (1500mm turning circles, 900mm doors), IBC emergency egress, and trauma-informed hesitation buffer zones.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "door_clear_width": {"type": "number", "description": "Clear passage width of doors in mm (min 830mm required)."},
                "vestibule_diameter": {"type": "number", "description": "Clear unobstructed diameter in airlock in mm (min 1500mm required)."},
                "corridor_width": {"type": "number", "description": "Corridor width in mm (min 1400mm for two-way passing)."},
                "hesitation_width": {"type": "number", "description": "Space for Hesitation threshold buffer width in mm (min 2000mm)."},
                "output_path": {"type": "string", "description": "Optional SVG plan output path."}
            },
            "required": ["door_clear_width", "vestibule_diameter"]
        }
    },
    {
        "name": "calculate_bioclimatic_flows",
        "description": "Computes seasonal solar altitude angles, optimal overhang depths, and natural thermal stack cross-ventilation buoyancy loops across 5 empirical climate zones.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "climate_zone": {"type": "string", "enum": ["temperate_strasbourg", "mediterranean_alexandria", "hot_arid_aswan", "composite_bhopal", "tropical_bandung"], "description": "Bioclimatic zone preset."},
                "latitude": {"type": "number", "description": "Site latitude in decimal degrees (overrides preset)."},
                "output_path": {"type": "string", "description": "Target SVG output file path."}
            },
            "required": []
        }
    },
    {
        "name": "generate_1_5_joinery",
        "description": "Generates 1:5 custom cabinetry, shadow reveals (joint creux), and concealed Blum/Hettich/HAWA hardware details across 5 joinery typologies.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "detail_type": {"type": "string", "enum": ["cabinetry_reveal", "riparian_deck_pin", "jali_screen_pocket", "sliding_pocket_door", "stone_wood_shadow"], "description": "Joinery detail typology."},
                "output_path": {"type": "string", "description": "Target SVG output file path."}
            },
            "required": []
        }
    },
    {
        "name": "compile_monograph_spread",
        "description": "Compiles a complete publication-grade Swiss architectural monograph spread with Project Passport, Swiss modular grid, and multi-scalar evidence matrix from 19 empirical portfolio looks.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "title": {"type": "string", "description": "Project title."},
                "location": {"type": "string", "description": "Project location."},
                "typology": {"type": "string", "description": "Typology description."},
                "look": {"type": "string", "description": "Look ID from 19 looks library (e.g. 'swiss_editorial', 'urban_morphology', 'tropical_resilience', 'speculative_critical', 'trauma_informed_commons', 'environmental_simulation', 'commercial_courtyard')."},
                "columns": {"type": "integer", "description": "Swiss grid column count (6, 8, 9, 10, 12, 16)."},
                "aspect": {"type": "string", "description": "Aspect ratio (16:9, 2:1, 1:1, 4:3, a4_landscape)."},
                "output_path": {"type": "string", "description": "Target SVG file path."}
            },
            "required": ["title"]
        }
    },
    {
        "name": "list_portfolio_looks",
        "description": "Retrieves the 19 empirical publication-grade portfolio design looks, palettes, and typographic pairings.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "look_id": {"type": "string", "description": "Optional specific look ID."}
            },
            "required": []
        }
    },
    {
        "name": "get_architectural_movement",
        "description": "Retrieves architectural theory, concepts, and critique rubrics for 20 canonical movements and contemporary design systems.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "movement": {"type": "string", "description": "Movement ID or name (e.g. 'brutalist', 'urban_morphology', 'tropical_resilience', 'speculative_critical', 'trauma_informed_commons', 'indic_spatial_systems')."}
            },
            "required": ["movement"]
        }
    },
    {
        "name": "generate_spatial_journey",
        "description": "Generates a 3-part phenomenological spatial journey (luminance gradient, acoustic sanctuary attenuation, volumetric compression/expansion) across spatial sequences.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "preset": {"type": "string", "enum": ["temperate_museum", "desert_sanctuary", "urban_courtyard"], "description": "Spatial sequence preset."},
                "output_path": {"type": "string", "description": "Target SVG output file path."}
            },
            "required": []
        }
    },
    {
        "name": "generate_monograph_spread",
        "description": "Generates a publication-grade vector SVG monograph spread from 10 architectural archetypes using the Spatial Stitch generative design engine.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "archetype": {"type": "string", "description": "Layout archetype name (e.g. 'THE_CONSTRUCTIVE_PROOF', 'THE_PASSPORT', 'THE_5_ACT_PORTFOLIO', 'THE_MONOGRAPH_SPREAD')."},
                "format": {"type": "string", "enum": ["LANDSCAPE_16_9", "SPREAD_A4_LANDSCAPE", "SINGLE_A4_PORTRAIT", "SQUARE_1_1"], "description": "Canvas format."},
                "title": {"type": "string", "description": "Project title."},
                "output_path": {"type": "string", "description": "Target output file path (.svg or .html)."}
            },
            "required": []
        }
    },
    {
        "name": "audit_monograph_spread",
        "description": "Runs the Sara Bensalem 100-Point Anti-Render-Trap Audit on a generated or existing architectural spread SVG.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "svg_file": {"type": "string", "description": "Absolute path to the SVG spread file to audit."}
            },
            "required": ["svg_file"]
        }
    },
    {
        "name": "extract_design_tokens",
        "description": "Extracts dominant color palettes, relative luminance, and WCAG 2.1 contrast hierarchies from architectural images/renderings to generate DESIGN.md tokens.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "image_path": {"type": "string", "description": "Path to the architectural rendering or photograph."}
            },
            "required": ["image_path"]
        }
    },
    {
        "name": "audit_publication_preflight",
        "description": "Performs prepress print preflight validation (FOGRA51/52 CMYK, Total Area Coverage, bleed zones, font embedding, image DPI) for editorial publications.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "file_path": {"type": "string", "description": "Path to PDF publication file to preflight."},
                "pdf_path": {"type": "string", "description": "Alternative path parameter to PDF publication file."}
            },
            "required": []
        }
    },
    {
        "name": "model_spatial_journey",
        "description": "Models and evaluates a multi-threshold phenomenological spatial journey (luminance lux gradients, acoustic attenuation, volumetric compression) across custom zones or named sequences.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "sequence_name": {"type": "string", "description": "Optional preset sequence name or colon-delimited sequence string."},
                "zones": {"type": "array", "description": "List of spatial zone objects or colon-delimited zone strings ('Name:lux:dba:height_m:material:title')."},
                "output_svg": {"type": "string", "description": "Target SVG output file path."}
            },
            "required": []
        }
    },
    {
        "name": "audit_courtyard_shading",
        "description": "Audits subtractive courtyard stereotomy for self-shading adequacy against the desert standard (H/W >= 1.50).",
        "inputSchema": {
            "type": "object",
            "properties": {
                "courtyard_height": {"type": "number", "description": "Courtyard wall height in meters."},
                "courtyard_width": {"type": "number", "description": "Courtyard width in meters."},
                "solar_altitude_deg": {"type": "number", "description": "Optional solar altitude angle in degrees (default: 65.0)."}
            },
            "required": ["courtyard_height", "courtyard_width"]
        }
    },
    {
        "name": "generate_spatial_stitch_spread",
        "description": "Generates a publication-grade vector SVG monograph spread from 10 architectural archetypes using the Spatial Stitch generative design engine.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "archetype": {"type": "string", "description": "Layout archetype name (e.g. 'THE_CONSTRUCTIVE_PROOF', 'THE_PASSPORT', 'THE_5_ACT_PORTFOLIO', 'THE_MONOGRAPH_SPREAD')."},
                "format": {"type": "string", "enum": ["LANDSCAPE_16_9", "SPREAD_A4_LANDSCAPE", "SINGLE_A4_PORTRAIT", "SQUARE_1_1"], "description": "Canvas format."},
                "title": {"type": "string", "description": "Project title."},
                "output_svg": {"type": "string", "description": "Target output file path (.svg)."}
            },
            "required": []
        }
    },
    {
        "name": "audit_spatial_spread",
        "description": "Runs the Sara Bensalem 100-Point Anti-Render-Trap Audit on a generated or existing architectural spread SVG.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "svg_path": {"type": "string", "description": "Absolute path to the SVG spread file to audit."},
                "svg_file": {"type": "string", "description": "Alternative path parameter to SVG spread file."}
            },
            "required": []
        }
    },
    {
        "name": "extract_design_system_pdf",
        "description": "Extracts typographic scales, column grids, margins, and color palettes from any architectural portfolio or monograph PDF to produce a Google Stitch design-system.json structure.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "pdf_path": {"type": "string", "description": "Path to PDF monograph, portfolio, or brand guide."},
                "max_pages": {"type": "integer", "description": "Maximum pages to sample for typographic inspection (default: 10)."}
            },
            "required": ["pdf_path"]
        }
    },
    {
        "name": "compile_publication_monograph",
        "description": "Compiles a high-speed publication monograph via dual-engine Typst or W3C CSS Paged.js web-to-print pipelines.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "input_path": {"type": "string", "description": "Path to input document (.typ, .html, or manifest.json)."},
                "output_path": {"type": "string", "description": "Destination path for compiled PDF (optional)."},
                "engine": {"type": "string", "enum": ["typst", "pagedjs", "both", "auto"], "description": "Compilation engine (default: 'auto')."}
            },
            "required": ["input_path"]
        }
    }
]

runtime.apply_schema_clarifications(TOOLS)

@contextlib.contextmanager
def capture_stdout():
    old_stdout = sys.stdout
    sys.stdout = sys.stderr
    try:
        yield
    finally:
        sys.stdout = old_stdout

def handle_list_skills():
    return {
        "studio": 'Sara Bensalem Studio • Strasbourg Atelier [48°35\'05"N 07°45\'02"E]',
        "skills": [
            {"name": "portfolio-monograph", "alias": "sara-bensalem-portfolio-design", "role": "Multi-spread Swiss monograph publishing, curated looks library & Project Passports"},
            {"name": "constructive-detail", "role": "1:20 buildable wall sections across 6 assemblies & Glaser U-values (DIN 4108-3)"},
            {"name": "spatial-anatomy", "role": "1:100 regulatory plans, circulation vectors, 1500mm PMR wheelchair turning & Space for Hesitation"},
            {"name": "bioclimatic-flows", "role": "Solar geometry vectors, shading overhang depth & stack ventilation draft across 5 climate zones"},
            {"name": "interior-joinery", "role": "1:5 custom millwork reveals, shadow reveals (joint creux) & concealed hardware tolerances"},
            {"name": "grill-my-design", "role": "Socratic architectural review jury, 22 render traps & multi-round defense evaluation"},
            {"name": "spatial-choreography", "role": "Phenomenological spatial journeys, luminance lux gradients, acoustic sanctuary & subtractive courtyards"},
            {"name": "spatial-stitch", "role": "Generative Swiss 16:9 monograph vector spreads, layout archetypes & 100-point rubric audits"},
            {"name": "design-md-extractor", "role": "Design token reverse engineering from images/drawings, palette extraction & WCAG contrast audit"},
            {"name": "editorial-studio", "role": "Publication-grade prepress print preflight, FOGRA51 CMYK color compliance & typography audit"}
        ],
        "total_empirical_looks": len(load_json_resource("portfolio_looks_library.json", {})),
        "total_archetypes": len(ARCHETYPES)
    }

def _attach_skill_tools(payload):
    for entry in payload.get("skills", []):
        entry["mcp_tools"] = list(runtime.SKILL_MCP_TOOLS.get(entry.get("name"), []))
    return payload

def handle_grill(submission_text, persona="full", output_svg=None, return_questions=False, answers=None, round_num=None, typology=None):
    grill_dir = os.path.join(SKILLS_DIR, "grill-my-design", "engine")
    if "models" in sys.modules:
        mod_file = getattr(sys.modules["models"], "__file__", "") or ""
        if not mod_file.startswith(grill_dir):
            del sys.modules["models"]
    if grill_dir in sys.path:
        sys.path.remove(grill_dir)
    sys.path.insert(0, grill_dir)
    try:
        from critique_engine import GrillEngine
        from models import JuryPersona
        p_str = str(persona).lower()
        p_enum = JuryPersona.FULL_TRIBUNAL
        if p_str in ("technical", "constructive_lead", "constructive"): p_enum = JuryPersona.CONSTRUCTIVE_LEAD
        elif p_str in ("recruiter", "hiring_director", "hiring"): p_enum = JuryPersona.HIRING_DIRECTOR
        elif p_str in ("spatial", "spatial_chair"): p_enum = JuryPersona.SPATIAL_CHAIR
        elif p_str in ("environmental", "environmental_auditor"): p_enum = JuryPersona.ENVIRONMENTAL_AUDITOR
        elif p_str in ("visual", "visual_curator", "curator"): p_enum = JuryPersona.VISUAL_CURATOR
        
        engine = GrillEngine()
        report = engine.grill(submission_text, p_enum, typology_override=typology, current_round=round_num or 1)
        
        if answers and isinstance(answers, dict):
            report = engine.evaluate_defense(report, answers)
            
        svg_file = None
        if output_svg:
            engine.generate_svg_stamp(report, output_path=output_svg)
            svg_file = output_svg

        res = {
            "verdict": report.verdict,
            "overall_score": report.overall_score,
            "pre_defense_score": report.pre_defense_score,
            "typology": report.typology,
            "15s_takeaway": report.recruiter_15s_takeaway,
            "dimension_scores": [{"name": d.name, "score": d.score, "critique": d.critique} for d in report.dimension_scores],
            "vulnerabilities": [{"question": v.interrogation_question, "vulnerability": v.vulnerability_detected, "remedy": v.redline_fix, "severity": v.severity.value, "trap_id": getattr(v, "trap_id", None)} for v in report.top_vulnerabilities],
            "defense_remedies": report.defense_remedies,
            "next_crit_prompt": report.next_crit_prompt
        }
        if svg_file:
            res["svg_plate"] = svg_file
        if return_questions:
            res["ask_questions_payload"] = engine.get_ask_question_payload(report, max_questions=3, round_num=round_num)
            
        return res
    except Exception as e:
        return {"error": str(e)}

def handle_pmr_audit(door_clear, vestibule_dia, corridor_w=1600, hesitation_w=2400, output_path=None, travel_distance_m=None):
    sys.path.insert(0, os.path.join(SKILLS_DIR, "spatial-anatomy", "scripts"))
    try:
        from plan_compliance_engine import validate_plan_compliance, generate_plan_svg
        report = validate_plan_compliance(
            door_clear, vestibule_dia, corridor_w, hesitation_w, travel_distance_m=travel_distance_m
        )
        if output_path:
            generate_plan_svg(
                output_path, door_clear, vestibule_dia, corridor_w,
                hesitation_w=hesitation_w, travel_distance_m=travel_distance_m
            )
            report["svg_generated"] = output_path
        return report
    except Exception as e:
        return {"error": str(e)}

def handle_call_tool(tool_name, arguments):
    try:
        canonical, arguments, early = runtime.normalize_call(tool_name, arguments, TOOLS)
        if early is not None:
            return early
        return dispatch_tool(canonical, arguments)
    except Exception as exc:
        return runtime.exception_result(tool_name if isinstance(tool_name, str) else "", exc)

def dispatch_tool(tool_name, arguments):
    if tool_name == "list_sara_skills":
        return _attach_skill_tools(handle_list_skills())
    elif tool_name == "grill_my_design":
        text = arguments.get("submission_text")
        if not isinstance(text, str) or not text.strip():
            return runtime.tool_error("submission_text is required and must be a non-empty string.")
        persona = arguments.get("persona", "full")
        if not isinstance(persona, str) or persona.lower() not in runtime.GRILL_PERSONAS:
            return runtime.tool_error(
                "Unknown grill persona.",
                received=persona,
                valid_personas=list(runtime.GRILL_PERSONAS),
            )
        typology = arguments.get("typology")
        if typology is not None:
            if not isinstance(typology, str) or not typology.strip():
                return runtime.tool_error("typology must be a non-empty string when provided.")
            grill_dir = os.path.join(SKILLS_DIR, "grill-my-design", "engine")
            runtime._insert_skill_path(grill_dir)
            from typologies import ArchitecturalTypology
            allowed = [item.value for item in ArchitecturalTypology]
            if typology.lower() not in allowed:
                return runtime.tool_error(
                    f"Unknown typology '{typology}'.",
                    valid_typologies=allowed,
                )
            typology = typology.lower()
        round_num = arguments.get("round")
        if round_num is not None:
            number, err = runtime.require_number(arguments, ("round",), "round")
            if err:
                return err
            if abs(number - round(number)) > 1e-9 or int(round(number)) not in (1, 2, 3):
                return runtime.tool_error("round must be 1, 2, or 3.", received=round_num)
            round_num = int(round(number))
        answers = arguments.get("answers")
        if answers is not None and not isinstance(answers, dict):
            return runtime.tool_error("answers must be an object mapping dimension names to defense text.")
        return_questions = arguments.get("return_questions", False)
        if not isinstance(return_questions, bool):
            return runtime.tool_error("return_questions must be a boolean.")
        output_svg = arguments.get("output_svg")
        if output_svg is not None and not isinstance(output_svg, str):
            return runtime.tool_error("output_svg must be a file path string.")
        return handle_grill(
            text,
            persona.lower(),
            output_svg=output_svg,
            return_questions=return_questions,
            answers=answers,
            round_num=round_num,
            typology=typology
        )
    elif tool_name == "validate_pmr_and_egress":
        door, err = runtime.require_number(
            arguments, ("door_clear_width", "door_clear_mm", "door_clear"), "door_clear_width"
        )
        if err:
            return err
        vest, err = runtime.require_number(
            arguments, ("vestibule_diameter", "vestibule_diameter_mm", "vestibule_dia"), "vestibule_diameter"
        )
        if err:
            return err
        corr, err = runtime.optional_number(
            arguments, ("corridor_width", "corridor_width_mm"), "corridor_width", default=1600
        )
        if err:
            return err
        hes, err = runtime.optional_number(
            arguments, ("hesitation_width", "hesitation_width_mm"), "hesitation_width", default=2400
        )
        if err:
            return err
        travel, err = runtime.optional_number(
            arguments, ("travel_distance_m", "travel"), "travel_distance_m", default=None
        )
        if err:
            return err
        out_path = arguments.get("output_path")
        if out_path is not None and not isinstance(out_path, str):
            return runtime.tool_error("output_path must be a string.")
        return handle_pmr_audit(door, vest, corr, hes, out_path, travel_distance_m=travel)
    elif tool_name == "build_1_20_wall_section":
        sys.path.insert(0, os.path.join(SKILLS_DIR, "constructive-detail", "scripts"))
        from wall_section_builder import (
            generate_wall_section_svg, calculate_u_value, LAYERS_DB, ASSEMBLY_PRESETS, parse_custom_layers
        )
        assembly = arguments.get("assembly", "granite_hemp")
        custom_layers = None
        layers_arg = arguments.get("layers")
        if layers_arg is not None:
            if not isinstance(layers_arg, str) or not layers_arg.strip():
                return runtime.tool_error(
                    "layers must be a string 'Name:thick_mm:lambda:mu,Name2:thick:lambda:mu'."
                )
            try:
                custom_layers = parse_custom_layers(layers_arg)
            except Exception as exc:
                return runtime.tool_error(
                    f"Could not parse layers: {type(exc).__name__}: {exc}",
                    example="Lime plaster:15:0.70:10,Hemp:140:0.076:8",
                )
            if not custom_layers:
                return runtime.tool_error(
                    "layers did not contain any Name:thick_mm:lambda[:mu] items.",
                    example="Lime plaster:15:0.70:10,Hemp:140:0.076:8",
                )
        elif not isinstance(assembly, str) or assembly not in ASSEMBLY_PRESETS:
            return runtime.tool_error(
                f"Unknown assembly '{assembly}'.",
                valid_assemblies=sorted(ASSEMBLY_PRESETS.keys()),
            )
        out = arguments.get("output_path", "wall_section_1_20.svg")
        if not isinstance(out, str) or not out.strip():
            return runtime.tool_error("output_path must be a non-empty string when provided.")
        custom_name = arguments.get("name") if isinstance(arguments.get("name"), str) else None
        generate_wall_section_svg(
            out, assembly_key=assembly if not custom_layers else "granite_hemp",
            custom_layers=custom_layers, custom_name=custom_name
        )
        if custom_layers:
            u_val, thick = calculate_u_value(custom_layers)
            assembly_name = custom_name or "Bespoke Tectonic Wall Assembly"
            assembly_key = "custom"
        else:
            preset = ASSEMBLY_PRESETS[assembly]
            layers = [LAYERS_DB[k] for k in preset["layers"] if k in LAYERS_DB]
            u_val, thick = calculate_u_value(layers)
            assembly_name = preset["name"]
            assembly_key = assembly
        return {
            "status": "success",
            "file": out,
            "assembly": assembly_key,
            "assembly_name": assembly_name,
            "u_value": u_val,
            "total_thickness_mm": thick,
        }
    elif tool_name == "calculate_bioclimatic_flows":
        sys.path.insert(0, os.path.join(SKILLS_DIR, "bioclimatic-flows", "scripts"))
        from bioclimatic_calculator import (
            calculate_solar_altitude, calculate_overhang_depth, calculate_stack_ventilation,
            calculate_diurnal_thermal_lag, generate_bioclimatic_svg, CLIMATE_PRESETS
        )
        zone = arguments.get("climate_zone", "temperate_strasbourg")
        if not isinstance(zone, str) or zone not in CLIMATE_PRESETS:
            return runtime.tool_error(
                f"Unknown climate_zone '{zone}'.",
                valid_zones=sorted(CLIMATE_PRESETS.keys()),
            )
        if "latitude" in arguments and arguments["latitude"] is not None:
            lat, err = runtime.require_number(arguments, ("latitude",), "latitude")
            if err:
                return err
        else:
            lat = None
        window_h, err = runtime.optional_number(
            arguments, ("window_height_m",), "window_height_m", default=2.4
        )
        if err:
            return err
        if window_h <= 0:
            return runtime.tool_error("window_height_m must be greater than 0.", received=window_h)
        preset = CLIMATE_PRESETS[zone]
        actual_lat = lat if lat is not None else preset["latitude"]
        s, w, e = calculate_solar_altitude(actual_lat)
        overhang = calculate_overhang_depth(window_h, s)
        v, q = calculate_stack_ventilation(preset["chimney_height"], preset["delta_t"])
        lag = calculate_diurnal_thermal_lag(preset["wall_thickness_m"], preset["thermal_diffusivity"])
        out = arguments.get("output_path", "bioclimatic_flow_plate.svg")
        if not isinstance(out, str) or not out.strip():
            return runtime.tool_error("output_path must be a non-empty string when provided.")
        generate_bioclimatic_svg(out, climate_key=zone, custom_lat=lat, window_height_m=window_h)
        return {
            "status": "success",
            "climate_zone": zone,
            "zone_name": preset["name"],
            "latitude": actual_lat,
            "summer_solstice_noon": s,
            "winter_solstice_noon": w,
            "equinox_noon": e,
            "optimal_overhang_m": overhang,
            "window_height_m": window_h,
            "stack_velocity_m_s": v,
            "stack_flow_m3_s": q,
            "diurnal_lag_hours": lag,
            "wall_thickness_m": preset["wall_thickness_m"],
            "file": out
        }
    elif tool_name == "generate_1_5_joinery":
        sys.path.insert(0, os.path.join(SKILLS_DIR, "interior-joinery", "scripts"))
        from joinery_detailer import generate_joinery_svg, JOINERY_PRESETS
        detail = arguments.get("detail_type", "cabinetry_reveal")
        if not isinstance(detail, str) or detail not in JOINERY_PRESETS:
            return runtime.tool_error(
                f"Unknown detail_type '{detail}'.",
                valid_detail_types=sorted(JOINERY_PRESETS.keys()),
            )
        gap, err = runtime.optional_number(arguments, ("shadow_reveal_mm", "gap"), "shadow_reveal_mm", default=None)
        if err:
            return err
        carcase, err = runtime.optional_number(arguments, ("carcase_mm", "carcase"), "carcase_mm", default=None)
        if err:
            return err
        door_leaf, err = runtime.optional_number(arguments, ("door_leaf_mm", "door"), "door_leaf_mm", default=None)
        if err:
            return err
        deflection, err = runtime.optional_number(arguments, ("deflection_mm", "deflection"), "deflection_mm", default=None)
        if err:
            return err
        hardware = arguments.get("hardware")
        if hardware is not None and not isinstance(hardware, str):
            return runtime.tool_error("hardware must be a string.")
        out = arguments.get("output_path", "joinery_1_5_detail.svg")
        if not isinstance(out, str) or not out.strip():
            return runtime.tool_error("output_path must be a non-empty string when provided.")
        generate_joinery_svg(
            out, detail_key=detail, custom_gap=gap, custom_carcase=carcase,
            custom_door=door_leaf, custom_hardware=hardware, custom_deflection=deflection
        )
        preset = JOINERY_PRESETS[detail]
        return {
            "status": "success",
            "file": out,
            "detail_type": detail,
            "detail_name": preset["name"],
            "shadow_reveal_mm": gap if gap is not None else preset["shadow_reveal_mm"],
            "scale": "1:5",
        }
    elif tool_name == "compile_monograph_spread":
        sys.path.insert(0, os.path.join(SKILLS_DIR, "portfolio-monograph", "scripts"))
        from monograph_compiler import generate_monograph_svg
        title = arguments.get("title")
        if not isinstance(title, str) or not title.strip():
            return runtime.tool_error("title is required and must be a non-empty string.")
        loc = arguments.get("location", "Strasbourg, France")
        typo = arguments.get("typology", "Heritage Renovation & Timber Pavilion")
        if not isinstance(loc, str) or not isinstance(typo, str):
            return runtime.tool_error("location and typology must be strings.")
        look = arguments.get("look", "swiss_editorial")
        if not isinstance(look, str) or not look.strip():
            return runtime.tool_error("look must be a non-empty look id when provided.")
        looks = load_json_resource("portfolio_looks_library.json", {})
        look_warning = None
        if look not in looks:
            look_warning = (
                f"Look '{look}' is not in portfolio_looks_library.json. "
                "The compiler rendered its built-in default plate."
            )
        cols = arguments.get("columns")
        if cols is not None:
            number, err = runtime.require_number(arguments, ("columns",), "columns")
            if err:
                return err
            if abs(number - round(number)) > 1e-9 or int(round(number)) not in runtime.MONOGRAPH_COLUMNS:
                return runtime.tool_error(
                    "columns must be one of 6, 8, 9, 10, 12, 16.",
                    received=cols,
                )
            cols = int(round(number))
        asp = arguments.get("aspect")
        if asp is not None:
            if not isinstance(asp, str) or asp not in runtime.MONOGRAPH_ASPECTS:
                return runtime.tool_error(
                    "aspect must be one of 16:9, 2:1, 1:1, 4:3, a4_landscape.",
                    received=asp,
                )
        out = arguments.get("output_path", "monograph_spread.svg")
        if not isinstance(out, str) or not out.strip():
            return runtime.tool_error("output_path must be a non-empty string when provided.")
        out_dir = os.path.dirname(out)
        if out_dir:
            os.makedirs(out_dir, exist_ok=True)
        svg_code = generate_monograph_svg(
            title=title, location=loc, typology=typo, look_id=look, columns=cols, aspect_ratio=asp
        )
        with open(out, "w", encoding="utf-8") as f:
            f.write(svg_code)
        result = {"status": "success", "file": out, "title": title, "look": look}
        if look_warning:
            result["warning"] = look_warning
            result["look_applied"] = "compiler_default"
            result["available_looks"] = sorted(looks.keys())
        else:
            result["look_applied"] = look
        return result
    elif tool_name == "audit_portfolio":
        pdf_path = arguments.get("pdf_path", "")
        if not isinstance(pdf_path, str) or not pdf_path.strip():
            return runtime.tool_error("pdf_path is required and must be a path to a portfolio PDF.")
        sys.path.insert(0, os.path.join(SKILLS_DIR, "portfolio-monograph", "scripts"))
        try:
            from audit_portfolio import audit_pdf
            return audit_pdf(pdf_path)
        except Exception as e:
            return {"status": "error", "error": str(e), "file": pdf_path}
    elif tool_name == "list_portfolio_looks":
        looks = load_json_resource("portfolio_looks_library.json", {})
        look_id = arguments.get("look_id")
        if look_id is None or look_id == "":
            return {"status": "success", "total_looks": len(looks), "looks": looks}
        if not isinstance(look_id, str):
            return runtime.tool_error("look_id must be a string.", available=sorted(looks.keys()))
        if look_id not in looks:
            return {
                "status": "error",
                "error": f"Look '{look_id}' not found.",
                "available": sorted(looks.keys()),
            }
        found = dict(looks[look_id])
        found.setdefault("status", "success")
        return found
    elif tool_name == "get_architectural_movement":
        langs = load_json_resource("architectural_languages.json", {})
        raw = arguments.get("movement")
        if not isinstance(raw, str) or not raw.strip():
            return runtime.tool_error(
                "movement is required and must be a non-empty id or name.",
                available_movements=sorted(langs.keys()),
            )
        m = raw.strip().lower()
        if m in langs:
            found = dict(langs[m])
            found.setdefault("status", "success")
            found["movement_id"] = m
            return found
        matches = []
        for key, value in langs.items():
            name = str(value.get("name", "")).lower()
            if m in key or m in name:
                matches.append(key)
        if len(matches) == 1:
            found = dict(langs[matches[0]])
            found.setdefault("status", "success")
            found["movement_id"] = matches[0]
            return found
        if len(matches) > 1:
            return runtime.tool_error(
                f"Movement query '{raw}' matches more than one entry. Pass an exact id.",
                matches=matches,
            )
        return {
            "status": "error",
            "error": f"Movement '{m}' not found.",
            "available_movements": sorted(langs.keys()),
        }
    elif tool_name in ("generate_spatial_journey", "model_spatial_journey"):
        preset_error = runtime.reject_unimplemented_journey_preset(arguments)
        if preset_error:
            return preset_error
        sys.path.insert(0, os.path.join(SKILLS_DIR, "spatial-choreography", "scripts"))
        from spatial_journey_matrix import DEFAULT_ZONES, parse_sequence_arg, generate_journey_svg, SpatialZone
        seq_str = arguments.get("sequence_name") or arguments.get("sequence") or arguments.get("preset")
        out = arguments.get("output_svg") or arguments.get("output_path", "spatial_journey.svg")
        if not isinstance(out, str) or not out.strip():
            return runtime.tool_error("output_svg / output_path must be a non-empty string when provided.")
        zones_arg = arguments.get("zones")
        if zones_arg is not None and not isinstance(zones_arg, list):
            return runtime.tool_error("zones must be an array of zone objects or colon-delimited strings.")
        zones = None
        if isinstance(zones_arg, list):
            zones = []
            for index, z in enumerate(zones_arg):
                if isinstance(z, dict):
                    try:
                        zones.append(SpatialZone(
                            name=z.get("name", "Zone"),
                            phenomenological_title=z.get("phenomenological_title", z.get("title", "Threshold")),
                            target_lux=float(z.get("target_lux", z.get("lux", 300))),
                            target_dba=float(z.get("target_dba", z.get("dba", 35))),
                            ceiling_height_m=float(z.get("ceiling_height_m", z.get("height", 3.5))),
                            width_m=float(z.get("width_m", z.get("width", 3.0))),
                            material_finish=z.get("material_finish", z.get("material", "Hemp-Lime Plaster")),
                            nrc_rating=float(z.get("nrc_rating", 0.35))
                        ))
                    except (TypeError, ValueError) as exc:
                        return runtime.tool_error(
                            f"Zone {index} has a non-numeric lux, dba, height, width, or nrc field.",
                            detail=str(exc),
                            zone=z,
                        )
                elif isinstance(z, str):
                    try:
                        parsed = parse_sequence_arg(z)
                    except (TypeError, ValueError) as exc:
                        return runtime.tool_error(
                            f"Zone string {index} must look like Name:lux:dba:height_m:material:title.",
                            detail=str(exc),
                            zone=z,
                        )
                    if not parsed:
                        return runtime.tool_error(
                            f"Zone string {index} did not contain five colon-separated fields.",
                            example="Arrival:800:40:3.2:Oak:Threshold",
                            zone=z,
                        )
                    zones.extend(parsed)
                else:
                    return runtime.tool_error(
                        f"Zone {index} must be an object or a colon-delimited string.",
                        received_type=type(z).__name__,
                    )
        elif isinstance(seq_str, str) and ":" in seq_str:
            try:
                zones = parse_sequence_arg(seq_str)
            except (TypeError, ValueError) as exc:
                return runtime.tool_error(
                    "sequence_name must be Name:lux:dba:height_m:material:title pairs separated by commas.",
                    detail=str(exc),
                )
            if not zones:
                return runtime.tool_error(
                    "sequence_name did not contain any complete Name:lux:dba:height_m:material zones.",
                    received=seq_str,
                )

        if isinstance(zones_arg, list) and not zones:
            return runtime.tool_error(
                "zones is empty. Omit the field to use spatial_journey_matrix.DEFAULT_ZONES."
            )

        if not zones:
            zones = DEFAULT_ZONES
        out_svg, evaluation = generate_journey_svg(zones, output_path=out)
        return {
            "status": "success",
            "file": out_svg,
            "output_svg": out_svg,
            "verdict": evaluation["verdict"],
            "zones_count": len(zones),
            "warnings": evaluation.get("warnings", []),
            "transitions": evaluation.get("transitions", []),
            "evaluation": evaluation
        }
    elif tool_name == "audit_courtyard_shading":
        sys.path.insert(0, os.path.join(SKILLS_DIR, "spatial-choreography", "scripts"))
        from spatial_journey_matrix import audit_courtyard
        h, err = runtime.require_number(
            arguments, ("courtyard_height", "height_m"), "courtyard_height"
        )
        if err:
            return err
        w, err = runtime.require_number(
            arguments, ("courtyard_width", "width_m"), "courtyard_width"
        )
        if err:
            return err
        sol, err = runtime.optional_number(
            arguments, ("solar_altitude_deg", "solar_altitude"), "solar_altitude_deg", default=65.0
        )
        if err:
            return err
        if h <= 0 or w <= 0:
            return runtime.tool_error(
                "courtyard_height and courtyard_width must be greater than 0 metres.",
                courtyard_height=h,
                courtyard_width=w,
            )
        if sol <= 0 or sol >= 90:
            return runtime.tool_error(
                "solar_altitude_deg must be greater than 0 and less than 90.",
                received=sol,
            )
        res = audit_courtyard(height_m=h, width_m=w, solar_altitude_deg=sol)
        if isinstance(res, dict):
            res.setdefault("status", "success")
        return res
    elif tool_name in ("generate_spatial_stitch_spread", "generate_monograph_spread"):
        stitch_dir = os.path.join(SKILLS_DIR, "spatial-stitch", "engine")
        if "models" in sys.modules:
            mod_file = getattr(sys.modules["models"], "__file__", "") or ""
            if not mod_file.startswith(stitch_dir):
                del sys.modules["models"]
        if stitch_dir in sys.path:
            sys.path.remove(stitch_dir)
        sys.path.insert(0, stitch_dir)
        from spread_generator import SpreadGenerator
        from models import LayoutArchetype, CanvasFormat, ProjectPassport
        arch_str = arguments.get("archetype", "THE_CONSTRUCTIVE_PROOF")
        if not isinstance(arch_str, str) or arch_str not in LayoutArchetype.__members__:
            return runtime.tool_error(
                f"Unknown archetype '{arch_str}'.",
                valid_archetypes=list(runtime.LAYOUT_ARCHETYPES),
            )
        fmt_str, format_alias, fmt_err = runtime.resolve_canvas_format(arguments.get("format", "LANDSCAPE_16_9"))
        if fmt_err:
            return fmt_err
        title = arguments.get("title", "Project Monograph")
        if not isinstance(title, str) or not title.strip():
            return runtime.tool_error("title must be a non-empty string when provided.")
        out = arguments.get("output_svg") or arguments.get("output_path", "monograph_spread.svg")
        if not isinstance(out, str) or not out.strip():
            return runtime.tool_error("output_svg / output_path must be a non-empty string when provided.")
        prompt = arguments.get("prompt") or "Architectural publication monograph spread"
        if not isinstance(prompt, str):
            return runtime.tool_error("prompt must be a string.")
        passport_kwargs = {"title": title}
        if isinstance(arguments.get("location"), str) and arguments.get("location").strip():
            passport_kwargs["location"] = arguments["location"]
        role = arguments.get("candidate_role") or arguments.get("role")
        if role is not None:
            if not isinstance(role, str):
                return runtime.tool_error("role must be a string.")
            passport_kwargs["candidate_role"] = role
        generator = SpreadGenerator()
        archetype = LayoutArchetype[arch_str]
        fmt = CanvasFormat[fmt_str]
        passport = ProjectPassport(**passport_kwargs)
        spread = generator.generate(
            project_id="mcp_proj",
            prompt=prompt,
            archetype=archetype,
            format=fmt,
            passport=passport
        )
        out_dir = os.path.dirname(out)
        if out_dir:
            os.makedirs(out_dir, exist_ok=True)
        payload = spread.html_content if out.lower().endswith(".html") else spread.svg_content
        with open(out, "w", encoding="utf-8") as f:
            f.write(payload)
        result = {
            "status": "success",
            "file": out,
            "output_svg": out,
            "archetype": arch_str,
            "format": fmt_str,
            "title": title,
            "prompt_drawn_in_svg": False,
        }
        if format_alias:
            result["format_requested"] = format_alias
            result["format_resolved"] = fmt_str
        return result
    elif tool_name in ("audit_spatial_spread", "audit_monograph_spread"):
        stitch_dir = os.path.join(SKILLS_DIR, "spatial-stitch", "engine")
        if "models" in sys.modules:
            mod_file = getattr(sys.modules["models"], "__file__", "") or ""
            if not mod_file.startswith(stitch_dir):
                del sys.modules["models"]
        if stitch_dir in sys.path:
            sys.path.remove(stitch_dir)
        sys.path.insert(0, stitch_dir)
        from auditor import PortfolioAuditor
        from models import SpreadInstance, LayoutArchetype, CanvasFormat
        svg_file = arguments.get("svg_path") or arguments.get("svg_file") or ""
        if not isinstance(svg_file, str) or not svg_file.strip():
            return {
                "status": "error",
                "error": "Provide svg_path or svg_file pointing at an SVG spread.",
                "total_score": 0,
            }
        if not os.path.exists(svg_file):
            return {"status": "error", "error": f"SVG file not found: {svg_file}", "total_score": 0}
        with open(svg_file, "r", encoding="utf-8") as f:
            svg_content = f.read()
        spread = SpreadInstance(
            spread_id="mcp_audit",
            project_id="mcp",
            title=os.path.basename(svg_file),
            archetype=LayoutArchetype.THE_CONSTRUCTIVE_PROOF,
            format=CanvasFormat.LANDSCAPE_16_9,
            svg_content=svg_content,
            html_content=""
        )
        auditor = PortfolioAuditor()
        audit = auditor.audit(spread)
        return {
            "file": svg_file,
            "svg_path": svg_file,
            "total_score": audit.total_score,
            "passed_checks": audit.passed_checks,
            "critical_failures": audit.critical_failures,
            "constructive_remediations": audit.constructive_remediations,
            "category_scores": [
                {"name": c.category_name, "awarded": c.awarded_points, "max": c.max_points, "status": c.status}
                for c in audit.category_scores
            ]
        }
    elif tool_name == "extract_design_system_pdf":
        sys.path.insert(0, os.path.join(SKILLS_DIR, "design-md-extractor", "scripts"))
        from extract_from_pdf import extract_pdf_design
        pdf_path = arguments.get("pdf_path", "")
        if not isinstance(pdf_path, str) or not pdf_path.strip():
            return runtime.tool_error("pdf_path is required and must be a path to a PDF.")
        max_p, err = runtime.optional_int(
            arguments, ("max_pages",), "max_pages", default=10, minimum=1, maximum=500
        )
        if err:
            return err
        try:
            res = extract_pdf_design(pdf_path, max_pages=max_p)
            return {
                "status": "success",
                "pdf_path": pdf_path,
                "title": res.get("title", ""),
                "design_system": res.get("stitch_ds", {}),
                "stitch_ds": res.get("stitch_ds", {}),
                "design_md": res.get("design_md", "")
            }
        except Exception as e:
            return {"status": "error", "error": str(e), "pdf_path": pdf_path}
    elif tool_name == "compile_publication_monograph":
        sys.path.insert(0, os.path.join(SKILLS_DIR, "editorial-studio"))
        from engine.compile import compile_document
        in_path = arguments.get("input_path", "")
        if not isinstance(in_path, str) or not in_path.strip():
            return {"status": "error", "error": "input_path is required.", "input_path": in_path}
        out_path = arguments.get("output_path")
        eng = arguments.get("engine", "auto")
        if not isinstance(eng, str):
            return runtime.tool_error("engine must be a string.", valid=["typst", "pagedjs", "both", "auto"])
        extra = {}
        if "bleed" in arguments:
            extra["bleed"] = arguments["bleed"]
        if "profile" in arguments:
            extra["profile"] = arguments["profile"]
        if "benchmark" in arguments:
            if not isinstance(arguments["benchmark"], bool):
                return runtime.tool_error("benchmark must be a boolean.")
            extra["benchmark"] = arguments["benchmark"]
        if "timeout_sec" in arguments and arguments["timeout_sec"] is not None:
            timeout, err = runtime.require_number(arguments, ("timeout_sec",), "timeout_sec")
            if err:
                return err
            if timeout <= 0:
                return runtime.tool_error("timeout_sec must be greater than 0.", received=timeout)
            extra["timeout_sec"] = timeout
        try:
            res = compile_document(input_path=in_path, output_path=out_path, engine=eng, **extra)
            return res
        except Exception as e:
            return {"status": "error", "error": str(e), "input_path": in_path}
    elif tool_name == "extract_design_tokens":
        sys.path.insert(0, os.path.join(SKILLS_DIR, "design-md-extractor", "scripts"))
        from extract_from_image import extract_palette_from_image, format_design_md
        img_path = arguments.get("image_path", "")
        if not isinstance(img_path, str) or not img_path.strip():
            return runtime.tool_error("image_path is required and must be a path to an image.")
        if not os.path.isfile(img_path):
            return runtime.tool_error(f"Image not found: {img_path}", image_path=img_path)
        max_colors, err = runtime.optional_int(
            arguments, ("max_colors",), "max_colors", default=8, minimum=2, maximum=16
        )
        if err:
            return err
        try:
            palette_data = extract_palette_from_image(img_path, max_colors=max_colors)
        except Exception as exc:
            return runtime.tool_error(
                f"Could not read an image palette from {img_path}: {type(exc).__name__}: {exc}",
                image_path=img_path,
            )
        if isinstance(palette_data, dict):
            palette_data["status"] = "success"
            palette_data["design_md"] = format_design_md(palette_data)
        return palette_data
    elif tool_name == "audit_publication_preflight":
        sys.path.insert(0, os.path.join(SKILLS_DIR, "editorial-studio", "preflight"))
        from audit_publication import audit_pdf
        pdf_path = arguments.get("pdf_path") or arguments.get("file_path") or ""
        if not isinstance(pdf_path, str) or not pdf_path.strip():
            return {"status": "error", "error": "Provide pdf_path or file_path.", "file_path": pdf_path}
        extra = {}
        icc = arguments.get("icc_profile", arguments.get("icc"))
        if icc is not None:
            if not isinstance(icc, str):
                return runtime.tool_error("icc_profile must be a string.")
            extra["icc_profile"] = icc
        for key, dest, label in (
            ("safety_margin_mm", "safety_margin_mm", "safety_margin_mm"),
            ("max_tac", "max_tac", "max_tac"),
            ("min_dpi", "min_dpi", "min_dpi"),
        ):
            if key in arguments and arguments[key] is not None:
                number, err = runtime.require_number(arguments, (key,), label)
                if err:
                    return err
                extra[dest] = number
        try:
            res = audit_pdf(pdf_path, **extra)
            return res
        except Exception as e:
            return {"status": "error", "error": str(e), "file_path": pdf_path}
    elif tool_name == "orchestrate_case_study":
        return runtime.handle_orchestrate_case_study(arguments, SKILLS_DIR)
    elif tool_name == "portfolio_forensic_linter":
        return runtime.handle_portfolio_forensic_linter(arguments, SKILLS_DIR)
    elif tool_name == "extract_design_web":
        return runtime.handle_extract_design_web(arguments, SKILLS_DIR)
    elif tool_name == "prepare_stitch_payloads":
        return runtime.handle_prepare_stitch_payloads(arguments, SKILLS_DIR)
    elif tool_name == "create_project":
        return runtime.handle_create_project(arguments, SKILLS_DIR)
    elif tool_name == "get_project":
        return runtime.handle_get_project(arguments, SKILLS_DIR)
    elif tool_name == "list_projects":
        return runtime.handle_list_projects(arguments, SKILLS_DIR)
    elif tool_name == "generate_spread_from_text":
        return runtime.handle_generate_spread_from_text(arguments, SKILLS_DIR)
    elif tool_name == "edit_spreads":
        return runtime.handle_edit_spreads(arguments, SKILLS_DIR)
    elif tool_name == "generate_variants":
        return runtime.handle_generate_variants(arguments, SKILLS_DIR)
    elif tool_name == "get_spread":
        return runtime.handle_get_spread(arguments, SKILLS_DIR)
    elif tool_name == "audit_spread":
        return runtime.handle_audit_spread(arguments, SKILLS_DIR)
    else:
        return {
            "status": "error",
            "error": f"Tool '{tool_name}' not found.",
            "available_tools": [t["name"] for t in TOOLS],
        }

def main():
    for line in sys.stdin:
        if not line.strip():
            continue
        try:
            req = json.loads(line)
            method = req.get("method")
            msg_id = req.get("id")

            # JSON-RPC notifications have no id. MCP clients send these after initialize.
            if msg_id is None and isinstance(method, str) and method.startswith("notifications/"):
                continue

            if method == "initialize":
                res = {
                    "jsonrpc": "2.0",
                    "id": msg_id,
                    "result": {
                        "protocolVersion": "2024-11-05",
                        "serverInfo": {"name": "sara-bensalem-skills", "version": "1.2.0"},
                        "capabilities": {"tools": {}}
                    }
                }
            elif method == "tools/list":
                res = {"jsonrpc": "2.0", "id": msg_id, "result": {"tools": TOOLS}}
            elif method == "tools/call":
                params = req.get("params", {})
                t_name = params.get("name")
                args = params.get("arguments", {})
                with capture_stdout():
                    result_data = handle_call_tool(t_name, args)
                is_error = isinstance(result_data, dict) and (
                    result_data.get("status") == "error" or (
                        "error" in result_data and result_data.get("status") not in ("success", "SUCCESS")
                    )
                )
                res = {
                    "jsonrpc": "2.0",
                    "id": msg_id,
                    "result": {
                        "content": [{"type": "text", "text": json.dumps(result_data, indent=2)}],
                        "isError": is_error,
                    }
                }
            else:
                res = {"jsonrpc": "2.0", "id": msg_id, "error": {"code": -32601, "message": "Method not found"}}
            
            sys.stdout.write(json.dumps(res) + "\n")
            sys.stdout.flush()
        except Exception as e:
            err_res = {"jsonrpc": "2.0", "id": None, "error": {"code": -32603, "message": str(e)}}
            sys.stdout.write(json.dumps(err_res) + "\n")
            sys.stdout.flush()

if __name__ == "__main__":
    main()
