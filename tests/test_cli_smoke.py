#!/usr/bin/env python3
"""Lightweight CLI smoke tests for skill entry points that the library suites do not launch.

Each case is a local process: --help, or one offline run that does not call a
network service. Scripts that mutate the repo or copy files to a developer
machine are syntax-checked only.
"""

import os
import py_compile
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

HELP_SCRIPTS = [
    "skills/portfolio-monograph/scripts/monograph_compiler.py",
    "skills/portfolio-monograph/scripts/audit_portfolio.py",
    "skills/portfolio-monograph/scripts/orchestrate_case_study.py",
    "skills/portfolio-monograph/scripts/portfolio_forensic_linter.py",
    "skills/constructive-detail/scripts/wall_section_builder.py",
    "skills/spatial-anatomy/scripts/plan_compliance_engine.py",
    "skills/bioclimatic-flows/scripts/bioclimatic_calculator.py",
    "skills/interior-joinery/scripts/joinery_detailer.py",
    "skills/grill-my-design/engine/cli.py",
    "skills/spatial-choreography/scripts/spatial_journey_matrix.py",
    "skills/spatial-stitch/scripts/spatial_stitch.py",
    "skills/design-md-extractor/scripts/extract_from_image.py",
    "skills/design-md-extractor/scripts/extract_from_pdf.py",
    "skills/design-md-extractor/scripts/extract_from_web.py",
    "skills/design-md-extractor/scripts/stitch_bridge.py",
    "skills/editorial-studio/engine/compile.py",
    "skills/editorial-studio/engine/typst/build_typst.py",
    "skills/editorial-studio/engine/pagedjs/build_pagedjs.py",
    "skills/editorial-studio/preflight/audit_publication.py",
]

# These scripts perform writes as soon as they are executed (repo mutation or
# copies onto a developer machine). Smoke coverage is a compile check only.
COMPILE_ONLY_SCRIPTS = [
    "scripts/integrate_jill_mehta.py",
    "scripts/repack_zip.py",
    "scripts/sync_to_drives.py",
    "scripts/sync_to_gemini_config.py",
    "scripts/update_archetypes.py",
    "scripts/update_languages.py",
    "scripts/update_rubric.py",
    "web/generate_favicon.py",
]


def _run(args):
    return subprocess.run(
        [sys.executable, *args],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )


class TestCliHelp(unittest.TestCase):
    def test_every_skill_cli_help_exits_zero(self):
        for rel in HELP_SCRIPTS:
            with self.subTest(script=rel):
                proc = _run([rel, "--help"])
                self.assertEqual(
                    proc.returncode,
                    0,
                    f"{rel} --help failed\nSTDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}",
                )
                self.assertTrue(proc.stdout.strip(), f"{rel} --help printed nothing")


