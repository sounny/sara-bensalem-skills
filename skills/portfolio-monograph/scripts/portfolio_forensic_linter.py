#!/usr/bin/env python3
r"""
portfolio_forensic_linter.py
----------------------------
Automated Forensic Portfolio Audit & Tectonic Linter for Architecture & Design Portfolios.
Empirical Engine v2.8 — Calibrated on 58+ International Architectural & Design Portfolios.

Audits:
1. Antipattern #18: The Flattened Raster Print Trap (detects >=80% flattened Photoshop/Canva/BIM rasters).
2. Antipattern #19: The Metadata Copy-Paste & Geographic Schism Leak (e.g., Villa = 18,000 m², or Calgary Code + Dubai Location).
3. Antipattern #20: Default Consumer PDF Metadata Trap (Canva, iLovePDF, Smallpdf, Pdftools SDK).
4. Antipattern #21: The 3D Book Mockup Letterbox Trap.
5. Antipattern #22: Cover-to-Spread Aspect Ratio Mismatch.
6. Antipattern #23: Font Ligature Unicode Corruption (Cyrillic/unmapped glyphs in Latin words).
7. Antipattern #24: The AI Portfolio Ghostwriter Clone Syndrome.
8. Antipattern #25: Unedited BIM Titleblock Placeholders & Local Course File Path Leaks (PROJECT NAME, Author, D:\course\...\.rvt).
9. Antipattern #26 & #27: Imperial/Metric Unit Schism & Unrounded Floating-Point Area Strings (e.g., 274.8075m²).
10. Antipattern #28: Wrong-Climate Energy Simulation Presets (e.g., R-13 wood frame wall in MENA concrete buildings).
11. Display Header Orthographic Typos & Orientation/Rotation Anomalies.

Usage:
  python portfolio_forensic_linter.py <path_to_portfolio.pdf> [--json]
"""

import sys
import os
import re
import json
import argparse
from typing import Dict, Any, List

# Ensure UTF-8 output on Windows consoles
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

try:
    import fitz  # PyMuPDF
except ImportError:
    sys.exit("Error: PyMuPDF (fitz) is required. Install via 'pip install pymupdf'.")

# Common red-flag placeholders and orthographic typos observed across 58+ portfolios
KNOWN_TYPOS = [
    "lorem ipsum",
    "dolor sit amet",
    "insert text here",
    "adminstrative",
    "visulaization",
    "prespective",
    "detailes",
    "resraurant",
    "weigh of decision",
    "outdoor funiture",
    "matrials",
    "uniral",
    "interior faced",
    "languagues",
    "gradution",
    "proposal 01mood",
    "cultural exchnage",
    "enterance",
    "1frist floor",
    "frist floor",
    "3third floor",
    "bessment floor",
    "nourth elevation",
    "childern library",
    "thearte",
    "inte-rior",
    "[project name]",
    "[client]"
]

# Antipattern #24: The AI Portfolio Ghostwriter Clone Syndrome
AI_GHOSTWRITER_PATTERNS = [
    "driven by the pursuit of discovery",
    "guided by its dialogue with landscape",
    "conversation between structure and environment",
    "intersection of architecture, nature, and humanity",
    "passionate about designing sustainable and contextually responsive",
    "seamlessly blending aesthetics and functionality",
    "reimagining the built environment through a lens of",
    "a testament to the symbiotic relationship between"
]

# Antipattern #25: Unedited BIM Titleblock Placeholders & Local Course File Path Leaks
BIM_TITLEBLOCK_PATTERNS = [
    r"project\s*:\s*project\s+name",
    r"client\s*:\s*client\s+name",
    r"drawn\s+by\s*:\s*author\b",
    r"checked\s+by\s*:\s*checker\b",
    r"approved\s+by\s*:\s*approver\b",
    r"job\s+no\.?\s*:\s*xx-xxx",
    r"[a-z]:\\(?:course|users|desktop|downloads)\\[^\n\r]+?\.(?:rvt|dwg|pln)"
]

