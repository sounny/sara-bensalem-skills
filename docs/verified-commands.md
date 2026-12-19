# Verified commands

Commands below were run from the repository root on 2026-12-15. Interpreter: `python3`, Python 3.12.3. The name `python` was not on `PATH`. `typst` and `pagedjs-cli` were not on `PATH`.

Packages installed before the PDF, image, preflight, Spatial Stitch, and design-tribunal commands. The tribunal needs Pydantic because `skills/grill-my-design/engine/models.py` imports it. Wall sections, plans, bioclimatic plates, joinery, monograph spreads, and spatial journeys do not:

```bash
python3 -m pip install --user 'PyMuPDF>=1.23.0' Pillow numpy pydantic
```

Import check after that install: Pillow 13.0.0, numpy 1.26.4, pydantic 2.14.4, PyMuPDF 2.2.

`playwright` did not import (`ModuleNotFoundError: No module named 'playwright'`).

Outputs were written under `/tmp/sara-verify/` and are not part of this repository. ANSI color codes are omitted in the excerpts below; the words are the words the process printed.

Where a command was not run, the entry says **NOT AVAILABLE**.

## constructive-detail

```bash
python3 skills/constructive-detail/scripts/wall_section_builder.py \
  --assembly granite_hemp \
  --name "Section A-A: Exterior Monocoque" \
  --output /tmp/sara-verify/wall_section.svg \
  --json
```

Exit code 0. Opening fields of the JSON:

```json
{
  "u_val": 0.241,
  "total_thick_mm": 555,
  "r_tot": 4.155,
  "sd_tot": 43.51,
  "has_condensation": true,
  "max_risk_pa": 84.3,
  "condensate_mass_g_m2": 12.2,
  "din_4108_limit_g_m2": 500.0,
  "din_4108_pass": true
}
```

The object continues with an `interfaces` array. `/tmp/sara-verify/wall_section.svg` is 12095 bytes and starts with `<svg viewBox="0 0 1440 1000"`.

## spatial-anatomy

```bash
python3 skills/spatial-anatomy/scripts/plan_compliance_engine.py \
  --door 900 --vestibule 1500 --corridor 1400 \
  --output /tmp/sara-verify/plan.svg
```

Exit code 0. Excerpt:

```text
SARA BENSALEM SPATIAL ANATOMY & STATUTORY COMPLIANCE ENGINE (1:100)
Drawing Generated : /tmp/sara-verify/plan.svg
Compliance Status : COMPLIANT -- FULL COMPLIANCE (PMR / ADA / TRAUMA-INFORMED)
door_clear_width_mm        | 900.0 mm   | >= 830 mm        | PASS
vestibule_diameter_mm      | 1500.0 mm  | >= 1500 mm       | PASS
corridor_width_mm          | 1400.0 mm  | >= 1400 mm       | PASS
hesitation_width_mm        | 2400 mm    | >= 2000 mm       | PASS
travel_distance_m          | 24.0 m     | <= 30.0 m        | PASS
[OK] All French PMR (Arrêté 24/12/2015) & US ADA 2010 parameters satisfied.
```

`/tmp/sara-verify/plan.svg` is 6646 bytes and starts with `<svg viewBox="0 0 1200 900"`.

## bioclimatic-flows

```bash
python3 skills/bioclimatic-flows/scripts/bioclimatic_calculator.py \
  --zone hot_arid_aswan --lat 24.09 \
  --output /tmp/sara-verify/bioclimatic.svg
```

Exit code 0. Stdout:

```text
Bioclimatic flow plate successfully generated: /tmp/sara-verify/bioclimatic.svg
```

The SVG is 5838 bytes and starts with `<svg viewBox="0 0 1200 1000"`.

## interior-joinery

```bash
python3 skills/interior-joinery/scripts/joinery_detailer.py \
  --detail cabinetry_reveal --gap 3.0 --carcase 19.0 --door 22.0 \
  --output /tmp/sara-verify/joinery.svg --json
```

Exit code 0. Excerpt:

```json
{
  "title": "Bespoke Millwork & 5mm Shadow Reveal (Joint Creux)",
  "shadow_reveal_mm": 3.0,
  "carcase_mm": 19.0,
  "door_leaf_mm": 22.0,
  "slab_deflection_mm": 15.0,
  "hardware": "Blum Clip Top Blumotion 110° Concealed Hinge (Ø35mm cup, 12.8mm depth)",
  "output_svg": "/tmp/sara-verify/joinery.svg",
  "status": "COMPLIANT"
}
```

