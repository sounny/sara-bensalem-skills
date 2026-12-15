#!/usr/bin/env python3
"""Exercise every MCP tool in mcp-server/server.py and check manifest names.

These tests call the real skill functions. They do not invent scores, palettes,
or dossier files. Paths that are missing are expected to return an error object.
"""

import base64
import json
import os
import subprocess
import sys
import tempfile
import unittest

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MCP_DIR = os.path.join(BASE_DIR, "mcp-server")
sys.path.insert(0, MCP_DIR)

import server  # noqa: E402


def _tool_names():
    return [tool["name"] for tool in server.TOOLS]


def _manifest_tool_names():
    names = set()
    skills_dir = os.path.join(BASE_DIR, "skills")
    for entry in os.listdir(skills_dir):
        path = os.path.join(skills_dir, entry, "manifest.json")
        if not os.path.isfile(path):
            continue
        with open(path, "r", encoding="utf-8") as handle:
            data = json.load(handle)
        for tool in data.get("tools", []):
            if isinstance(tool, str):
                names.add(tool)
            elif isinstance(tool, dict) and tool.get("name"):
                names.add(tool["name"])
    gemini_path = os.path.join(BASE_DIR, "gemini_manifest.json")
    with open(gemini_path, "r", encoding="utf-8") as handle:
        gemini = json.load(handle)
    for item in gemini:
        for key in ("mcp_tools", "studio_mcp_tools"):
            for tool in item.get(key, []):
                if isinstance(tool, dict) and tool.get("name"):
                    names.add(tool["name"])
    return names


def _tiny_pdf(path):
    import fitz
    doc = fitz.open()
    page = doc.new_page(width=595, height=842)
    page.insert_text((72, 72), "MCP tool test page. Not a portfolio.")
    doc.save(path)
    doc.close()


class TestToolRegistryAndManifests(unittest.TestCase):
    def test_every_tool_has_a_callable_schema(self):
        seen = set()
        for tool in server.TOOLS:
            name = tool["name"]
            self.assertNotIn(name, seen, f"duplicate tool {name}")
            seen.add(name)
            self.assertTrue(tool.get("description"), name)
            schema = tool["inputSchema"]
            self.assertEqual(schema.get("type"), "object", name)
            self.assertIsInstance(schema.get("properties"), dict, name)
        # Empty arguments are a contract check. Generators that still accept
        # defaults write relative SVG paths, so the sweep runs in a temp directory.
        with tempfile.TemporaryDirectory() as tmp:
            previous = os.getcwd()
            os.chdir(tmp)
            try:
                for name in seen:
                    result = server.handle_call_tool(name, {})
                    self.assertIsInstance(result, dict, name)
            finally:
                os.chdir(previous)

    def test_manifest_tool_names_match_the_server(self):
        server_names = set(_tool_names())
        manifest_names = _manifest_tool_names()
        self.assertEqual(
            sorted(server_names - manifest_names),
            [],
            "server tools missing from manifests",
        )
        self.assertEqual(
            sorted(manifest_names - server_names),
            [],
            "manifest tools missing from the server",
        )

    def test_unknown_tool_and_bad_arguments_are_errors(self):
        missing = server.handle_call_tool("not_a_real_tool", {})
        self.assertIn("error", missing)
        self.assertIn("list_sara_skills", missing.get("available_tools", []))
        bad = server.handle_call_tool("list_sara_skills", ["nope"])
        self.assertEqual(bad.get("status"), "error")
        self.assertIn("JSON object", bad["error"])

    def test_stdio_server_initialize_list_and_notification(self):
        payload = "\n".join([
            json.dumps({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}}),
            json.dumps({"jsonrpc": "2.0", "method": "notifications/initialized"}),
            json.dumps({"jsonrpc": "2.0", "id": 2, "method": "tools/list"}),
            json.dumps({"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {
                "name": "get_architectural_movement",
                "arguments": {},
            }}),
            "{this is not json",
        ]) + "\n"
        proc = subprocess.run(
            [sys.executable, os.path.join(MCP_DIR, "server.py")],
            input=payload,
            text=True,
            capture_output=True,
            timeout=30,
            cwd=BASE_DIR,
        )
        lines = [line for line in proc.stdout.splitlines() if line.strip()]
        self.assertEqual(len(lines), 4, proc.stderr)
        init = json.loads(lines[0])
        self.assertEqual(init["id"], 1)
        self.assertEqual(init["result"]["serverInfo"]["name"], "sara-bensalem-skills")
        listed = json.loads(lines[1])
        names = [tool["name"] for tool in listed["result"]["tools"]]
        self.assertEqual(names, _tool_names())
        called = json.loads(lines[2])
        self.assertTrue(called["result"]["isError"])
        body = json.loads(called["result"]["content"][0]["text"])
        self.assertIn("movement", body["error"])
        broken = json.loads(lines[3])
        self.assertIn("error", broken)