# Antipattern #28: Wrong-Climate Energy Simulation Presets
WRONG_CLIMATE_PRESET_PATTERNS = [
    r"r-13\s+wood\s+frame\s+wall",
    r"r-0\s+metal\s+frame\s+wall"
]


def audit_portfolio_pdf(pdf_path: str) -> Dict[str, Any]:
    if not os.path.exists(pdf_path):
        return {"error": f"File not found: {pdf_path}"}

    with open(pdf_path, "rb") as f:
        pdf_bytes = f.read()
    doc = fitz.open(stream=pdf_bytes, filetype="pdf")
    file_size_mb = len(pdf_bytes) / (1024 * 1024)
    page_count = len(doc)
    metadata = doc.metadata or {}

    total_characters = 0
    pages_with_zero_text = 0
    total_images = 0
    page_aspect_ratios = []
    typos_found = []
    rotation_anomalies = []
    ligature_corruptions = []
    ai_ghostwriter_found = []
    bim_titleblock_leaks = []
    unrounded_areas_found = []
    unit_schisms_found = []
    wrong_climate_presets = []

    for page_idx in range(page_count):
        page = doc[page_idx]
        p_num = page_idx + 1
        rect = page.rect
        w, h = rect.width, rect.height
        aspect = w / max(1.0, h)
        page_aspect_ratios.append(aspect)

        # Check page rotation metadata
        if page.rotation != 0:
            rotation_anomalies.append({
                "page": p_num,
                "rotation_deg": page.rotation,
                "note": f"Page {p_num} has non-zero rotation metadata ({page.rotation}°)"
            })

        # Text extraction
        text = page.get_text("text") or ""
        char_count = len(text.strip())
        total_characters += char_count

        if char_count == 0:
            pages_with_zero_text += 1

        text_lower = text.lower()

        # Check for known typos in extracted text
        for typo in KNOWN_TYPOS:
            if typo in text_lower:
                typos_found.append({
                    "page": p_num,
                    "matched_pattern": typo,
                    "context": text_lower[max(0, text_lower.find(typo)-30):min(len(text_lower), text_lower.find(typo)+40)].strip()
                })

        # Check for Antipattern #23: Font Ligature Unicode Corruption
        corrupted = re.findall(r'[A-Za-z0-9]*[\u0400-\u04FF][A-Za-z0-9]*', text)
        if corrupted:
            unique_tokens = sorted(list(set(c for c in corrupted if len(c.strip()) > 1)))
            if unique_tokens:
                ligature_corruptions.append({
                    "page": p_num,
                    "corrupted_tokens": unique_tokens[:5]
                })

        # Check for Antipattern #24: AI Ghostwriter Boilerplate
        for pattern in AI_GHOSTWRITER_PATTERNS:
            if pattern in text_lower:
                ai_ghostwriter_found.append({
                    "page": p_num,
                    "matched_pattern": pattern,
                    "snippet": text_lower[max(0, text_lower.find(pattern)-20):min(len(text_lower), text_lower.find(pattern)+60)].strip()
                })

        # Check for Antipattern #25: BIM Titleblock Placeholders & Local Path Leaks
        for pat in BIM_TITLEBLOCK_PATTERNS:
            m = re.search(pat, text_lower)
            if m:
                bim_titleblock_leaks.append({
                    "page": p_num,
                    "matched_leak": m.group(0)
                })

        # Check for Antipattern #27: Unrounded Floating-Point Area Tags (e.g. safi 274.8075m²)
        unrounded = re.findall(r'\b\d+\.\d{3,}\s*m(?:²|2)\b', text_lower)
        if unrounded:
            unrounded_areas_found.append({
                "page": p_num,
                "tokens": unrounded[:5]
            })

        # Check for Antipattern #26: Imperial/Metric Unit Schism on same page
        has_metric_scale = bool(re.search(r'\b1\s*[:\-]\s*(?:50|100|200|500)\b', text_lower))
        has_imperial_dim = bool(re.search(r"\b\d+'\s*-\s*\d+\"", text_lower))
        if has_metric_scale and has_imperial_dim:
            unit_schisms_found.append({
                "page": p_num,
                "issue": "Mixes metric drawing scale (1:50–1:500) with imperial foot-inch callouts on the same sheet."
            })

        # Check for Antipattern #28: Wrong-Climate Energy Simulation Presets
        for pat in WRONG_CLIMATE_PRESET_PATTERNS:
            m = re.search(pat, text_lower)
            if m:
                wrong_climate_presets.append({
                    "page": p_num,
                    "preset": m.group(0)
                })

        # Count images
        img_list = page.get_images(full=True)
        total_images += len(img_list)

    # Forensic Diagnosis: Antipattern #18 (The Flattened Raster Print Trap)
    # Threshold calibrated at >= 0.80 zero-text pages so portfolios where only 4-5 section divider
    # slides have text (while all 25+ CV and CAD/BIM sheets are flattened JPEGs, e.g. Omnia Soliman 26/31 = 83.9%) are caught.
    is_flattened_raster = False
    flattened_reason = ""
    creator = metadata.get("creator", "").strip()
    producer = metadata.get("producer", "").strip()
    title = metadata.get("title", "").strip()
    creator_lower = creator.lower()
    producer_lower = producer.lower()
    title_lower = title.lower()

    zero_text_ratio = pages_with_zero_text / max(1, page_count)
    if "photoshop" in creator_lower or "photoshop" in producer_lower or "image conversion" in producer_lower:
        if zero_text_ratio >= 0.75:
            is_flattened_raster = True
            flattened_reason = f"Flattened via Adobe Photoshop image conversion plug-in ({pages_with_zero_text}/{page_count} pages contain 0 selectable text)."
    elif zero_text_ratio >= 0.80 and total_images >= int(page_count * 0.8):
        is_flattened_raster = True
        flattened_reason = f"{pages_with_zero_text}/{page_count} pages ({zero_text_ratio*100:.1f}%) have 0 selectable vector text; CV and CAD/BIM drawings are rasterized."

    # Forensic Diagnosis: Antipattern #20 (Default Consumer PDF Metadata Trap)
    consumer_tools = ["canva", "ilovepdf", "smallpdf", "pdf2go", "sejda", "camscanner", "wps office", "pdftools", "pdf24", "pdf converter"]
    detected_consumer_tools = [tool for tool in consumer_tools if tool in creator_lower or tool in producer_lower]
    suspicious_titles = ["my tech", "presentation", "untitled", "document", "slides", "export", "final_v", "powerpoint", "your paragraph text"]
    detected_bad_title = any(bad in title_lower for bad in suspicious_titles)

    consumer_metadata_flag = False
    consumer_metadata_reasons = []
    if detected_consumer_tools:
        consumer_metadata_flag = True
        consumer_metadata_reasons.append(f"Consumer PDF utility detected in metadata ({', '.join(detected_consumer_tools)})")
    if detected_bad_title:
        consumer_metadata_flag = True
        consumer_metadata_reasons.append(f"Non-professional / default PDF title detected: '{title}'")

    # Forensic Diagnosis: Antipattern #19 (Metadata Copy-Paste & Geographic Schism Leak)
    metadata_leaks = []
    for page_idx in range(page_count):
        text = (doc[page_idx].get_text("text") or "").lower()
        if any(w in text for w in ["villa", "residence", "private house", "duplex"]):
            if "18,000" in text or "18000" in text or "tourism" in text or "resort" in text:
                metadata_leaks.append({
                    "page": page_idx + 1,
                    "issue": "Mismatched scale/typology in passport: Villa/Residence paired with '18,000 m²' or 'Tourism' from previous project"
                })
        if ("alberta" in text or "calgary" in text) and ("dubai" in text or "uae" in text):
            metadata_leaks.append({
                "page": page_idx + 1,
                "issue": "Geographic/Statutory Titleblock Schism: Canadian (Alberta/Calgary) building code/firm paired with 'DUBAI, UAE' project location"
            })

    doc.close()

    # Estimate score deductions
    deductions = []
    initial_score = 90.0

    if is_flattened_raster:
        deductions.append((-10.0, "Antipattern #18: The Flattened Raster Print Trap (unselectable text, blurred CAD lines)"))
        initial_score -= 10.0

    if consumer_metadata_flag:
        reason_str = "; ".join(consumer_metadata_reasons)
        deductions.append((-5.0, f"Antipattern #20: Default Consumer PDF Metadata Trap ({reason_str})"))
        initial_score -= 5.0

    if metadata_leaks:
        deductions.append((-5.0, f"Antipattern #19: Metadata Copy-Paste / Geographic Schism Leak ({len(metadata_leaks)} occurrences)"))
        initial_score -= 5.0

    if ligature_corruptions:
        sample_tokens = ", ".join(ligature_corruptions[0]["corrupted_tokens"][:3])
        deductions.append((-5.0, f"Antipattern #23: Font Ligature Unicode Corruption ({len(ligature_corruptions)} pages affected, e.g. '{sample_tokens}')"))
        initial_score -= 5.0

    if ai_ghostwriter_found:
        unique_patterns = list(set(g["matched_pattern"] for g in ai_ghostwriter_found))
        deductions.append((-5.0, f"Antipattern #24: The AI Portfolio Ghostwriter Clone Syndrome ({len(ai_ghostwriter_found)} generic boilerplate phrases detected, e.g. '{unique_patterns[0]}')"))
        initial_score -= 5.0

    if bim_titleblock_leaks:
        deductions.append((-10.0, f"Antipattern #25: Unedited BIM Titleblock Placeholders & Course File Leaks ({len(bim_titleblock_leaks)} occurrences)"))
        initial_score = min(65.0, initial_score - 10.0)

    if unit_schisms_found or unrounded_areas_found:
        deductions.append((-5.0, f"Antipattern #26/#27: Imperial-Metric Unit Schism ({len(unit_schisms_found)}) or Unrounded 4-Decimal Area Tags ({len(unrounded_areas_found)})"))
        initial_score -= 5.0

    if wrong_climate_presets:
        deductions.append((-3.5, f"Antipattern #28: Wrong-Climate Energy Simulation Presets ({len(wrong_climate_presets)} occurrences)"))
        initial_score -= 3.5

    if typos_found:
        pen = min(15.0, len(typos_found) * 5.0)
        deductions.append((-pen, f"Placeholders / Display Typos found ({len(typos_found)} occurrences)"))
        initial_score -= pen

    if file_size_mb > 50.0:
        deductions.append((-5.0, f"Excessive file weight ({file_size_mb:.1f} MB > 50 MB threshold)"))
        initial_score -= 5.0

    if page_count > 60:
        deductions.append((-5.0, f"Uncurated portfolio length ({page_count} pages > 60 pages)"))
        initial_score -= 5.0
    elif page_count < 10:
        deductions.append((-10.0, f"Insufficient depth ({page_count} pages < 10 pages)"))
        initial_score -= 10.0

    avg_aspect = sum(page_aspect_ratios) / max(1, len(page_aspect_ratios))
    aspect_inconsistencies = [
        f"Page {i+1} aspect {ar:.2f} differs from avg {avg_aspect:.2f}"
        for i, ar in enumerate(page_aspect_ratios)
        if abs(ar - avg_aspect) > 0.25
    ]

    # Forensic Diagnosis: Antipattern #22 (Cover-to-Spread Aspect Ratio Mismatch)
    cover_spread_mismatch = False
    if page_count >= 3:
        cover_ar = page_aspect_ratios[0]
        body_ars = page_aspect_ratios[1:-1]
        avg_body_ar = sum(body_ars) / max(1, len(body_ars))
        if abs(cover_ar - avg_body_ar) > 0.35:
            cover_spread_mismatch = True
            mismatch_reason = f"Cover aspect ratio ({cover_ar:.2f}) diverges from body spreads ({avg_body_ar:.2f}), causing erratic PDF reader viewport jumps."
            deductions.append((-3.0, f"Antipattern #22: Cover-to-Spread Aspect Ratio Mismatch ({mismatch_reason})"))
            initial_score -= 3.0

    # Forensic Diagnosis: Antipattern #21 (The 3D Book Mockup Letterbox Trap)
    is_mockup_trap = False
    mockup_trap_reason = ""
    if is_flattened_raster and len(aspect_inconsistencies) >= 2:
        if page_count >= 4 and page_aspect_ratios[0] < 1.05 and page_aspect_ratios[1] > 1.25:
            is_mockup_trap = True
            mockup_trap_reason = f"Document embeds 3D book mockup photos: Cover is vertical ({page_aspect_ratios[0]:.2f}) while body pages are double-page spreads ({page_aspect_ratios[1]:.2f}) with artificial margins."
            deductions.append((-3.0, f"Antipattern #21: The 3D Book Mockup Letterbox Trap ({mockup_trap_reason})"))
            initial_score -= 3.0

    has_any_flag = (
        is_flattened_raster or bool(typos_found) or consumer_metadata_flag or
        bool(metadata_leaks) or bool(ligature_corruptions) or bool(bim_titleblock_leaks) or
        bool(unit_schisms_found) or bool(unrounded_areas_found) or bool(wrong_climate_presets) or
        initial_score < 75
    )

    return {
        "pdf_path": pdf_path,
        "page_count": page_count,
        "file_size_mb": round(file_size_mb, 2),
        "title": title or "None",
        "creator": creator or "Unknown",
        "producer": producer or "Unknown",
        "total_extracted_characters": total_characters,
        "pages_with_zero_text": pages_with_zero_text,
        "zero_text_page_ratio": round(zero_text_ratio, 3),
        "total_raster_images": total_images,
        "is_flattened_raster_trap": is_flattened_raster,
        "flattened_reason": flattened_reason,
        "consumer_metadata_flag": consumer_metadata_flag,
        "consumer_metadata_reasons": consumer_metadata_reasons,
        "metadata_leaks": metadata_leaks,
        "ligature_corruptions": ligature_corruptions,
        "ai_ghostwriter_clones": ai_ghostwriter_found,
        "bim_titleblock_leaks": bim_titleblock_leaks,
        "unit_schisms": unit_schisms_found,
        "unrounded_areas": unrounded_areas_found,
        "wrong_climate_presets": wrong_climate_presets,
        "typos_detected": typos_found,
        "rotation_anomalies": rotation_anomalies,
        "aspect_ratio_inconsistencies": aspect_inconsistencies[:5],
        "estimated_base_score": max(30.0, round(initial_score, 1)),
        "deductions": deductions,
        "verdict": "FLAGGED_FOR_RESCUE" if has_any_flag else "CLEAN"
    }