The object also contains a `swatches` array. The SVG is 8420 bytes and starts with `<svg viewBox="0 0 1200 1000"`.

## portfolio-monograph

Spread compiler:

```bash
python3 skills/portfolio-monograph/scripts/monograph_compiler.py \
  --title "Al-Qarawiyyin Archive" --location "Fes, Morocco" \
  --typology "Cultural Infrastructure" --look swiss_editorial \
  --aspect 16:9 --columns 12 \
  --output /tmp/sara-verify/spread.svg
```

Exit code 0. Stdout:

```text
Monograph spread compiled successfully to: /tmp/sara-verify/spread.svg
```

The SVG is 12534 bytes and starts with `<svg viewBox="0 0 1920 1080"`.

Case-study orchestrator:

```bash
python3 skills/portfolio-monograph/scripts/orchestrate_case_study.py \
  --title "Pavillon Tectonique" --location "Strasbourg, France" \
  --output-dir /tmp/sara-verify/dossier --json
```

Exit code 0. Stdout includes `Composite Jury Score: 79.0/100 (CONDITIONAL PASS / ADDRESS WEAK SPOTS)` and a JSON object with `"composite_score": 79` and `"verdict": "CONDITIONAL PASS / ADDRESS WEAK SPOTS"`. Stderr includes:

```text
[-] Command failed: /usr/bin/python3 /workspace/skills/spatial-choreography/scripts/spatial_journey_matrix.py --output /tmp/sara-verify/dossier/04_spatial_journey.svg --json
```

The dossier directory still contained `04_spatial_journey.svg` along with the other six plates and `case_study_dossier.html`.

Portfolio audit and forensic linter were run against a one-page PDF created in `/tmp` for the check (1101 bytes, text "Al-Qarawiyyin Archive — verification page"). That file is not a portfolio and is not in the repository.

```bash
python3 skills/portfolio-monograph/scripts/audit_portfolio.py \
  --pdf /tmp/sara-verify/verification-sheet.pdf --json
```

Exit code 1. The JSON includes `"total_score": 47`, `"verdict": "HIGH RENDER TRAP RISK (REVISE)"`, and three `traps_detected` strings beginning "Missing 1:20 Constructive Proof", "Universal Accessibility Gap", and "Scalar Disconnect".

```bash
python3 skills/portfolio-monograph/scripts/audit_portfolio.py \
  --pdf /tmp/sara-verify/verification-sheet.pdf \
  --output-json /tmp/sara-verify/audit.json
```

Exit code 2. Stderr: `unrecognized arguments: --output-json`.

```bash
python3 skills/portfolio-monograph/scripts/portfolio_forensic_linter.py \
  /tmp/sara-verify/verification-sheet.pdf --json
```

Exit code 0. The JSON includes `"page_count": 1`, `"verdict": "CLEAN"`, `"estimated_base_score": 80.0`, and a deduction `[-10.0, "Insufficient depth (1 pages < 10 pages)"]`.

## grill-my-design

`engine/models.py` imports `pydantic`. The run below happened after Pydantic 2.14.4 was installed. With user site-packages hidden, `PYTHONNOUSERSITE=1 python3 skills/grill-my-design/engine/cli.py --help` exited 1 and ended at:

```text
File "/workspace/skills/grill-my-design/engine/models.py", line 7, in <module>
    from pydantic import BaseModel, Field
ModuleNotFoundError: No module named 'pydantic'
```

```bash
python3 skills/grill-my-design/engine/cli.py \
  --text "Cantilevered glass library over a river with zero interior columns" \
  --persona technical --typology cultural_museum \
  --svg /tmp/sara-verify/crit.svg --title "River Library"
```

Exit code 1. Excerpt:

```text
Generated 16:9 Socratic Crit Sheet SVG: /tmp/sara-verify/crit.svg (18561 bytes)
VERDICT:       RENDER TRAP ALERT / SUSPECT CONSTRUCTIBILITY
SCORE:         55 / 100 (Pre-defense: 55)
TYPOLOGY:      CULTURAL_MUSEUM
```

`wc -c` on that SVG reported 18584 bytes. The file starts with `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080"`.

This invocation exited 2:

```bash
python3 skills/grill-my-design/engine/cli.py \
  --typology civic_cultural --persona technical_partner \
  --submission "All-glass cantilevered pavilion"
```