class TestOfflineCliRuns(unittest.TestCase):
    def test_vector_generators_write_svg(self):
        with tempfile.TemporaryDirectory() as tmp:
            cases = [
                (
                    [
                        "skills/constructive-detail/scripts/wall_section_builder.py",
                        "--assembly", "granite_hemp",
                        "--output", os.path.join(tmp, "wall.svg"),
                    ],
                    os.path.join(tmp, "wall.svg"),
                ),
                (
                    [
                        "skills/spatial-anatomy/scripts/plan_compliance_engine.py",
                        "--door", "900",
                        "--vestibule", "1500",
                        "--corridor", "1400",
                        "--output", os.path.join(tmp, "plan.svg"),
                    ],
                    os.path.join(tmp, "plan.svg"),
                ),
                (
                    [
                        "skills/bioclimatic-flows/scripts/bioclimatic_calculator.py",
                        "--zone", "hot_arid_aswan",
                        "--lat", "24.09",
                        "--output", os.path.join(tmp, "bio.svg"),
                    ],
                    os.path.join(tmp, "bio.svg"),
                ),
                (
                    [
                        "skills/interior-joinery/scripts/joinery_detailer.py",
                        "--detail", "cabinetry_reveal",
                        "--gap", "3.0",
                        "--carcase", "19.0",
                        "--door", "22.0",
                        "--output", os.path.join(tmp, "joinery.svg"),
                    ],
                    os.path.join(tmp, "joinery.svg"),
                ),
                (
                    [
                        "skills/portfolio-monograph/scripts/monograph_compiler.py",
                        "--title", "Smoke Test Spread",
                        "--look", "swiss_editorial",
                        "--aspect", "16:9",
                        "--columns", "12",
                        "--output", os.path.join(tmp, "spread.svg"),
                    ],
                    os.path.join(tmp, "spread.svg"),
                ),
                (
                    [
                        "skills/spatial-stitch/scripts/spatial_stitch.py",
                        "generate",
                        "--prompt", "Civic library technical case study",
                        "--archetype", "THE_CONSTRUCTIVE_PROOF",
                        "--output", os.path.join(tmp, "stitch.svg"),
                    ],
                    os.path.join(tmp, "stitch.svg"),
                ),
            ]
            for args, svg_path in cases:
                with self.subTest(script=args[0]):
                    proc = _run(args)
                    self.assertEqual(proc.returncode, 0, proc.stderr or proc.stdout)
                    self.assertTrue(os.path.isfile(svg_path), svg_path)
                    with open(svg_path, "r", encoding="utf-8") as handle:
                        body = handle.read()
                    self.assertIn("<svg", body)

    def test_courtyard_audit_pass_exits_zero(self):
        proc = _run([
            "skills/spatial-choreography/scripts/spatial_journey_matrix.py",
            "--audit-courtyard",
            "--courtyard-height", "12",
            "--courtyard-width", "6",
        ])
        self.assertEqual(proc.returncode, 0, proc.stderr or proc.stdout)

    def test_grill_cli_runs_without_argument_error(self):
        proc = _run([
            "skills/grill-my-design/engine/cli.py",
            "--persona", "technical",
            "--typology", "cultural_museum",
            "--text", "A stone museum gallery with a 1:20 wall section.",
        ])
        self.assertIn(proc.returncode, (0, 1), proc.stderr)
        self.assertNotIn("Traceback", proc.stderr)
        self.assertIn("VERDICT:", proc.stdout)

    def test_design_extractors_and_forensic_linter(self):
        from PIL import Image
        import fitz

        with tempfile.TemporaryDirectory() as tmp:
            image_path = os.path.join(tmp, "swatch.png")
            Image.new("RGB", (32, 32), (32, 48, 64)).save(image_path)

            pdf_path = os.path.join(tmp, "page.pdf")
            doc = fitz.open()
            page = doc.new_page()
            page.insert_text((72, 72), "Smoke fixture page")
            doc.save(pdf_path)
            doc.close()

            image_out = os.path.join(tmp, "from_image")
            proc = _run([
                "skills/design-md-extractor/scripts/extract_from_image.py",
                image_path,
                "--output-dir", image_out,
            ])
            self.assertEqual(proc.returncode, 0, proc.stderr or proc.stdout)
            self.assertTrue(os.path.isfile(os.path.join(image_out, "DESIGN.md")))

            pdf_out = os.path.join(tmp, "from_pdf")
            proc = _run([
                "skills/design-md-extractor/scripts/extract_from_pdf.py",
                pdf_path,
                "--output-dir", pdf_out,
                "--max-pages", "1",
            ])
            self.assertEqual(proc.returncode, 0, proc.stderr or proc.stdout)
            self.assertTrue(os.path.isfile(os.path.join(pdf_out, "DESIGN.md")))

            design_md = os.path.join(tmp, "DESIGN.md")
            with open(design_md, "w", encoding="utf-8") as handle:
                handle.write("# Smoke fixture\n\nSynthetic tokens for the stitch bridge.\n")
            proc = _run([
                "skills/design-md-extractor/scripts/stitch_bridge.py",
                design_md,
            ])
            self.assertEqual(proc.returncode, 0, proc.stderr or proc.stdout)
            self.assertIn("STITCH", proc.stdout.upper())

            proc = _run([
                "skills/portfolio-monograph/scripts/portfolio_forensic_linter.py",
                pdf_path,
                "--json",
            ])
            self.assertEqual(proc.returncode, 0, proc.stderr or proc.stdout)
            self.assertNotIn("Traceback", proc.stderr)

    def test_case_study_orchestrator_writes_dossier(self):
        with tempfile.TemporaryDirectory() as tmp:
            proc = _run([
                "skills/portfolio-monograph/scripts/orchestrate_case_study.py",
                "--title", "Smoke Test Pavilion",
                "--output-dir", tmp,
                "--json",
            ])
            self.assertEqual(proc.returncode, 0, proc.stderr or proc.stdout)
            self.assertIn("composite_score", proc.stdout)


class TestMaintenanceScriptsCompile(unittest.TestCase):
    def test_side_effect_scripts_parse(self):
        for rel in COMPILE_ONLY_SCRIPTS:
            with self.subTest(script=rel):
                py_compile.compile(os.path.join(ROOT, rel), doraise=True)


if __name__ == "__main__":
    unittest.main()