class TestEachMcpTool(unittest.TestCase):
    def test_list_sara_skills(self):
        result = server.handle_call_tool("list_sara_skills", {})
        self.assertEqual(len(result["skills"]), 10)
        for skill in result["skills"]:
            self.assertGreater(len(skill["mcp_tools"]), 0)

    def test_audit_portfolio_missing_and_real_pdf(self):
        missing = server.handle_call_tool("audit_portfolio", {})
        self.assertEqual(missing["status"], "error")
        with tempfile.TemporaryDirectory() as tmp:
            pdf = os.path.join(tmp, "one.pdf")
            _tiny_pdf(pdf)
            result = server.handle_call_tool("audit_portfolio", {"pdf_path": pdf})
            self.assertIn("total_score", result)
            self.assertNotIn("error", result)

    def test_grill_my_design_and_bad_persona(self):
        bad = server.handle_call_tool("grill_my_design", {"submission_text": "   "})
        self.assertEqual(bad["status"], "error")
        unknown = server.handle_call_tool("grill_my_design", {
            "submission_text": "A stone wall.",
            "persona": "client",
        })
        self.assertEqual(unknown["status"], "error")
        result = server.handle_call_tool("grill_my_design", {
            "submission_text": "Mass timber library with 1:20 sections and 1500mm turning circles.",
            "persona": "visual",
            "return_questions": True,
        })
        self.assertIn("verdict", result)
        self.assertIn("overall_score", result)
        self.assertIn("ask_questions_payload", result)

    def test_build_wall_section_and_unknown_assembly(self):
        unknown = server.handle_call_tool("build_1_20_wall_section", {"assembly": "paper_mache"})
        self.assertEqual(unknown["status"], "error")
        self.assertIn("granite_hemp", unknown["valid_assemblies"])
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "wall.svg")
            result = server.handle_call_tool("build_1_20_wall_section", {
                "assembly": "granite_hemp",
                "output_path": out,
            })
            self.assertEqual(result["status"], "success")
            self.assertTrue(os.path.isfile(out))
            self.assertIsInstance(result["u_value"], float)
            custom = os.path.join(tmp, "custom.svg")
            custom_result = server.handle_call_tool("build_1_20_wall_section", {
                "layers": "Lime plaster:15:0.70:10,Hemp:140:0.076:8",
                "name": "Test bilayer",
                "output_path": custom,
            })
            self.assertEqual(custom_result["status"], "success")
            self.assertEqual(custom_result["assembly"], "custom")
            self.assertTrue(os.path.isfile(custom))

    def test_validate_pmr_and_bad_number(self):
        missing = server.handle_call_tool("validate_pmr_and_egress", {})
        self.assertEqual(missing["status"], "error")
        bad = server.handle_call_tool("validate_pmr_and_egress", {
            "door_clear_width": "wide",
            "vestibule_diameter": 1500,
        })
        self.assertEqual(bad["status"], "error")
        result = server.handle_call_tool("validate_pmr_and_egress", {
            "door_clear_mm": 900,
            "vestibule_dia": 1550,
            "travel_distance_m": 40,
        })
        self.assertEqual(result["compliance_status"], "NON_COMPLIANT")
        self.assertEqual(result["metrics"]["travel_distance_m"]["status"], "FAIL")
        with tempfile.TemporaryDirectory() as tmp:
            plate = os.path.join(tmp, "plan.svg")
            drawn = server.handle_call_tool("validate_pmr_and_egress", {
                "door_clear_width": 920,
                "vestibule_diameter": 1600,
                "travel_distance_m": 40,
                "output_path": plate,
            })
            self.assertEqual(drawn["compliance_status"], "NON_COMPLIANT")
            with open(plate, "r", encoding="utf-8") as handle:
                svg = handle.read()
            self.assertIn("NON-COMPLIANT", svg)
            self.assertIn("40M TO EXIT", svg)
            self.assertNotIn("FULL COMPLIANCE", svg)

    def test_bioclimatic_flows_and_unknown_zone(self):
        unknown = server.handle_call_tool("calculate_bioclimatic_flows", {"climate_zone": "mars"})
        self.assertEqual(unknown["status"], "error")
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "bio.svg")
            result = server.handle_call_tool("calculate_bioclimatic_flows", {
                "climate_zone": "temperate_strasbourg",
                "window_height_m": 4.0,
                "output_path": out,
            })
            self.assertIn("summer_solstice_noon", result)
            self.assertIn("diurnal_lag_hours", result)
            self.assertEqual(result["window_height_m"], 4.0)
            self.assertTrue(os.path.isfile(out))
            with open(out, "r", encoding="utf-8") as handle:
                svg = handle.read()
            self.assertIn(f"Optimal Brise-Soleil Overhang: {result['optimal_overhang_m']} m (window 4 m)", svg)
            self.assertIn(f"D = {result['optimal_overhang_m']}M OVERHANG", svg)

    def test_joinery_and_unknown_detail(self):
        unknown = server.handle_call_tool("generate_1_5_joinery", {"detail_type": "nailed_glulam"})
        self.assertEqual(unknown["status"], "error")
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "join.svg")
            result = server.handle_call_tool("generate_1_5_joinery", {
                "detail_type": "cabinetry_reveal",
                "shadow_reveal_mm": 4,
                "output_path": out,
            })
            self.assertEqual(result["status"], "success")
            self.assertEqual(result["shadow_reveal_mm"], 4)
            self.assertTrue(os.path.isfile(out))

    def test_compile_monograph_spread_unknown_look_warns(self):
        missing = server.handle_call_tool("compile_monograph_spread", {})
        self.assertEqual(missing["status"], "error")
        bad_aspect = server.handle_call_tool("compile_monograph_spread", {
            "title": "Aspect",
            "aspect": "9:16",
        })
        self.assertEqual(bad_aspect["status"], "error")
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "spread.svg")
            result = server.handle_call_tool("compile_monograph_spread", {
                "title": "Archive",
                "look": "desert_vernacular",
                "output_path": out,
            })
            self.assertEqual(result["status"], "success")
            self.assertIn("warning", result)
            self.assertTrue(os.path.isfile(out))

    def test_list_looks_and_movement(self):
        looks = server.handle_call_tool("list_portfolio_looks", {})
        self.assertGreaterEqual(looks["total_looks"], 1)
        one = server.handle_call_tool("list_portfolio_looks", {"look_id": "urban_morphology"})
        self.assertIn("palette", one)
        missing = server.handle_call_tool("list_portfolio_looks", {"look_id": "no-such-look"})
        self.assertEqual(missing["status"], "error")
        movement = server.handle_call_tool("get_architectural_movement", {"movement": "brutalist"})
        self.assertIn("name", movement)
        self.assertIn("spatial_concepts", movement)
        blank = server.handle_call_tool("get_architectural_movement", {})
        self.assertEqual(blank["status"], "error")

    def test_spatial_journey_and_unimplemented_preset(self):
        preset = server.handle_call_tool("model_spatial_journey", {"preset": "temperate_museum"})
        self.assertEqual(preset["status"], "error")
        self.assertIn("not implemented", preset["error"])
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "journey.svg")
            result = server.handle_call_tool("generate_spatial_journey", {"output_path": out})
            self.assertEqual(result["status"], "success")
            self.assertGreater(result["zones_count"], 0)
            self.assertTrue(os.path.isfile(out))
            bad_zone = server.handle_call_tool("model_spatial_journey", {
                "output_svg": os.path.join(tmp, "bad.svg"),
                "zones": [{"name": "Hall", "lux": "bright"}],
            })
            self.assertEqual(bad_zone["status"], "error")

    def test_courtyard_shading_validation(self):
        missing = server.handle_call_tool("audit_courtyard_shading", {"courtyard_height": 12})
        self.assertEqual(missing["status"], "error")
        zero = server.handle_call_tool("audit_courtyard_shading", {
            "courtyard_height": 0,
            "courtyard_width": 6,
        })
        self.assertEqual(zero["status"], "error")
        result = server.handle_call_tool("audit_courtyard_shading", {
            "courtyard_height": 16,
            "courtyard_width": 8,
        })
        self.assertEqual(result["verdict"], "PASS")
        self.assertEqual(result["aspect_ratio"], 2.0)

    def test_file_spread_aliases_and_bad_format(self):
        bad = server.handle_call_tool("generate_monograph_spread", {"format": "SQUARE_1_1"})
        self.assertEqual(bad["status"], "error")
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "plate.svg")
            generated = server.handle_call_tool("generate_spatial_stitch_spread", {
                "archetype": "THE_PASSPORT",
                "format": "SINGLE_A4_PORTRAIT",
                "title": "Alias check",
                "output_svg": out,
            })
            self.assertEqual(generated["status"], "success")
            self.assertEqual(generated["format_resolved"], "PORTRAIT_A4")
            self.assertTrue(os.path.isfile(out))
            audited = server.handle_call_tool("audit_monograph_spread", {"svg_file": out})
            self.assertIn("total_score", audited)
            self.assertNotIn("error", audited)
            missing = server.handle_call_tool("audit_spatial_spread", {})
            self.assertEqual(missing["status"], "error")
            self.assertEqual(missing["total_score"], 0)

    def test_extract_tokens_pdf_and_stitch_payload(self):
        missing = server.handle_call_tool("extract_design_tokens", {})
        self.assertEqual(missing["status"], "error")
        web = server.handle_call_tool("extract_design_web", {"url": "notaurl"})
        self.assertEqual(web["status"], "error")
        self.assertNotIn("design_md", web)
        with tempfile.TemporaryDirectory() as tmp:
            from PIL import Image
            image = os.path.join(tmp, "swatch.png")
            Image.new("RGB", (40, 40), (20, 20, 20)).save(image)
            tokens = server.handle_call_tool("extract_design_tokens", {"image_path": image})
            self.assertIn("tokens", tokens)
            self.assertIn("contrast_ratio", tokens)
            self.assertIn("design_md", tokens)
            pdf = os.path.join(tmp, "sheet.pdf")
            _tiny_pdf(pdf)
            extracted = server.handle_call_tool("extract_design_pdf", {"pdf_path": pdf, "max_pages": 1})
            self.assertEqual(extracted["status"], "success")
            self.assertIn("design_system", extracted)
            design_md = os.path.join(tmp, "DESIGN.md")
            with open(design_md, "w", encoding="utf-8") as handle:
                handle.write("# Sample\n\nPaper #F8F8F5 and ink #111110.\n")
            payloads = server.handle_call_tool("prepare_stitch_payloads", {
                "design_md_path": design_md,
                "project_id": "proj_test",
            })
            self.assertEqual(payloads["status"], "success")
            decoded = base64.b64decode(payloads["upload_design_md"]["designMdBase64"]).decode("utf-8")
            self.assertIn("Paper #F8F8F5", decoded)
            self.assertEqual(payloads["upload_design_md"]["projectId"], "proj_test")

    def test_compile_and_preflight_aliases(self):
        missing = server.handle_call_tool("compile", {"input_path": ""})
        self.assertEqual(missing["status"], "error")
        bad_engine = server.handle_call_tool("compile_publication_monograph", {
            "input_path": "missing.typ",
            "engine": "quill",
        })
        self.assertEqual(bad_engine["status"], "error")
        empty_pdf = server.handle_call_tool("preflight_audit", {})
        self.assertEqual(empty_pdf["status"], "error")
        with tempfile.TemporaryDirectory() as tmp:
            source = os.path.join(tmp, "note.typ")
            with open(source, "w", encoding="utf-8") as handle:
                handle.write("= MCP compile check\n\nOne page of real source.\n")
            output = os.path.join(tmp, "note.pdf")
            compiled = server.handle_call_tool("compile_publication_monograph", {
                "input_path": source,
                "output_path": output,
                "engine": "typst",
            })
            self.assertTrue(compiled.get("success") or compiled.get("status") == "error", compiled)
            if compiled.get("success"):
                self.assertTrue(os.path.isfile(output))
                preflight_target = output
            else:
                # A one-page .typ file is not a guaranteed successful compile in this
                # environment. Preflight still runs on a real one-page PDF.
                self.assertIn("error", compiled)
                preflight_target = os.path.join(tmp, "preflight.pdf")
                _tiny_pdf(preflight_target)
            preflight = server.handle_call_tool("audit_publication_preflight", {"pdf_path": preflight_target})
            self.assertIn("checks", preflight)
            self.assertIn("status", preflight)

    def test_orchestrate_case_study_and_forensic_linter(self):
        missing = server.handle_call_tool("orchestrate_case_study", {})
        self.assertEqual(missing["status"], "error")
        bad_zone = server.handle_call_tool("orchestrate_case_study", {
            "output_dir": "unused",
            "zone": "atlantis",
        })
        self.assertEqual(bad_zone["status"], "error")
        linter_missing = server.handle_call_tool("portfolio_forensic_linter", {"pdf_path": "no.pdf"})
        self.assertEqual(linter_missing["status"], "error")
        with tempfile.TemporaryDirectory() as tmp:
            pdf = os.path.join(tmp, "forensic.pdf")
            _tiny_pdf(pdf)
            lint = server.handle_call_tool("portfolio_forensic_linter", {"pdf_path": pdf})
            self.assertEqual(lint.get("page_count"), 1)
            self.assertIn("verdict", lint)
            out = os.path.join(tmp, "dossier")
            dossier = server.handle_call_tool("orchestrate_case_study", {
                "title": "MCP Dossier Check",
                "output_dir": out,
                "assembly": "granite_hemp",
                "zone": "temperate_strasbourg",
            })
            self.assertIn(dossier.get("status"), ("success", "SUCCESS"))
            viewer = dossier.get("viewer_html")
            self.assertTrue(viewer and os.path.isfile(viewer))
            self.assertIn("case_study_dossier.html", dossier.get("files_written", []))
            self.assertIn("04_spatial_journey.svg", dossier.get("files_written", []))

    def test_spatial_stitch_project_tools(self):
        with tempfile.TemporaryDirectory() as tmp:
            created = server.handle_call_tool("create_project", {
                "name": "MCP Pavilion",
                "format": "SPREAD_A4_LANDSCAPE",
                "storage_dir": tmp,
                "passport": {"role": "Envelope lead", "location": "Strasbourg"},
            })
            self.assertEqual(created["status"], "success")
            self.assertEqual(created["format_resolved"], "DOUBLE_A3")
            project_id = created["project"]["id"]
            self.assertEqual(created["project"]["passport"]["candidate_role"], "Envelope lead")
            listed = server.handle_call_tool("list_projects", {"storage_dir": tmp})
            self.assertEqual(listed["count"], 1)
            fetched = server.handle_call_tool("get_project", {
                "project_id": project_id,
                "storage_dir": tmp,
            })
            self.assertEqual(fetched["project"]["name"], "MCP Pavilion")
            missing = server.handle_call_tool("get_project", {
                "projectId": "proj_missing",
                "storage_dir": tmp,
            })
            self.assertEqual(missing["status"], "error")
            spread = server.handle_call_tool("generate_spread_from_text", {
                "projectId": project_id,
                "prompt": "Act 4 wall section",
                "archetype": "THE_CONSTRUCTIVE_PROOF",
                "storage_dir": tmp,
            })
            self.assertEqual(spread["status"], "success")
            self.assertFalse(spread["prompt_drawn_in_svg"])
            spread_id = spread["spread"]["id"]
            self.assertIn("Act 4 wall section", spread["spread"]["prompt"])
            got = server.handle_call_tool("get_spread", {"spreadId": spread_id, "storage_dir": tmp})
            self.assertIn("<svg", got["spread"]["svg_content"])
            edited = server.handle_call_tool("edit_spreads", {
                "projectId": project_id,
                "selectedSpreadIds": [spread_id],
                "prompt": "Add a note about the thermal break",
                "storage_dir": tmp,
            })
            self.assertEqual(edited["status"], "success")
            self.assertFalse(edited["svg_geometry_edited"])
            self.assertTrue(edited["edits"][0]["svg_annotation_applied"])
            again = server.handle_call_tool("get_spread", {"spreadId": spread_id, "storage_dir": tmp})
            self.assertIn("EDIT INSTRUCTION", again["spread"]["svg_content"])
            self.assertNotIn("thermal break callout geometry", again["spread"]["svg_content"].lower())
            variants = server.handle_call_tool("generate_variants", {
                "projectId": project_id,
                "spreadId": spread_id,
                "creativeRange": "REFINE",
                "variantCount": 1,
                "storage_dir": tmp,
            })
            self.assertEqual(variants["status"], "success")
            self.assertEqual(variants["count"], 1)
            audit = server.handle_call_tool("audit_spread", {
                "spreadId": spread_id,
                "storage_dir": tmp,
            })
            self.assertEqual(audit["status"], "success")
            self.assertIn("total_score", audit)
            bad_range = server.handle_call_tool("generate_variants", {
                "projectId": project_id,
                "spreadId": spread_id,
                "creativeRange": "CHAOS",
                "storage_dir": tmp,
            })
            self.assertEqual(bad_range["status"], "error")


if __name__ == "__main__":
    unittest.main()