Stderr named the accepted `--typology` values: `residential_villa`, `high_rise_commercial`, `cultural_museum`, `adaptive_reuse`, `mass_timber`, `riparian_waterfront`, `urban_masterplan`, `general_commercial`. Accepted `--persona` values printed in the same usage line: `full`, `technical`, `recruiter`, `spatial`, `environmental`, `visual`.

## spatial-choreography

Courtyard audit:

```bash
python3 skills/spatial-choreography/scripts/spatial_journey_matrix.py \
  --audit-courtyard --courtyard-height 12 --courtyard-width 6
```

Exit code 0. Excerpt:

```text
SUBTRACTIVE COURTYARD SELF-SHADING AUDIT (DESERT STANDARD H/W >= 1.5)
Dimensions       : Height 12.0m x Width 6.0m
Aspect Ratio     : 2.0 (>= 1.50 (Desert Self-Shading Standard))
Solar Altitude   : 65.0°
Ground Shaded    : 93.3%
Verdict          : PASS
[PASS] Deep vertical stereotomy provides verified microclimate solar protection.
```

Demo journey:

```bash
python3 skills/spatial-choreography/scripts/spatial_journey_matrix.py \
  --demo --output /tmp/sara-verify/journey.svg --json
```

Exit code 1. The JSON includes `"verdict": "REVISE"` and this warning:

```text
Abrupt luminance transition between 'Exterior Plaza' (100000 lux) and 'Entry Portico' (700 lux). log10 delta = 2.15 > 1.8. Risk of temporary disorientation.
```

`/tmp/sara-verify/journey.svg` is 8827 bytes and starts with `<svg viewBox="0 0 1200 800"`.

```bash
python3 skills/spatial-choreography/scripts/spatial_journey_matrix.py \
  --zones "Threshold,Descent" --lux "200,60" --output /tmp/x.svg
```

Exit code 2. Usage text lists `--sequence`, `--output`, `--json`, `--demo`, `--audit-courtyard`, `--courtyard-height`, `--courtyard-width`.

`skills/spatial-choreography/scripts/courtyard_shading.py` is not in the tree. A run of that path is **NOT AVAILABLE**.

## spatial-stitch

```bash
python3 skills/spatial-stitch/scripts/spatial_stitch.py generate \
  --prompt "Civic library technical case study" \
  --archetype THE_CONSTRUCTIVE_PROOF \
  --format LANDSCAPE_16_9 \
  --title "Civic Library" \
  --output /tmp/sara-verify/stitch.svg
```

Exit code 0. Stdout:

```text
[+] Spread generated successfully: /tmp/sara-verify/stitch.svg
[+] Format: LANDSCAPE_16_9 (LANDSCAPE_16_9)
[+] Archetype: THE_CONSTRUCTIVE_PROOF
[+] Sara Bensalem 100-Point Audit Score: 100/100
    - Editorial Rigor & Typographic Discipline: 20/20
    - The Anti-Render Trap: 1:20 Wall Section: 25/25
    - Recruiter Trust & Project Passport: 20/20
    - Narrative Pacing & 5-Act Arc: 15/15
    - Materiality, Scenography & Craft: 20/20
```

The SVG is 6615 bytes.

```bash
python3 skills/spatial-stitch/scripts/spatial_stitch.py audit /tmp/sara-verify/stitch.svg
```

Exit code 0. Stdout includes `OVERALL SCORE: 100/100` and the same five lines, plus `RECOMMENDED TECTONIC REMEDIATIONS:` and `Add itemized project responsibilities to distinguish individual work from team contributions.`

```bash
python3 skills/spatial-stitch/scripts/spatial_stitch.py archetypes
```

Exit code 0. The ten names printed:

`THE_PASSPORT`, `THE_CONSTRUCTIVE_PROOF`, `THE_SPATIAL_ANATOMY`, `THE_CARTOGRAPHIC_CONTEXT`, `THE_ENVIRONMENTAL_ENGINE`, `THE_TECTONIC_TRIPTYCH`, `THE_PROCESS_MATRIX`, `THE_SCENOGRAPHIC_SPREAD`, `THE_URBAN_TERRITORY`, `THE_TYPOGRAPHIC_INDEX`.

```bash
python3 skills/spatial-stitch/scripts/spatial_stitch.py generate \
  --prompt "Civic library technical case study" \
  --archetype technical_office \
  --output /tmp/sara-verify/stitch_bad.svg
```

