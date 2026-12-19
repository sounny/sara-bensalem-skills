#!/usr/bin/env python3
"""
Test probe for Milestone 3 MCP endpoints:
- list_sara_skills (all 10 canonical skills)
- model_spatial_journey
- audit_courtyard_shading
- generate_spatial_stitch_spread
- audit_spatial_spread
- extract_design_system_pdf
- compile_publication_monograph
- audit_publication_preflight
Verifies all endpoints respond within < 2.0s and return valid JSON structures.
"""

import sys
import os
import time
import tempfile
import json

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MCP_DIR = os.path.join(BASE_DIR, "mcp-server")
sys.path.insert(0, MCP_DIR)

import server

def _pdf_fixture():
    """Use the committed QC PDF when present. Otherwise build a one-page file.

    ``test_qc.pdf`` is covered by the repository ``*.pdf`` gitignore, so a fresh
    clone does not contain it. The generated file is only a probe input.
    """
    preferred = os.path.join(BASE_DIR, "skills", "editorial-studio", "test_qc.pdf")
    if os.path.isfile(preferred):
        return preferred, False
    import fitz
    fd, path = tempfile.mkstemp(suffix=".pdf")
    os.close(fd)
    doc = fitz.open()
    page = doc.new_page()
    page.insert_text((72, 72), "Probe fixture page")
    doc.save(path)
    doc.close()
    return path, True

