# Sara Bensalem Architectural Design Skills (`skills.sarabensalem.com`)

[![Author: Sara Bensalem](https://img.shields.io/badge/Author-Sara%20Bensalem-8E6753.svg)](mailto:sara@sarabensalem.com)
[![Web Studio](https://img.shields.io/badge/Web%20Studio-skills.sarabensalem.com-0B0D10.svg)](https://sarabensalem-skills.web.app)
[![MCP Server](https://img.shields.io/badge/MCP%20Server-stdio%20JSON--RPC-blue.svg)](mcp-server/)
[![Skills Suite](https://img.shields.io/badge/Skills-10%20Architectural%20Engines-emerald.svg)](skills/)
[![Test Suite](https://img.shields.io/badge/Tests-49%2F49%20Passing-success.svg)](tests/)
[![License: MIT](https://img.shields.io/badge/License-MIT-slate.svg)](LICENSE)

> *"A great spatial portfolio is not an art catalog or a rendering showcase. It is an architectural instrument of persuasion—proving your capacity to think in systems, resolve structural reality, and curate sensory space with uncompromising restraint."*  
> — **Sara Bensalem**, Interior Architect & Spatial Researcher

---

## Start here

This section is a way in. The philosophy, capability matrix, skill write-ups, rubric, trap autopsy, CLI reference, MCP catalog, and test notes below are unchanged.

Work from a clone of this repository:

```bash
git clone https://github.com/sounny/sara-bensalem-skills.git
cd sara-bensalem-skills
```

On the machine where these steps were checked (2026-12-15), `python3` was Python 3.12.3 and `python` was not on `PATH`. The command blocks later in this file use `python`. Use whichever name points at Python 3 on your machine. The checked commands below use `python3`.

The drawing CLIs for wall sections, plans, bioclimatic plates, joinery, monograph spreads, and spatial journeys run on the Python standard library. The design tribunal imports Pydantic (`skills/grill-my-design/engine/models.py`). PDF audit, PDF token extraction, image token extraction, preflight, and Spatial Stitch need the other packages in this install. The install was run before those commands, including the tribunal:

```bash
python3 -m pip install --user 'PyMuPDF>=1.23.0' Pillow numpy pydantic
```

After that install, `python3 -c` reported Pillow 13.0.0, numpy 1.26.4, pydantic 2.14.4, and PyMuPDF 2.2.

### First drawing

From the repository root:

```bash
python3 skills/constructive-detail/scripts/wall_section_builder.py \
  --assembly granite_hemp \
  --name "Section A-A: Exterior Monocoque" \
  --output /tmp/sara-verify/wall_section.svg \
  --json
```

Exit code 0. The JSON begins:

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

The same object continues with an `interfaces` array. The SVG is 12095 bytes and starts with `<svg viewBox="0 0 1440 1000"`. Change `/tmp/sara-verify/` to any directory you can write.

### Connect the MCP server

The configuration blocks in [Model Context Protocol (MCP) Server Integration](#-model-context-protocol-mcp-server-integration) still show how Claude Desktop, Antigravity, and Cursor launch `mcp-server/server.py`. The process reads one JSON object per line on stdin and writes one JSON object per line on stdout.

This handshake was run from the repository root:

```bash
printf '%s\n' \
  '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2024-11-05","capabilities":{},"clientInfo":{"name":"docs-check","version":"0"}}}' \
  '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"audit_courtyard_shading","arguments":{"courtyard_height":12,"courtyard_width":6}}}' \
  | python3 mcp-server/server.py
```

Exit code 0. The first response result was:

```json
{"protocolVersion": "2024-11-05", "serverInfo": {"name": "sara-bensalem-skills", "version": "1.1.0"}, "capabilities": {"tools": {}}}
```

The courtyard tool returned `"aspect_ratio": 2.0`, `"shaded_ground_fraction": "93.3%"`, `"self_shading_verified": true`, `"verdict": "PASS"`.

A longer exchange in the same session also sent `notifications/initialized`. The server answered `{"code": -32601, "message": "Method not found"}` for that line, then still answered the following `tools/list` and `tools/call` lines. A line that began with `Content-Length:` produced `{"code": -32603, "message": "Expecting value: line 1 column 1 (char 0)"}`.

### Skill index

Each link opens that skill's `SKILL.md`. A checked command is at the bottom of each file, and the full run log is [docs/verified-commands.md](docs/verified-commands.md).

| Skill | Page |
|---|---|
| `portfolio-monograph` | [skills/portfolio-monograph/SKILL.md](skills/portfolio-monograph/SKILL.md) |
| `constructive-detail` | [skills/constructive-detail/SKILL.md](skills/constructive-detail/SKILL.md) |
| `spatial-anatomy` | [skills/spatial-anatomy/SKILL.md](skills/spatial-anatomy/SKILL.md) |
| `bioclimatic-flows` | [skills/bioclimatic-flows/SKILL.md](skills/bioclimatic-flows/SKILL.md) |
| `interior-joinery` | [skills/interior-joinery/SKILL.md](skills/interior-joinery/SKILL.md) |
| `grill-my-design` | [skills/grill-my-design/SKILL.md](skills/grill-my-design/SKILL.md) |
| `spatial-choreography` | [skills/spatial-choreography/SKILL.md](skills/spatial-choreography/SKILL.md) |
| `spatial-stitch` | [skills/spatial-stitch/SKILL.md](skills/spatial-stitch/SKILL.md) |
| `design-md-extractor` | [skills/design-md-extractor/SKILL.md](skills/design-md-extractor/SKILL.md) |
| `editorial-studio` | [skills/editorial-studio/SKILL.md](skills/editorial-studio/SKILL.md) |

Agents working in this tree should read [AGENTS.md](AGENTS.md). People changing the repo should read [CONTRIBUTING.md](CONTRIBUTING.md).

---

## 🏛️ Philosophy: Spatial Design Products, Not Web/Software UI

**Sara Bensalem Architectural Design Skills** is an open agentic studio and Model Context Protocol (MCP) server engineered specifically for **physical, architectural, and spatial design deliverables**.

While modern AI coding tools, Python engines, and vector libraries power generation under the hood, **these skills are not for building software UIs or web apps**. Instead, they empower architects, interior designers, urban researchers, and AI pair programmers to produce tangible, high-converting **Architectural Design Products**:

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                   FULL-SPECTRUM ARCHITECTURAL DESIGN PRODUCTS SUITE                    │
├──────────────────────────┬───────────────────────────┬─────────────────────────────────┤
│ 1. Portfolios & Books    │ 2. Architectural Drawings │ 3. Concept Diagrams & Physics   │
│ • Swiss A4/16:9 spreads  │ • Scaled plans (1:50/100) │ • Solar geometry & shading arcs │
│ • 20% opacity numbers    │ • 1:20 wall sections      │ • Buoyancy stack ventilation    │
│ • Scannable passports    │ • Glaser hygrothermal     │ • Courtyard aspect stereotomy   │
├──────────────────────────┼───────────────────────────┼─────────────────────────────────┤
│ 4. Craft & Joinery       │ 5. Socratic Defense       │ 6. Editorial Prepress Print     │
│ • 1:5 custom millwork    │ • 28 lethal render traps  │ • Dual-engine Typst + Paged.js  │
│ • 3mm shadow reveals     │ • 7 context typologies    │ • PDF/X-4 CMYK press compliance │
│ • Hardware clearances    │ • 16:9 vector crit sheets │ • TAC ≤ 320%, 3mm print bleeds  │
└──────────────────────────┴───────────────────────────┴─────────────────────────────────┘
```

---

## 🌐 The Multi-Scale Architectural Continuum (Capability Matrix)

The system establishes an unbroken, multi-scale continuum connecting territorial analysis down to millimeter-scale fabrication and editorial publishing:

```
Macro Urban Context & Territory (1:2000 / 1:500)
       │
       ▼
Bioclimatic Flows & Environmental Thermodynamics (Solar Azimuth / Stack Buoyancy / Mass Damping)
       │
       ▼
Spatial Anatomy & Statutory Regulatory Planning (1:100 PMR / ADA / Emergency Egress)
       │
       ▼
Constructive Detailing & Tectonic Proof (1:20 Wall Sections / DIN 4108 Glaser Condensation)
       │
       ▼
Craft & Interior Millwork (1:5 Custom Cabinetry / 3mm Shadow Reveals / Hardware Clearances)
       │
       ▼
Phenomenological Choreography & Sensory Trajectories (Lux / dBA / Volumetric Stereotomy)
       │
       ▼
Socratic Defense Tribunal & Lethal Render Trap Elimination (28 Traps / 7 Typologies / 5 Personas)
       │
       ▼
Generative Layout & Spatial Systems (Spatial Stitch / 10 Archetypes / Modular Grids)
       │
       ▼
Visual System Extraction & Reverse Engineering (DESIGN.md / PDF & Web Color/Font Quantization)
       │
       ▼
Editorial Publishing & Prepress Print Compliance (Typst / Paged.js / PDF/X-4 CMYK / Preflight)
```

### Multi-Scale Synthesis Matrix

| Scale / Domain | Primary Skill | Secondary Skill | Inputs | Physical / Statutory Grounding | Primary Deliverables |
|:---|:---|:---|:---|:---|:---|
| **Macro Urban & Context** | `portfolio-monograph` | `spatial-choreography` | Site coordinates, GIS bounds, transit nodes | CPTED sightlines, 5-min isochrones, FAR/coverage | Scaled urban transect SVG, territory context plate |
| **Bioclimatic & Physics** | `bioclimatic-flows` | `spatial-choreography` | Latitude, chimney height $h$, $\Delta T$, climate zone | $Q = C_d A \sqrt{2gh\frac{\Delta T}{T}}$, $\phi = \frac{d}{2}\sqrt{\frac{24}{\pi\alpha}}$ | Solar altitude plate, stack ventilation vector diagram |
| **Statutory Planning** | `spatial-anatomy` | `portfolio-monograph` | Door clear width, vestibule $\varnothing$, corridor width | French PMR Arrêté 2015, US ADA 2010, IBC Ch 10 | 1:100 plan with 1500mm PMR circles, egress vectors |
| **Tectonic Envelope** | `constructive-detail` | `grill-my-design` | Assembly preset, custom layer stack | Glaser DIN 4108-3 / EN ISO 13788, ISO 128 lineweights | 1:20 wall section SVG, Glaser U-value curve |
| **Interior Joinery** | `interior-joinery` | `spatial-stitch` | Preset detail, gap, carcase, leaf, hardware | 3mm shadow reveals, Blum/Hettich 12.8mm cup depth | 1:5 millwork SVG, material triptych swatches |
| **Spatial Sequence** | `spatial-choreography` | `grill-my-design` | Sequence zones, lux, dBA, heights | $\Delta E = \log_{10} \le 1.8$, $H/W \ge 1.5$ courtyard self-shading | Spatial trajectory curve, courtyard audit SVG |
| **Socratic Audit** | `grill-my-design` | `portfolio-monograph` | Project statement, drawings, persona | 28 Lethal Render Traps, 7 typologies, 5 personas | 16:9 vector crit sheet, `ask_question` payload |
| **Spread Generation** | `spatial-stitch` | `portfolio-monograph` | Archetype, format, title, prompt | 10 Archetypes, 8/12/16 col Swiss grid, baseline rhythm | Publication-ready 16:9 vector spread SVG/HTML5 |
| **Visual Ingestion** | `design-md-extractor` | `spatial-stitch` | Live URL, PDF document | Computed DOM styles, PyMuPDF font/vector quantization | `DESIGN.md`, `design-system.json`, Stitch payload |
| **Editorial Publishing** | `editorial-studio` | `portfolio-monograph` | Project manifest, content assets | PDF/X-4, FOGRA51/52 CMYK, TAC $\le 320\%$, baseline lock | Press-ready monograph PDF, preflight audit JSON |

---

## 📦 The 10 Canonical Architectural Skills

All 10 architectural skills are modular, self-contained packages located under `skills/`:

### 1. `portfolio-monograph` (alias `sara-bensalem-portfolio-design`)
- **Directory**: `skills/portfolio-monograph/`
- **Focus**: Master spatial portfolio design, Swiss grid curation, and architectural critique.
- **Capabilities**: 
  - Compiles Swiss spreads across 20 empirical looks (Swiss Editorial, French Luxury, Brutalist Tectonics, Indic Spatial Systems, etc.) with modular column grids (6 to 16 cols).
  - Quantitative 100-point structural portfolio audit engine evaluating page count, aspect ratios, word count, and anti-render-trap redline alerts.
  - HTML5 Technical Dossier synthesis via `orchestrate_case_study.py`.
  - Forensic PDF linter (`portfolio_forensic_linter.py`) detecting flattened rasters, metadata copy-paste leaks, and inverted drawings.
- **CLI Commands**:
  ```bash
  python skills/portfolio-monograph/scripts/monograph_compiler.py --help
  python skills/portfolio-monograph/scripts/audit_portfolio.py --help
  python skills/portfolio-monograph/scripts/orchestrate_case_study.py --help
  python skills/portfolio-monograph/scripts/portfolio_forensic_linter.py --help
  ```
- **MCP Tools**: `compile_monograph_spread`, `audit_portfolio`, `list_portfolio_looks`, `get_architectural_movement`, `orchestrate_case_study`, `portfolio_forensic_linter`.

### 2. `constructive-detail`
- **Directory**: `skills/constructive-detail/`
- **Focus**: 1:20 constructive wall sections and hygrothermal physics.
- **Capabilities**:
  - Calibrated ISO 128 stroke hierarchy (0.50mm cut, 0.25mm boundary, 0.13mm hairline).
  - Continuous thermal break validation, EPDM flashings, and Passivhaus/RE2020 U-value calculation.
  - Glaser interstitial condensation analysis (DIN 4108-3 / EN ISO 13788 Magnus-Tetens vapor pressures).
  - 6 empirical presets: `granite_hemp`, `tropical_timber`, `terracotta_cavity`, `nubian_sandstone`, `alpine_monocoque`, `commercial_curtain`.
- **CLI Command**:
  ```bash
  python skills/constructive-detail/scripts/wall_section_builder.py --assembly granite_hemp --output wall.svg
  ```
- **MCP Tool**: `build_1_20_wall_section`.

### 3. `spatial-anatomy`
- **Directory**: `skills/spatial-anatomy/`
- **Focus**: 1:100 statutory regulatory planning and universal accessibility.
- **Capabilities**:
  - Validates French PMR (Arrêté du 24 décembre 2015), US ADA 2010, and IBC Chapter 10 egress codes.
  - Audits 1500mm wheelchair turning circles, 900mm clear door openings, and corridor travel distances.
  - Generates 1:100 scaled vector plans with dashed PMR clearance circles, egress paths, and statutory compliance badges.
- **CLI Command**:
  ```bash
  python skills/spatial-anatomy/scripts/plan_compliance_engine.py --door 900 --vestibule 1500 --corridor 1400 --output plan.svg
  ```
- **MCP Tool**: `validate_pmr_and_egress`.

### 4. `bioclimatic-flows`
- **Directory**: `skills/bioclimatic-flows/`
- **Focus**: Environmental physics, solar geometry, and passive ventilation loops.
- **Capabilities**:
  - Astronomical solar altitude equations ($\alpha = 90^\circ - |\text{lat} - \delta|$) across equinoxes and solstices within $0.1^\circ$ precision.
  - Architectural overhang depth calculation proportional to solar cut-off angles.
  - Thermodynamic stack buoyancy cross-ventilation velocities ($Q = C_d A \sqrt{2gh\Delta T/T_{in}}$).
  - Diurnal thermal mass phase lag calculation ($\phi = \frac{d}{2}\sqrt{24/(\pi\alpha)}$).
  - 5 climate presets: `temperate_strasbourg`, `mediterranean_alexandria`, `hot_arid_aswan`, `composite_bhopal`, `tropical_bandung`.
- **CLI Command**:
  ```bash
  python skills/bioclimatic-flows/scripts/bioclimatic_calculator.py --zone hot_arid_aswan --lat 24.09 --output bioclimatic.svg
  ```
- **MCP Tool**: `calculate_bioclimatic_flows`.

### 5. `interior-joinery`
- **Directory**: `skills/interior-joinery/`
- **Focus**: 1:5 custom millwork fabrication detailing and hardware integration.
- **Capabilities**:
  - 3mm shadow reveals (*joint creux*) preventing hygroscopic timber binding.
  - Deflection head channels (15mm live-load slab sag tolerance).
  - Concealed hardware routing clearances (Blum Clip Top Blumotion, Hettich Sensys 12.8mm cup depths, Blum Movento runners).
  - 5 empirical presets: `cabinetry_reveal`, `riparian_deck_pin`, `jali_screen_pocket`, `sliding_pocket_door`, `stone_wood_shadow`.
- **CLI Command**:
  ```bash
  python skills/interior-joinery/scripts/joinery_detailer.py --detail cabinetry_reveal --gap 3.0 --carcase 19.0 --door 22.0 --output joinery.svg
  ```
- **MCP Tool**: `generate_1_5_joinery`.

### 6. `grill-my-design`
- **Directory**: `skills/grill-my-design/`
- **Focus**: Socratic architectural design review tribunal and portfolio cross-examination.
- **Capabilities**:
  - Rigorous 3-phase Socratic interrogation protocol identifying all 28 lethal render & portfolio traps.
  - 7 context-aware typologies (Civic & Cultural, High-Density Housing, Hospitality & Retreat, Educational & Academic, Heritage Adaptive Reuse, Infrastructure & Transit, High-Rise & Commercial).
  - 5 jury personas: Technical Partner, Academic Theorist, Commercial Developer, Climate Resiliency Auditor, Visual Curator.
  - ANSI-colored terminal CLI, automated defense rescoring, and 16:9 vector SVG crit sheets with tribunal seals.
- **CLI Command**:
  ```bash
  python skills/grill-my-design/engine/cli.py --typology civic_cultural --persona technical_partner --submission "All-glass cantilevered pavilion"
  ```
- **MCP Tool**: `grill_my_design`.

### 7. `spatial-choreography`
- **Directory**: `skills/spatial-choreography/`
- **Focus**: Phenomenological spatial trajectories, emotional thresholds, and courtyard stereotomy.
- **Capabilities**:
  - Luminance lux choreography auditing maximum transition steps ($\Delta E = \log_{10}(E_1/E_2) \le 1.8$).
  - Acoustic sanctuary attenuation gradients (dBA tracking across public to contemplative zones).
  - Volumetric compression ratios ($H_{\text{entry}}/H_{\text{hall}} \approx 0.35\text{--}0.45$).
  - Subtractive courtyard stereotomy ($H/W \ge 1.50$ self-shading microclimate validation).
- **CLI Command**:
  ```bash
  python skills/spatial-choreography/scripts/spatial_journey_matrix.py --demo --output journey.svg
  ```
- **MCP Tools**: `model_spatial_journey`, `audit_courtyard_shading`.

### 8. `spatial-stitch`
- **Directory**: `skills/spatial-stitch/`
- **Focus**: Generative design system for architectural spreads and publication documents.
- **Capabilities**:
  - Google Stitch-style project management and spread generation across 10 layout archetypes.
  - Swiss 8, 12, and 16-column modular grids with synchronized dual baseline grids.
  - Variant generation engine comparing layouts, color palettes, and typographic hierarchies.
  - Automated spread audit detecting unaligned containers, orphan text, and missing passports.
- **CLI Command**:
  ```bash
  python skills/spatial-stitch/scripts/spatial_stitch.py generate --prompt "Civic library technical case study" --archetype technical_office
  ```
- **MCP Tools**: `create_project`, `get_project`, `list_projects`, `generate_spread_from_text`, `edit_spreads`, `generate_variants`, `get_spread`, `audit_spread`.

### 9. `design-md-extractor`
- **Directory**: `skills/design-md-extractor/`
- **Focus**: Reverse-engineering `DESIGN.md` specifications from live websites and PDF monographs.
- **Capabilities**:
  - Headless Playwright crawler extracting computed DOM styles, font weights, line-heights, and color tokens.
  - PyMuPDF vector and typography extractor with Pillow octree color quantization.
  - Generates publication-grade `DESIGN.md` tokens, Tailwind CSS themes, Typst stylesheets, and Google Stitch base64 payloads.
- **CLI Commands**:
  ```bash
  python skills/design-md-extractor/scripts/extract_from_pdf.py --pdf monograph.pdf --output-dir extracted/
  python skills/design-md-extractor/scripts/extract_from_web.py --url https://example.com --output-dir extracted/
  ```
- **MCP Tools**: `extract_design_pdf`, `extract_design_web`.

### 10. `editorial-studio`
- **Directory**: `skills/editorial-studio/`
- **Focus**: Production-grade Antigravity publishing, monograph engineering, and prepress print production.
- **Capabilities**:
  - Decoupled multi-agent assembly of 5 personas: Art Director, Typographer, Compositor, Tectonic Detailer, Preflight Auditor.
  - Dual-engine compilation orchestrating Typst and Paged.js web-to-print compilation.
  - Automated prepress audit: PDF/X-4 compliance, FOGRA51/52 CMYK verification, Total Area Coverage ($\text{TAC} \le 320\%$), 3.0mm bleeds, 5.0mm safety margins, 100% font subsetting, and AABB collision linting.
  - 5-tier test harness containing 37 tests.
- **CLI Commands**:
  ```bash
  python skills/editorial-studio/engine/compile.py --input monograph.typ --engine typst --output monograph.pdf
  python skills/editorial-studio/preflight/audit_publication.py --pdf monograph.pdf --icc FOGRA51
  ```
- **MCP Tools**: `compile`, `preflight_audit`.

---

## 📊 The 100-Point Sara Bensalem Rubric & Benchmark Matrix

Every portfolio and monograph is evaluated through the 100-point Sara Bensalem rubric, separating cosmetic styling from genuine architectural competence:

| Rubric Category | Max Pts | Core Criteria & Statutory Requirements |
|:---|:---:|:---|
| **1. Constructive Detailing & Tectonics** | **25** | Verifiable 1:20 wall sections, 1:10 waterproofing tanking, 1:5 joinery reveals, exact millimeter callouts, material assemblies (EPDM, PIR, R.C., thermal breaks, Glaser condensation checks). |
| **2. Spatial Anatomy & Statutory Egress** | **20** | Multi-axis column grids (1–21, A–J), 1500mm PMR wheelchair turning envelopes, 900mm door arcs, travel distances (<45m), door/window schedules, fire stair pressurization. |
| **3. Bioclimatic & Environmental Physics** | **15** | Solar azimuth orientation, seasonal sun angles, passive thermodynamic loops, daylight autonomy (sDA > 75%), slope hydrology, thermal mass phase lag calculations. |
| **4. Recruiter Trust & Professional Presence** | **20** | Academic credentials, accredited degrees, zero typos, zero placeholder Latin text, professional contact coordinates, clean sanitized PDF metadata. |
| **5. Typographic & Visual Grid Integrity** | **20** | 12-column Swiss modular grid, synchronized dual baseline grid, Neue Haas Grotesk typography, Project Passports, WCAG AAA contrast (>7:1). |
| **Day-1 Commercial Billability Multiplier** | **Mult** | Tender-ready cutting schedules, door/window schedules, MEP coordination sleeves, Revit/BIM parameterization. Multiplies hiring conversion likelihood. |
| **TOTAL EVALUATION** | **100** | **Tier-1 Studio Pass Mark: $\ge 85 / 100$. Remediation / Reject: $< 65 / 100$.** |

### Benchmark Reference Matrix (The 4 Quadrants)

```
                                    Macro-Scale Urban Systems
                                               ▲
                                               │
                   QUADRANT 2: REGENERATIVE SYSTEMS │ QUADRANT 1: TECHNICAL OFFICE
                   Palak Bhattad (91.0)        │ Arch. Rawand Tarawneh (94.5)
                   Elif Sude Çetin (92.0)      │ Salma Sameh (95.0)
                   Jill Mehta (93.0)           │ Sanawer Nahid (97.0)
                   Pearl Gupta (97.0)          │ Claudia Hatem (75.0)
                                               │ Omar Nader Gafer (78.5)
                                               │ Glady Munigety (85.0)
                                               │ Garvit Kandpal (78.5)
                                               │ Mena Refaat (77.0)
                   Omar El-Sherief (88.0)
High Narrative & ──────────────────────────────┼────────────────────────────── High Construction
Storytelling Vision                            │                              Rigor & Working Blueprints
                   QUADRANT 3: FATAL RENDER    │ QUADRANT 4: CRAFT SPECIFIER
                   TRAP / UNDERGRAD COURSES    │ Loan Lubrano (89.0)
                   Sama Ahmed Hassaan (45.0)   │ Tanvi Dharmadhikari (92.5)
                                               │ Aditya Kawarkhe (93.5)
                                               │ Daniya Ayman (78.0)
                                               │ Joe Paul Joy (76.0)
                                               │ Jade Denou Martin (74.0)
                                               ▼
                                    Micro-Scale Interior & Joinery
```

---

## ⚠️ The 28 Lethal "3D Render & Portfolio Traps" Autopsy

Hiring partners and jury chairs reject 75% of applicants due to cosmetic 3D render and publishing traps. Our skills detect, flag, and remedy all 28 failure modes across 58+ international portfolios:

| # | The Lethal Render Trap | Why It Fails in Reality | How to Fix It (The Tectonic Rescue) |
|:---:|:---|:---|:---|
| **1** | **The Floating Glass Box** | Greenhouse solar overheating (>45°C), thermal shock cracking. | Recess head/sill frames into floor/ceiling; specify triple glazing with Low-E coating and motorized external venetian louvers ($\text{SHGC} \le 0.22$). |
| **2** | **The Magic Cantilever Stair** | Treads shear plaster wall on day one; code violation without handrails. | Conceal a $250 \times 100 \times 8\text{mm}$ steel box stringer inside the wall; slide solid oak sleeves over steel tubes; add structural glass guard (1.5 kN/m). |
| **3** | **The Zero-Reveal Millwork** | Seasonal hygroscopic wood expansion (2–3mm/m) causes doors to jam. | Detail a deliberate 3mm black shadow line reveal around all perimeter cabinet edges and against site plaster. |
| **4** | **The Cantilevered Stone Slab** | Natural stone has near-zero tensile strength (4–6 MPa); snaps under self-weight. | Build an internal welded RHS steel chassis; clad in lightweight aluminum honeycomb stone panels (Aerolam). |
| **5** | **The Uninsulated Rammed-Earth Wall** | Capillary groundwater suction wicks 1.2m up; frost expands 9%, causing base collapse. | Elevate earth wall 300mm on insulated hydraulic lime concrete plinth; install dual EPDM damp-proof courses and French perimeter drains. |
| **6** | **The Frameless Timber-on-Water Deck** | Capillary rot and fungal decay disintegrate timber within 18 months. | Drive hot-dip galvanized helical screw piles; elevate posts 300mm above 100-yr flood level; install continuous EPDM capillary breaks. |
| **7** | **The Sharp 90° High-Rise Tower** | Coherent cross-wind vortex shedding induces dynamic sway; shears curtain wall gaskets. | Chamfer corners with 15% building radius; add aerodynamic wind relief slots; use 4-sided structural silicone with $\pm 25\text{mm}$ drift bellows. |
| **8** | **The Unanchored Ceiling Duct** | Mechanical vibrations transmit through rigid timber walls, destroying acoustic ratings ($\text{NC} > 40$). | Provide inline silencer splitter baffles (2400mm); sleeve ducts through 50mm elastomeric acoustic collars (Sylomer); keep air speed $< 1.5\text{ m/s}$. |
| **9** | **The Full-Height Jamming Pocket Door** | Live-load ceiling slab sag (10–12mm) crushes carriage tracks; unsealed pocket leaks sound. | Install extruded aluminum deflection head channels allowing 15mm sag; add automatic drop-down acoustic seals (Athmer Schall-Ex). |
| **10** | **The Red/Green Cockpit / Dashboard** | Protanopic and deuteranopic colorblind users (8% of men) cannot see emergency alerts. | Enforce redundant visual encoding: pair color with shape geometry (triangles for caution, octagons for danger), audio chimes, and haptic pulses. |
| **11** | **The Grey-on-Grey / Beige UI** | Contrast ratio of $< 2:1$ violates WCAG 2.1 AAA, creating extreme eye strain in daylight. | Mandate minimum 7:1 contrast ratio for all analytical body text using dark titanium glassmorphic tokens (`#0B0F17` substrate, `#F1F5F9` text). |
| **12** | **The 100-Page Student Dump** | Reviewers abandon portfolio after 45 seconds due to cognitive fatigue. | Curate down to 5 flagship projects using the 5-Act Narrative; edit out school exercises; move secondary drawings to online archive links. |
| **13** | **The Placeholder Latin Leak** | Leaving `Lorem ipsum` in Table of Contents or body text signals zero quality control. | Replace with a disciplined 3-line Curatorial Statement defining candidate's specific design thesis and methodology. |
| **14** | **The Poster Screenshot Infill Hack** | Pasting vertical A1/A2 presentation boards into horizontal 16:9 slides produces 3.5pt unreadable text. | Dissect the raw vector assets; re-layout across a strict 12-column Swiss grid across 4 dedicated editorial pages. |
| **15** | **The Fake CAD Section Trap** | Labeling flat 2D unrendered wall elevations as "SECTION A-A" with zero slab or footing thickness. | Cut true building sections showing 250mm reinforced concrete slab, screed to fall, suspended ceiling plenum, and thermal insulation. |
| **16** | **The Impossible Spatial Math Error** | Gross dimensional blunders (e.g. claiming a bedroom suite is 3.1 m² when a bed alone is 3.2 m²). | Calculate exact Gross & Net Internal Areas (GIA/NIA); verify furniture clearances against PMR/ADA wheelchair turning circles. |
| **17** | **The Wasted Manufacturer Credential** | Listing Knauf, CMB, or Autodesk training on CV, but showing zero manufacturer-grade details. | Add dedicated 1:20 working detail plates citing exact manufacturer systems (Knauf W112 drywall, CMB tanking slurries). |
| **18** | **The Flattened Raster Print Trap** | Flattening vector drawings into heavy raster images destroys lineweight hierarchy and bloats file sizes. | Export vector line weights as scalable vector graphics (PDF/SVG) with calibrated line thicknesses (0.05mm hairline to 0.50mm cut). |
| **19** | **The Metadata Copy-Paste Leak** | Copy-pasting project passport metadata across disparate projects (e.g., claiming a private villa has an 18,000 m² footprint). | Bind each project passport to its verified architectural program; cross-check GIA and typology before PDF compilation. |
| **20** | **The Default Consumer PDF Metadata Trap** | Leaving consumer tool stamps ("Canva", "iLovePDF", "Smallpdf") and default export titles ("MY TECH TOGETHER", "Presentation1") in document properties. | Sanitize PDF metadata with Ghostscript or InDesign preflight; inject professional metadata (`Title: First Last - Architectural Portfolio 2026`, `Author`, `Keywords`). |
| **21** | **The 3D Book Mockup Letterbox Trap** | Embedding spreads inside a photograph or 3D render of an open physical book wastes $\ge 35\%$ of screen real estate and forces double pagination. | Export true 1:1 vector spreads (A4 landscape or 16:9) with full bleed, maximizing display canvas and lineweight resolution. |
| **22** | **Cover-to-Spread Aspect Ratio Mismatch** | Exporting a vertical cover (0.91 or 1:1.41) alongside horizontal spreads (1.40 or 16:9) causes PDF viewers to jump and rescale erratically. | Unify the entire document on a consistent aspect ratio, designing front and back covers to match the exact geometry of individual spread leaves. |
| **23** | **The Font Ligature Unicode Corruption Trap** | Uncalibrated PDF virtual printers map OpenType ligatures (`fi`, `fl`, `ff`, `ffi`) to unmapped Cyrillic glyphs (`U+0400` `Ѐ`), producing corrupted text (`OЀce`, `eЀcient`) that fails ATS search. | Configure PDF export driver to embed font subsets with verified `/ToUnicode` CMaps; execute preflight regex audits for Cyrillic/private-use characters in Latin strings. |
| **24** | **The AI Portfolio Ghostwriter Clone Syndrome** | Identical generic LLM statements (*"Driven by the pursuit of discovery, this body of work is guided by its dialogue with landscape..."*) signal zero genuine design intent and intellectual laziness. | Replace with the Sara Bensalem 3-Line Bespoke Curatorial Thesis defining specific programmatic hypothesis, tectonic/material strategy, and empirical thermodynamic outcome. |
| **25** | **The Unedited BIM Titleblock & Course Path Leak** | Leaving Revit/CAD template defaults (`PROJECT NAME`, `CLIENT NAME`, `Author`, `Checker`, `Approver`, `XX-XXX`), third-party firm logos (`TRICOR DESIGN GROUP`) with contradictory locations (`Calgary` vs `DUBAI, UAE`), and local course paths (`D:\course\assma\Project 2.rvt`). | Populate all Revit `Project Information` parameters, replace third-party course titleblocks with a bespoke personal monograph titleblock, unify statutory code/location metadata, and disable local file path plot stamps. |
| **26** | **The Scraped Web Diagram & Imperial/Metric Schism** | Pasting low-resolution watermarked web infographics (*"How does permeable pavement work?"*) or North American imperial details (`1'-6"`, `6" Thick brick work`) onto a metric (`1:100`/`1:200`) project. | Draft bespoke `1:20` constructive wall and roof sections directly from the project's BIM/CAD geometry using consistent metric (`mm`) annotations and verified regional material assemblies. |
| **27** | **The 90° Sideways Working Plan & Unrounded Area Tag** | Placing vertical `1:100` floor plans rotated `90°` sideways inside `16:9` horizontal slides while headers remain horizontal (`0°`), paired with raw 4-decimal CAD floating-point area strings (`safi 274.8075m²`). | Rotate all orthographic plans so North/grid labels and room tags read horizontally (`0°`), and format area schedule fields to `0.1 m²` or nearest integer precision (`Net Area: 274.8 m²`). |
| **28** | **The Wrong-Climate Energy Simulation Preset** | Running Revit Insight / Tally / Ladybug energy & embodied carbon tables with default North American `R-13 wood frame wall` or `R-0 metal frame` presets on a reinforced concrete/masonry building in a hot-arid MENA climate. | Calibrate BIM energy model wall/roof constructions to authentic regional assemblies (e.g., `250mm insulated AAC/masonry cavity wall + 50mm XPS, U = 0.45 W/m²K`) before exporting EUI (`kWh/m²`) and Embodied Carbon (`kgCO2e`) schedules. |

---

## ⚡ Standalone CLI Reference

Every skill provides an interactive CLI with `--help` documentation and standardized exit codes (`0` = Success, `1` = Validation/Compliance Failure, `2` = Argument Syntax Error):

```bash
# 1. Compile Swiss Monograph Spread
python skills/portfolio-monograph/scripts/monograph_compiler.py \
  --title "Al-Qarawiyyin Archive" --location "Fes, Morocco" \
  --typology "Cultural Infrastructure" --look "swiss_editorial" \
  --aspect "16:9" --columns 12 --output spread.svg

# 2. Audit Portfolio Against 100-Point Rubric
python skills/portfolio-monograph/scripts/audit_portfolio.py \
  --pdf "path/to/portfolio.pdf" --output-json audit_result.json

# 3. Build 1:20 Constructive Wall Section with Glaser Analysis
python skills/constructive-detail/scripts/wall_section_builder.py \
  --assembly granite_hemp --name "Section A-A: Exterior Monocoque" \
  --output wall_section.svg --json

# 4. Audit 1:100 Plan for PMR / ADA Statutory Compliance
python skills/spatial-anatomy/scripts/plan_compliance_engine.py \
  --door 900 --vestibule 1500 --corridor 1400 --output plan_compliance.svg

# 5. Calculate Bioclimatic Flows & Shading Overhangs
python skills/bioclimatic-flows/scripts/bioclimatic_calculator.py \
  --zone hot_arid_aswan --lat 24.09 --output bioclimatic_analysis.svg

# 6. Detail 1:5 Custom Millwork with 3mm Shadow Reveals
python skills/interior-joinery/scripts/joinery_detailer.py \
  --detail cabinetry_reveal --gap 3.0 --carcase 19.0 --door 22.0 --output joinery.svg

# 7. Grill Submission with Socratic Design Review Tribunal
python skills/grill-my-design/engine/cli.py \
  --typology civic_cultural --persona technical_partner \
  --submission "Cantilevered glass library over river with zero interior columns" \
  --svg crit_sheet.svg

# 8. Model Spatial Trajectory & Courtyard Stereotomy
python skills/spatial-choreography/scripts/spatial_journey_matrix.py \
  --demo --output spatial_journey.svg --json

# 9. Generative Spread Layouts with Spatial Stitch
python skills/spatial-stitch/scripts/spatial_stitch.py generate \
  --prompt "Regional Museum of Archaeology" --archetype technical_office \
  --output spread_output.svg

# 10. Extract DESIGN.md Tokens from PDF Monograph
python skills/design-md-extractor/scripts/extract_from_pdf.py \
  --pdf "monograph.pdf" --output-dir "extracted_tokens/"

# 11. Compile Monograph & Execute Preflight Prepress Audit
python skills/editorial-studio/engine/compile.py \
  --input "book.typ" --engine typst --output "monograph_press.pdf"
python skills/editorial-studio/preflight/audit_publication.py \
  --pdf "monograph_press.pdf" --icc FOGRA51 --json
```

---

## 🔌 Model Context Protocol (MCP) Server Integration

The studio includes a high-performance Model Context Protocol (MCP) server providing strongly typed tool endpoints over standard stdio JSON-RPC for LLM agents (Claude Desktop, Cursor, Antigravity, Gemini).

### Core MCP Tools Catalog

| Tool Name | Originating Skill | Primary Function |
|:---|:---|:---|
| `list_sara_skills` | Studio Registry | Returns catalog metadata, versions, and capabilities for all 10 architectural skills. |
| `audit_portfolio` | `portfolio-monograph` | Quantitative 100-point structural evaluation against the Sara Bensalem Rubric. |
| `compile_monograph_spread` | `portfolio-monograph` | Compiles Swiss vector spreads across 20 looks and custom column grids. |
| `list_portfolio_looks` | `portfolio-monograph` | Returns the 20 empirical typography/palette look configurations. |
| `get_architectural_movement` | `portfolio-monograph` | Retrieves deep research taxonomy for movements, tectonics, and philosophy. |
| `build_1_20_wall_section` | `constructive-detail` | Generates 1:20 constructive sections with Glaser DIN 4108-3 U-value profiles. |
| `validate_pmr_and_egress` | `spatial-anatomy` | Evaluates 1500mm PMR wheelchair turning envelopes and emergency egress. |
| `calculate_bioclimatic_flows` | `bioclimatic-flows` | Computes solar altitude, shading overhangs, and stack buoyancy loops. |
| `generate_1_5_joinery` | `interior-joinery` | Draws 1:5 millwork reveals, 3mm shadow reveals, and Blum/Hettich clearances. |
| `grill_my_design` | `grill-my-design` | Cross-examines design statements against 22 render traps and 7 typologies. |
| `model_spatial_journey` | `spatial-choreography` | Evaluates phenomenological trajectories across lux, dBA, and volume. |
| `audit_courtyard_shading` | `spatial-choreography` | Audits subtractive courtyard aspect ratios ($H/W$) for self-shading microclimates. |
| `generate_spread_from_text` | `spatial-stitch` | Generates Swiss layout spreads from structured text prompts. |
| `extract_design_pdf` | `design-md-extractor` | Reverse-engineers `DESIGN.md` tokens from PDF monographs. |
| `compile_publication` | `editorial-studio` | Compiles press-ready publications via Typst or Paged.js. |
| `preflight_audit` | `editorial-studio` | Preflight print compliance checking PDF/X-4, FOGRA51 CMYK, and TAC $\le 320\%$. |

### LLM Agent Configuration

Get the code:
```bash
git clone https://github.com/sounny/sara-bensalem-skills.git
```

#### Claude Desktop (`claude_desktop_config.json`)
Replace the example path with the folder where you cloned the repo; the server file is `mcp-server/server.py`.
```json
{
  "mcpServers": {
    "sara-bensalem-design-skills": {
      "command": "python",
      "args": [
        "G:\\My Drive\\Projects\\sara-bensalem-skills\\mcp-server\\server.py"
      ]
    }
  }
}
```

#### Antigravity / Cursor (`.antigravity/mcp.json` or `.cursor/mcp.json`)
```json
{
  "mcpServers": {
    "sara-bensalem-skills": {
      "command": "python",
      "args": [
        "${workspaceFolder}/mcp-server/server.py"
      ]
    }
  }
}
```

---

## 🧪 Automated Testing & Verification Harness

The codebase includes an extensive programmatic test suite mathematically verifying physical formulas, statutory standards, vector SVG stroke hierarchies, and tool endpoints:

```bash
# Run the complete architectural and MCP test suite
python -m unittest tests/test_skills_and_mcp.py
```

- **49/49 Passing Tests** verifying:
  - Glaser hygrothermal saturation vapor pressures (DIN 4108-3 / EN ISO 13788 Magnus-Tetens formula).
  - Astronomical solar altitude trigonometry within $0.1^\circ$ across both hemispheres.
  - PMR 1500mm turning circle envelope detection and non-compliant clearance violations.
  - 3mm shadow reveals and hardware routing depths.
  - Socratic critique scoring across all 5 jury personas.
  - Monograph spread compilation across 20 empirical looks and 4 aspect ratios.
  - MCP server stdio protocol, tool registration, and error handling.

---

## 👤 Author & Provenance

- **Principal Architect & Author**: **Sara Bensalem** ([sara@sarabensalem.com](mailto:sara@sarabensalem.com))
- **Research Hub**: Sounny Startup Studio / Empirical Portfolios Archive (`G:\My Drive\Portfolios`)
- **Live Studio Application**: [https://sarabensalem-skills.web.app](https://sarabensalem-skills.web.app)
- **License**: MIT License

---

## Checked command log

The CLI blocks and MCP catalog above stay as written. Commands that were executed against this tree on 2026-12-15, and the output they printed, are recorded in [docs/verified-commands.md](docs/verified-commands.md). Where a live run could not be produced, that log says **NOT AVAILABLE**.