Exit code 2. Stderr: `invalid choice: 'technical_office'`. The usage line also listed formats `LANDSCAPE_16_9`, `DOUBLE_A3`, `PORTRAIT_A4`, `PRINT_MONOGRAPH`.

```bash
python3 skills/spatial-stitch/engine/server.py
```

Exit code 1. The traceback ends at `NameError: name 'Dict' is not defined` in `skills/spatial-stitch/engine/project_manager.py` (`_load_projects`). `python3 -m engine.server` from `skills/spatial-stitch/` failed with the same `NameError`. A successful JSON-RPC call to that process is **NOT AVAILABLE**.

## design-md-extractor

Image, using `web/og-image.jpg` from this repository:

```bash
python3 skills/design-md-extractor/scripts/extract_from_image.py \
  web/og-image.jpg --output-dir /tmp/sara-verify/image-tokens --json
```

Exit code 0. Excerpt:

```json
{
  "source_image": "og-image.jpg",
  "is_dark_mode": false,
  "contrast_ratio": 17.68,
  "wcag_aaa_compliant": true,
  "tokens": {
    "background": "#F8F9F4",
    "surface": "#E6E7E3",
    "primary": "#131211",
    "accent": "#40423D",
    "border": "#B0B1AD"
  }
}
```

The object continues with `all_extracted_colors`. The command also wrote `DESIGN.md` and `design-system.json` in that output directory.

PDF, against the same one-page `/tmp` sheet described under portfolio-monograph:

```bash
python3 skills/design-md-extractor/scripts/extract_from_pdf.py \
  /tmp/sara-verify/verification-sheet.pdf \
  --output-dir /tmp/sara-verify/extracted --max-pages 1
```

Exit code 0. Stdout:

```text
[*] Analyzing PDF: 'Verification-Sheet' (1 pages, sampling first 1)...
[+] Successfully reverse-engineered design system from 'Verification-Sheet'
[+] Generated: /tmp/sara-verify/extracted/DESIGN.md
[+] Generated: /tmp/sara-verify/extracted/design-system.json (Stitch theme ready)
[+] Base64 payload ready for stitch:upload_design_md: /tmp/sara-verify/extracted/design_md_base64.txt
```

The written `DESIGN.md` header records page count 1, trim `842.0pt x 595.0pt`, and aspect ratio `1.42`.

```bash
python3 skills/design-md-extractor/scripts/extract_from_pdf.py \
  --pdf /tmp/sara-verify/verification-sheet.pdf \
  --output-dir /tmp/sara-verify/extracted-bad
```

Exit code 2. Stderr: `unrecognized arguments: --pdf`. The usage line shows a positional `pdf_path`.

```bash
python3 skills/design-md-extractor/scripts/extract_from_web.py --help
```

Exit code 0. Usage shows a positional `url`, plus `--output-dir` and `--timeout`.

A fetch of a live URL is **NOT AVAILABLE** because `playwright` is not installed.

## editorial-studio

`command -v typst` and `command -v pagedjs-cli` both reported those programs were not on `PATH`. The shell commands `typst compile ...` and `pagedjs-cli ...` were not run. Their results are **NOT AVAILABLE**.

```bash
python3 skills/editorial-studio/engine/compile.py \
  --input skills/editorial-studio/examples/monograph/source.typ \
  --engine typst \
  --output /tmp/sara-verify/monograph.pdf
```

Exit code 0. Stdout:

```text
EDITORIAL-STUDIO UNIFIED COMPILATION COMPLETED
Engine:      typst
Input:       skills/editorial-studio/examples/monograph/source.typ
Output:      /tmp/sara-verify/monograph.pdf
Pages:       10
Duration:    0.3085s
Status:      SUCCESS
```

`/tmp/sara-verify/monograph.pdf` is 121155 bytes.

```bash
python3 skills/editorial-studio/preflight/audit_publication.py \
  /tmp/sara-verify/monograph.pdf --icc FOGRA51 \
  --json /tmp/sara-verify/preflight.json
```

Exit code 0. Excerpt:

