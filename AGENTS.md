# Agents working in this repository

This file is for coding agents. It describes the tree, the commands that were run on 2026-12-15, and the standing rules for changes. It does not replace `README.md`, the skill pages, or the research notes.

## What the repository is

Sara Bensalem Architectural Design Skills is a studio of agent skills for craft and place-led architecture: drawings, building physics, statutory plans, joinery, spatial sequence, portfolio monographs, and prepress. The deliverables are architectural design products. Read the philosophy in `README.md` before adding features.

Author: Sara Bensalem, sara@sarabensalem.com.

## Map

| Path | Role |
|---|---|
| `README.md` | Studio overview, capability matrix, skill catalog, CLI reference, MCP configuration |
| `skills/<name>/SKILL.md` | Instructions for that skill. A checked command is appended at the bottom of each of the ten skill pages |
| `skills/<name>/scripts/` or `skills/<name>/engine/` | Command-line entry points |
| `skills/<name>/manifest.json` | Skill manifest |
| `mcp-server/server.py` | Studio MCP process. One JSON object per line on stdin and stdout |
| `mcp-server/requirements.txt` | Declares `PyMuPDF>=1.23.0` |
| `skills/spatial-stitch/engine/server.py` | Separate Spatial Stitch JSON-RPC process |
| `tests/test_skills_and_mcp.py` | Repository unittest module named in the README |
| `tests/` | Other unittest modules live beside that file |
| `skills/editorial-studio/tests/test_runner.py` | Editorial-studio tier runner |
| `scripts/` | Maintenance utilities, including `scripts/run_all_clis.py` |
| `research/`, `docs/` | Research notes and added guides. `docs/verified-commands.md` is the checked command log |
| `web/` | Site assets and Firebase hosting for the studio site |
| `gemini_manifest.json` | Gemini skill manifest at the repository root |

There is no `LICENSE` file in the tree. Do not add one. The README states MIT License and the badge links to `LICENSE`. Leave those README lines as they are.

`python3` on the check machine was Python 3.12.3. The name `python` was not on `PATH`. Command examples already in `README.md` and the skill pages use `python` or slash-command syntax. Leave those blocks in place. New examples should use a command that has been run, and should say which interpreter was used.

## How to run tests

From the repository root, after `PyMuPDF`, `Pillow`, `numpy`, and `pydantic` import successfully:

```bash
python3 -m unittest tests.test_skills_and_mcp
```

Run on 2026-12-15: `Ran 61 tests in 0.328s` and `OK`. The FutureWarning about the `fitz` module name was printed first.

```bash
python3 skills/editorial-studio/tests/test_runner.py --tier all --json /tmp/editorial-tests.json
```

Run on 2026-12-15: exit code 0. The table listed Tier 1 (56), Tier 2 (59), Tier 3 (18), and Tier 4 (14). `TOTAL 147` passed. In `test_runner.py`, the choice `all` selects `tier1` through `tier4`.

```bash
python3 skills/editorial-studio/tests/test_runner.py --tier tier5 --json /tmp/editorial-tier5.json
```

Run on 2026-12-15: exit code 1. `TOTAL 38`, passed 18, failed 8, errors 12. Tracebacks included a missing file `skills/editorial-studio/examples/monograph/monograph_typst.pdf` and a missing raster `lived_scenography_cmyk.jpg`.

`scripts/run_all_clis.py` was not run. Its result is **NOT AVAILABLE**.

## How to run a skill

Run from the repository root so the relative script paths resolve. Write outputs outside the tree, or into a directory you will not commit. SVG, PDF, and JSON products of a local check do not belong in git.

The checked commands, exit codes, and excerpts are in `docs/verified-commands.md` and at the bottom of each `SKILL.md`.

Packages imported by the commands that needed them. Pydantic is required by the design tribunal (`skills/grill-my-design/engine/models.py` imports it) and by Spatial Stitch. PyMuPDF, Pillow, and numpy are required by the PDF, image, and preflight commands:

```bash
python3 -m pip install --user 'PyMuPDF>=1.23.0' Pillow numpy pydantic
```

`playwright` was not installed. A live `extract_from_web.py` crawl is **NOT AVAILABLE**. `typst` and `pagedjs-cli` were not on `PATH`.

## MCP

Launch `mcp-server/server.py` with Python 3, with the repository root as the working directory implied by the path you pass. The README configuration blocks show Claude Desktop and Cursor shapes.

The server accepts `initialize`, `tools/list`, and `tools/call`. A checked two-line handshake is in the README "Start here" section. `tools/list` in the longer exchange returned 21 tool names:

`list_sara_skills`, `audit_portfolio`, `grill_my_design`, `build_1_20_wall_section`, `validate_pmr_and_egress`, `calculate_bioclimatic_flows`, `generate_1_5_joinery`, `compile_monograph_spread`, `list_portfolio_looks`, `get_architectural_movement`, `generate_spatial_journey`, `generate_monograph_spread`, `audit_monograph_spread`, `extract_design_tokens`, `audit_publication_preflight`, `model_spatial_journey`, `audit_courtyard_shading`, `generate_spatial_stitch_spread`, `audit_spatial_spread`, `extract_design_system_pdf`, `compile_publication_monograph`.

Starting `skills/spatial-stitch/engine/server.py` on 2026-12-15 exited 1 with `NameError: name 'Dict' is not defined` in `skills/spatial-stitch/engine/project_manager.py`. The Spatial Stitch CLI `skills/spatial-stitch/scripts/spatial_stitch.py` did run. See the verified log.

## Standing rules

- Additive only. Do not delete or shorten existing sections, skills, research docs, or files. Add a new section or a new file.
- Do not remove, correct, or reword existing claims, including counts, capabilities, and standards. When the code and a claim disagree, leave the claim and list the disagreement in the pull request description.
- Do not invent results, example outputs, testimonials, metrics, or data. Paste output from a command you ran. If you did not run it, write **NOT AVAILABLE**.
- Keep the positioning: craft and place-led architecture x AI. Do not add marketing claims, pricing, enrollment, or course information.
- Do not add a `LICENSE` file. The README states MIT License. Leave that statement in place.
- Do not deploy, and do not edit hosting or deploy configuration for skills.sarabensalem.com (`web/firebase.json`, `web/.firebaserc`, and the rest of the hosting setup).
- Tests, CI, `mcp-server/`, and skill manifests are being worked on separately. Do not change code in those areas as part of documentation work.
- Open a pull request. Do not merge it.