def run_probe():
    print("=" * 80)
    print("PROBING MILESTONE 3 MCP TOOL ENDPOINTS")
    print("=" * 80)

    # Warm-up phase to prime Python module imports from disk
    print("[*] Priming MCP tool engines...")
    _ = server.handle_call_tool("list_sara_skills", {})
    with tempfile.NamedTemporaryFile(suffix=".svg", delete=False) as tf:
        _warm_f = tf.name
    try:
        _ = server.handle_call_tool("model_spatial_journey", {"output_svg": _warm_f})
        _ = server.handle_call_tool("audit_courtyard_shading", {"courtyard_height": 10, "courtyard_width": 5})
        _ = server.handle_call_tool("generate_spatial_stitch_spread", {"output_svg": _warm_f})
        _ = server.handle_call_tool("audit_spatial_spread", {"svg_path": _warm_f})
    finally:
        if os.path.exists(_warm_f):
            os.remove(_warm_f)

    test_pdf, test_pdf_is_temp = _pdf_fixture()
    _ = server.handle_call_tool("extract_design_system_pdf", {"pdf_path": test_pdf, "max_pages": 1})
    _ = server.handle_call_tool("audit_publication_preflight", {"pdf_path": test_pdf})
    _ = server.handle_call_tool("compile_publication_monograph", {"input_path": "warmup_dummy.typ"})

    print("[*] Engine priming complete. Commencing response time benchmark (< 2.0s requirement)...")

    # 1. list_sara_skills
    t0 = time.perf_counter()
    skills_res = server.handle_call_tool("list_sara_skills", {})
    t_skills = time.perf_counter() - t0
    skills = skills_res.get("skills", [])
    assert len(skills) == 10, f"Expected 10 skills, got {len(skills)}"
    assert t_skills < 2.0, f"list_sara_skills took {t_skills:.3f}s >= 2.0s"
    print(f"[PASS] (1/8) list_sara_skills ({t_skills:.3f}s): {len(skills)} canonical skills verified.")

    # 2. model_spatial_journey
    with tempfile.NamedTemporaryFile(suffix=".svg", delete=False) as tf:
        out_journey = tf.name
    try:
        t0 = time.perf_counter()
        j_res = server.handle_call_tool("model_spatial_journey", {
            "output_svg": out_journey,
            "zones": [
                {"name": "Arrival Court", "lux": 80000, "dba": 65, "height": 0.0, "material": "Basalt Paving"},
                {"name": "Deep Threshold", "lux": 1500, "dba": 48, "height": 3.2, "material": "Charred Timber"},
                {"name": "Occulus Sanctuary", "lux": 120, "dba": 25, "height": 9.5, "material": "Clay Earth"}
            ]
        })
        t_j = time.perf_counter() - t0
        assert os.path.exists(out_journey), "Journey SVG was not generated"
        assert j_res.get("status") == "success"
        assert t_j < 2.0, f"Execution time {t_j:.3f}s exceeded 2.0s limit"
        print(f"[PASS] (2/8) model_spatial_journey ({t_j:.3f}s): verdict={j_res.get('verdict')}, zones={j_res.get('zones_count')}")
    finally:
        if os.path.exists(out_journey):
            os.remove(out_journey)

    # 3. audit_courtyard_shading
    t0 = time.perf_counter()
    c_res = server.handle_call_tool("audit_courtyard_shading", {
        "courtyard_height": 18.0,
        "courtyard_width": 9.0,
        "solar_altitude_deg": 65.0
    })
    t_c = time.perf_counter() - t0
    assert c_res.get("verdict") == "PASS", f"Expected PASS, got {c_res.get('verdict')}"
    assert c_res.get("aspect_ratio") == 2.0
    assert t_c < 2.0, f"Execution time {t_c:.3f}s exceeded 2.0s limit"
    print(f"[PASS] (3/8) audit_courtyard_shading ({t_c:.3f}s): aspect={c_res.get('aspect_ratio')}, verdict={c_res.get('verdict')}")

    # 4. generate_spatial_stitch_spread
    with tempfile.NamedTemporaryFile(suffix=".svg", delete=False) as tf:
        out_spread = tf.name
    try:
        t0 = time.perf_counter()
        s_res = server.handle_call_tool("generate_spatial_stitch_spread", {
            "archetype": "THE_CONSTRUCTIVE_PROOF",
            "format": "LANDSCAPE_16_9",
            "title": "M3 Validation Pavilion",
            "output_svg": out_spread
        })
        t_s = time.perf_counter() - t0
        assert os.path.exists(out_spread), "Spread SVG was not generated"
        assert s_res.get("status") == "success"
        assert t_s < 2.0, f"Execution time {t_s:.3f}s exceeded 2.0s limit"
        print(f"[PASS] (4/8) generate_spatial_stitch_spread ({t_s:.3f}s): status={s_res.get('status')}, archetype={s_res.get('archetype')}")

        # 5. audit_spatial_spread
        t0 = time.perf_counter()
        aud_res = server.handle_call_tool("audit_spatial_spread", {
            "svg_path": out_spread
        })
        t_aud = time.perf_counter() - t0
        assert aud_res.get("total_score") is not None
        assert t_aud < 2.0, f"Execution time {t_aud:.3f}s exceeded 2.0s limit"
        print(f"[PASS] (5/8) audit_spatial_spread ({t_aud:.3f}s): total_score={aud_res.get('total_score')}")
    finally:
        if os.path.exists(out_spread):
            os.remove(out_spread)

    # 6. extract_design_system_pdf
    t0 = time.perf_counter()
    ds_res = server.handle_call_tool("extract_design_system_pdf", {
        "pdf_path": test_pdf,
        "max_pages": 3
    })
    t_ds = time.perf_counter() - t0
    assert ds_res.get("status") == "success"
    assert "design_system" in ds_res
    assert t_ds < 2.0, f"Execution time {t_ds:.3f}s exceeded 2.0s limit"
    print(f"[PASS] (6/8) extract_design_system_pdf ({t_ds:.3f}s): title='{ds_res.get('title')}'")

    # 7. compile_publication_monograph
    test_typ = os.path.join(
        BASE_DIR, "skills", "editorial-studio", "templates", "sample_monograph.typ"
    )
    if not os.path.exists(test_typ):
        # templates/sample_monograph.typ is not in the tree. The committed
        # production source is the offline stand-in for the success path.
        test_typ = os.path.join(
            BASE_DIR, "skills", "editorial-studio", "examples", "monograph", "source.typ"
        )
    if os.path.exists(test_typ):
        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as tf:
            out_pdf = tf.name
        try:
            t0 = time.perf_counter()
            comp_res = server.handle_call_tool("compile_publication_monograph", {
                "input_path": test_typ,
                "output_path": out_pdf,
                "engine": "auto"
            })
            t_comp = time.perf_counter() - t0
            # compile_document reports success=True. The error wrapper uses status="error".
            assert comp_res.get("success") is True or comp_res.get("status") == "success", comp_res
            assert os.path.isfile(out_pdf)
            assert t_comp < 2.0, f"Execution time {t_comp:.3f}s exceeded 2.0s limit"
            print(f"[PASS] (7/8) compile_publication_monograph ({t_comp:.3f}s): success={comp_res.get('success')} status={comp_res.get('status')}")
        finally:
            if os.path.exists(out_pdf):
                os.remove(out_pdf)
    else:
        # Test error handling on missing input
        t0 = time.perf_counter()
        comp_res = server.handle_call_tool("compile_publication_monograph", {
            "input_path": "nonexistent_sample.typ"
        })
        t_comp = time.perf_counter() - t0
        assert comp_res.get("status") == "error"
        print(f"[PASS] (7/8) compile_publication_monograph error handling ({t_comp:.3f}s): {comp_res.get('error')[:40]}...")

    # 8. audit_publication_preflight
    t0 = time.perf_counter()
    preflight_res = server.handle_call_tool("audit_publication_preflight", {
        "pdf_path": test_pdf
    })
    t_pref = time.perf_counter() - t0
    assert "checks" in preflight_res or "status" in preflight_res
    assert t_pref < 2.0, f"Execution time {t_pref:.3f}s exceeded 2.0s limit"
    print(f"[PASS] (8/8) audit_publication_preflight ({t_pref:.3f}s): status={preflight_res.get('status')}")
    if test_pdf_is_temp and os.path.exists(test_pdf):
        os.remove(test_pdf)

    print("=" * 80)
    print("ALL TESTED MCP ENDPOINTS RESPONDED IN < 2.0s AND RETURNED STRUCTURED JSON")
    print("=" * 80)

if __name__ == "__main__":
    run_probe()