```text
dimensions_and_bleed         PASS       10 pages inspected, 3.0mm bleed compliant
margin_safety_zone           PASS       0 safety buffer breaches
font_embedding               PASS       100.0% embedded, 0 non-embedded
image_resolution             PASS       Min effective DPI: 300.0
color_and_tac                PASS       Peak TAC: 0.0% (limit <= 320.0%)
pdfx4_compliance             PASS       OutputIntent: FOGRA51
layout_collisions            PASS       0 collisions detected
Overall Status: PASS | Score: 100/100 (APPROVED_FOR_PRESS)
Passed: 7 | Failed: 0 | Warnings: 0
```

```bash
python3 skills/editorial-studio/engine/compile.py \
  --engine typst \
  --manifest skills/editorial-studio/examples/monograph/manifest.json \
  --output /tmp/sara-verify/from-manifest.pdf
```

Exit code 1. Stderr: `Input file not found: skills/editorial-studio/examples/monograph/manifest.json`. The example directory contains `source.typ`, `source.html`, `styles.css`, `assets/`, `preflight_pagedjs.json`, and `preflight_typst.json`.

```bash
python3 skills/editorial-studio/engine/compile.py \
  --input skills/editorial-studio/examples/monograph/source.html \
  --engine pagedjs \
  --output /tmp/sara-verify/paged.pdf
```

Exit code 0. Stdout reports `Engine: pagedjs`, `Pages: 10`, `Duration: 0.1823s`, `Status: SUCCESS`. The PDF is 66576 bytes.

Preflight of that PDF:

```bash
python3 skills/editorial-studio/preflight/audit_publication.py \
  /tmp/sara-verify/paged.pdf --icc FOGRA51
```

Exit code 1. Excerpt:

```text
font_embedding               FAIL       0.0% embedded, 22 non-embedded
Overall Status: FAIL | Score: 80/100 (REJECTED)
```

The other six check rows in that report were `PASS`, including `Peak TAC: 0.0%` and `OutputIntent: FOGRA51`.

```bash
python3 skills/editorial-studio/preflight/audit_publication.py \
  --pdf /tmp/sara-verify/monograph.pdf --icc FOGRA51
```

Exit code 2. The usage line shows a positional `pdf_path` and `--json JSON_PATH`.

## MCP server

```bash
printf '%s\n' \
  '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2024-11-05","capabilities":{},"clientInfo":{"name":"docs-check","version":"0"}}}' \
  '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"audit_courtyard_shading","arguments":{"courtyard_height":12,"courtyard_width":6}}}' \
  | python3 mcp-server/server.py
```

Exit code 0. Initialize result:

```json
{"protocolVersion": "2024-11-05", "serverInfo": {"name": "sara-bensalem-skills", "version": "1.1.0"}, "capabilities": {"tools": {}}}
```

Courtyard tool text:

```json
{
  "height_m": 12.0,
  "width_m": 6.0,
  "aspect_ratio": 2.0,
  "target_aspect_ratio": ">= 1.50 (Desert Self-Shading Standard)",
  "solar_altitude_deg": 65.0,
  "shaded_ground_fraction": "93.3%",
  "self_shading_verified": true,
  "verdict": "PASS"
}
```

A second exchange sent `initialize`, then `notifications/initialized`, then `tools/list`, then `tools/call` for `list_sara_skills` and `audit_courtyard_shading`. `notifications/initialized` returned `Method not found` (`-32601`). `tools/list` returned 21 tools, named in `AGENTS.md`. The `list_sara_skills` payload included `"total_empirical_looks": 20` and `"total_archetypes": 21`. The role string in that same payload for `portfolio-monograph` says `19 curated looks`, and the role string for `grill-my-design` says `22 render traps`.

A message whose first line was `Content-Length: ...` returned `Expecting value: line 1 column 1 (char 0)` (`-32603`). The following JSON line was still handled as `initialize`.

## Tests

```bash
python3 -m unittest tests.test_skills_and_mcp
```

Exit code 0. `Ran 61 tests in 0.328s` then `OK`.

```bash
python3 skills/editorial-studio/tests/test_runner.py --tier all --json /tmp/sara-verify/editorial-tests.json
```

Exit code 0. Tiers 1–4: 56, 59, 18, and 14 tests, all passed. Total 147. Duration printed for the total line: 1.47s.

```bash
python3 skills/editorial-studio/tests/test_runner.py --tier tier5 --json /tmp/sara-verify/editorial-tier5.json
```

Exit code 1. Total 38, passed 18, failed 8, errors 12. Missing-file errors included `skills/editorial-studio/examples/monograph/monograph_typst.pdf`.

`scripts/run_all_clis.py` was not run. **NOT AVAILABLE**.
