---
name: interior-joinery
description: >-
  Generates 1:5 custom millwork, bespoke cabinetry reveals, and hardware integration drawings
  (Blum/Hettich clearances, 3mm shadow reveals, tactile material triptychs) proving fabrication competence.
author: Sara Bensalem <sara@sarabensalem.com>
website: https://skills.sarabensalem.com
github: https://github.com/sounny/sara-bensalem-skills
---

# Interior Joinery (`/interior-joinery`)
### *1:5 Tectonic Millwork, Shadow Reveals & Hardware Integration Engine*
**Sara Bensalem Studio • Strasbourg Atelier [48°35'05"N 07°45'02"E]**

> *"Luxury interior architecture is defined by what you do not see: the 3mm shadow reveal between stone and veneer, the precision routing of concealed hinge pockets, and the tactile transition between cool limestone and brushed French oak."*

`interior-joinery` equips coding agents with fabrication-level millwork detailing:
- **Shadow Reveals (*Joint Creux*)**: Calibrated 3mm to 10mm negative reveals eliminating sloppy silicone caulk lines at floor baseboards, ceilings, and casework.
- **Concealed Hardware Tolerances**: Blum Clip Top Blumotion / Hettich Sensys cup hinge depth ($12.8\text{ mm}$ routing, $2\text{ mm}$ door reveal gaps).
- **Substrate & Cladding Detailing**: 19mm moisture-resistant MDF core veneered with 0.8mm quartersawn French oak, anchored to concealed aluminum cleat subframing.
- **Tactile Material Triptychs**: Architectural material schedules pairing primary stone, primary timber, and patinated bronze hardware.

---

## 💬 How to Use in Antigravity, Claude & Cursor

```bash
# Generate 1:5 Cabinetry & Shadow Reveal Drawing:
/interior-joinery generate --scale 1:5 --joint shadow-reveal --output joinery_1_5.svg
```

---

## Verified local command

Run from the repository root. Checked 2026-12-15 with `python3` (Python 3.12.3).

```bash
python3 skills/interior-joinery/scripts/joinery_detailer.py \
  --detail cabinetry_reveal --gap 3.0 --carcase 19.0 --door 22.0 \
  --output /tmp/sara-verify/joinery.svg --json
```

Exit code 0. The JSON includes `"shadow_reveal_mm": 3.0`, `"status": "COMPLIANT"`, and `"title": "Bespoke Millwork & 5mm Shadow Reveal (Joint Creux)"`. The SVG is 8420 bytes. Full excerpt: [docs/verified-commands.md](../../docs/verified-commands.md).