def print_audit_report(result: Dict[str, Any]):
    print("=" * 76)
    print("ANTIGRAVITY AUTONOMOUS PORTFOLIO FORENSIC LINTER REPORT (v2.8)")
    print("=" * 76)
    print(f"File: {os.path.basename(result.get('pdf_path', ''))}")
    print(f"Pages: {result.get('page_count')} | Size: {result.get('file_size_mb')} MB")
    print(f"Title: {result.get('title')}")
    print(f"Creator: {result.get('creator')} | Producer: {result.get('producer')}")
    print("-" * 76)

    if result.get("is_flattened_raster_trap"):
        print("[CRITICAL RED FLAG] ANTIPATTERN #18 DETECTED: The Flattened Raster Print Trap")
        print(f"  -> {result.get('flattened_reason')}")
        print("  -> Impact: Zero selectable vector text, CAD lines pixelated, fails automated ATS.")
    else:
        print("[OK] Vector text layer detected.")

    if result.get("consumer_metadata_flag"):
        print("\n[RED FLAG] ANTIPATTERN #20 DETECTED: Default Consumer PDF Metadata Trap")
        for reason in result.get("consumer_metadata_reasons", []):
            print(f"  -> {reason}")
        print("  -> Impact: Signals amateur assembly to recruiters; fails corporate ATS sanitization.")

    if result.get("metadata_leaks"):
        print(f"\n[RED FLAG] ANTIPATTERN #19 DETECTED: Metadata / Geographic Schism Leak ({len(result.get('metadata_leaks'))} occurrences)")
        for leak in result.get("metadata_leaks"):
            print(f"  * Page {leak['page']}: {leak['issue']}")

    if result.get("bim_titleblock_leaks"):
        print(f"\n[CRITICAL RED FLAG] ANTIPATTERN #25 DETECTED: BIM Titleblock & Course Path Leak ({len(result.get('bim_titleblock_leaks'))} occurrences)")
        for item in result.get("bim_titleblock_leaks")[:5]:
            print(f"  * Page {item['page']}: '{item['matched_leak']}'")

    if result.get("unit_schisms") or result.get("unrounded_areas"):
        print("\n[RED FLAG] ANTIPATTERN #26/#27 DETECTED: Unit Schism or Unrounded Area Tags")
        for u in result.get("unit_schisms", []):
            print(f"  * Page {u['page']}: {u['issue']}")
        for a in result.get("unrounded_areas", []):
            print(f"  * Page {a['page']}: Unrounded CAD floating-point area tags: {a['tokens']}")

    if result.get("wrong_climate_presets"):
        print("\n[RED FLAG] ANTIPATTERN #28 DETECTED: Wrong-Climate Energy Simulation Presets")
        for w in result.get("wrong_climate_presets", []):
            print(f"  * Page {w['page']}: Preset '{w['preset']}'")

    if result.get("ligature_corruptions"):
        print(f"\n[RED FLAG] ANTIPATTERN #23 DETECTED: Font Ligature Unicode Corruption ({len(result.get('ligature_corruptions'))} pages)")
        for item in result["ligature_corruptions"][:5]:
            print(f"  * Page {item['page']}: Corrupted tokens: {item['corrupted_tokens']}")

    if result.get("typos_detected"):
        print(f"\n[TYPOS & PLACEHOLDERS] {len(result.get('typos_detected'))} Found:")
        for t in result["typos_detected"]:
            print(f"  * Page {t['page']}: '{t['matched_pattern']}' (Context: ...{t['context']}...)")

    if result.get("rotation_anomalies"):
        print(f"\n[ROTATION ANOMALIES]:")
        for r in result["rotation_anomalies"]:
            print(f"  * Page {r['page']}: {r['note']}")

    if result.get("aspect_ratio_inconsistencies"):
        print(f"\n[ASPECT RATIO INCONSISTENCIES]:")
        for a in result["aspect_ratio_inconsistencies"]:
            print(f"  * {a}")

    print("-" * 76)
    print(f"Estimated Base Score: {result.get('estimated_base_score')} / 100")
    print(f"Deductions:")
    for pts, reason in result.get("deductions", []):
        print(f"  {pts:+4.1f} pts : {reason}")
    print(f"Final Forensic Verdict: {result.get('verdict')}")
    print("=" * 76)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Portfolio Forensic Linter (v2.8)")
    parser.add_argument("pdf", help="Path to portfolio PDF")
    parser.add_argument("--json", action="store_true", help="Output raw JSON audit report")
    args = parser.parse_args()

    res = audit_portfolio_pdf(args.pdf)
    if args.json:
        print(json.dumps(res, indent=2))
    else:
        print_audit_report(res)
