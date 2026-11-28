"""Validate the compiled bold TikZ figure and export its previews."""
from pathlib import Path
import csv
import json
import re

import pymupdf
from PIL import Image

HERE = Path(__file__).resolve().parent


def main():
    source = (HERE / "page_counts.tex").read_text()
    values = {key: int(value) for key, value in re.findall(r"\\def\\Pages(\w+)\{(\d+)\}", source)}
    rows = [
        ("Foundations", "F", "Semester 1"), ("Thermo", "Thermo", "Semester 1"),
        ("Kinetics", "Kinetics", "Semester 1"), ("Quantum", "Quantum", "Semester 2"),
        ("Spectroscopy", "Spectr.", "Semester 2"), ("StatMech", "StatMech", "Semester 2"),
        ("Data", "Data", "Support"), ("Solutions", "Solutions", "Support"),
        ("Other", "Other", "Support"),
    ]
    assert set(values) == {key for key, _, _ in rows}
    total = sum(values.values())
    pdf_ranges = {
        "Foundations": [(14, 27)], "Thermo": [(28, 197)], "Kinetics": [(198, 254)],
        "Quantum": [(256, 409)], "Spectroscopy": [(410, 477)], "StatMech": [(478, 524)],
        "Data": [(525, 555)], "Solutions": [(556, 639)],
        "Other": [(1, 13), (255, 255), (640, 649)],
    }
    coverage = []
    for key, ranges in pdf_ranges.items():
        assert sum(last - first + 1 for first, last in ranges) == values[key], key
        for first, last in ranges:
            coverage.extend(range(first, last + 1))
    assert total == 649 and len(coverage) == 649 and set(coverage) == set(range(1, 650))
    teaching = sum(values[key] for key, _, group in rows if group != "Support")
    support = total - teaching
    angles = {key: 360 * value / total for key, value in values.items()}
    assert abs(sum(angles.values()) - 360) < 1e-9
    assert all(abs(angles[key] / values[key] - 360 / total) < 1e-9 for key in values)
    with (HERE / "page_counts.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow(["category", "pages", "share_percent_of_book", "angle_degrees", "group", "pdf_page_ranges", "status"])
        for key, label, semester in rows:
            ranges = "; ".join(str(first) if first == last else f"{first}-{last}" for first, last in pdf_ranges[key])
            writer.writerow([label, values[key], round(100 * values[key] / total, 2), round(angles[key], 5), semester, ranges, "verified"])

    doc = pymupdf.open(HERE / "openpchem_figure.pdf")
    assert len(doc) == 1, f"Expected one page; got {len(doc)}"
    page = doc[0]
    size_mm = [round(value * 25.4 / 72, 3) for value in (page.rect.width, page.rect.height)]
    assert abs(size_mm[0] - 250) < .2 and abs(size_mm[1] - 120) < .2, size_mm
    assert not page.get_images(), "Expected a fully vector figure"
    text = page.get_text()
    flat_text = " ".join(text.split())
    compact_text = "".join(text.split())
    for label in ["A", "B", "C", "F", "Thermo", "Kinetics", "Quantum", "Spectr.", "StatMech",
                  "Planning", "v1", "v2", "v2.1", "v2.1.1", "Writer 1", "Writer N",
                  "German", "Spanish (point, comma)", "Review", "Pilot", "Translation feedback", "Gate",
                  "Project rules", "Voice", "Style", "Formatting", "Notation",
                  "Figures & accessibility", "Outline", "Day 2–5", "11–12", "13–14", "15", "Textbook + website",
                  "Weekly quota", "6 days",
                  "Checker agents", "Science", "Numbers", "Pedagogy", "Build/accessibility",
                  "Registry agents", "Human & ChatGPT Review", "Chapter editor"]:
        assert label in flat_text, f"Missing figure label: {label}"
    # Curved labels are emitted as separate rotated glyphs in the PDF text layer.
    for label in ["Data", "Solutions", "Other", "Semester1", "Semester2"]:
        assert label in compact_text, f"Missing curved outer label: {label}"
    for removed in ["Textbook composition", "Project development", "Agentic writing process",
                    "2026", "English", "Approx.", "Foundations", "Front/back", "QM", "Writer n", "Writer 2", "≈", "Chapters", "Chapter agents", "Structure", "Day 15", "1 day", "Perplexity", "Pilots", "Spanish-point", "Spanish-comma", "Point Review"]:
        assert removed not in text, f"Unwanted annotation remains: {removed}"
    assert "\\approx" not in (HERE / "openpchem_figure.tikz").read_text(encoding="utf-8")
    spans = [span for block in page.get_text("dict")["blocks"] if "lines" in block
             for line in block["lines"] for span in line["spans"]]
    clipped = []
    for span in spans:
        rect = pymupdf.Rect(span["bbox"])
        if rect.x0 < -.2 or rect.y0 < -.2 or rect.x1 > page.rect.width + .2 or rect.y1 > page.rect.height + .2:
            clipped.append(span["text"])
    assert not clipped, f"Text outside page: {clipped}"
    panels = [span for span in spans if span["text"] in ["A", "B", "C"]]
    assert len(panels) == 3 and all("Arial" in span["font"] and "Bold" in span["font"] for span in panels)
    b_label = next(span for span in panels if span["text"] == "B")
    day_labels = [span for span in spans if span["text"] in ["Day 2–5", "11–12", "13–14", "15"]]
    assert len(day_labels) == 4
    assert all(abs(span["origin"][1] - b_label["origin"][1]) < .05 for span in day_labels)
    assert re.findall(r"\bDays?\b", text) == ["Day"], "Only the first day-range label has a Day prefix"
    fonts = [{"name": font[3], "type": font[2], "embedded": bool(doc.extract_font(font[0])[3])}
             for font in page.get_fonts()]
    assert all("Arial" in font["name"] and font["embedded"] for font in fonts), fonts
    log = (HERE / "openpchem_figure.log").read_text(errors="replace")
    assert "Output written on" in log and "Overfull" not in log and "Missing character:" not in log

    page.get_pixmap(dpi=300, alpha=False).save(HERE / "openpchem_figure.png")
    page.get_pixmap(dpi=144, alpha=False).save(HERE / "openpchem_figure_preview.png")
    (HERE / "openpchem_figure.svg").write_text(page.get_svg_image(text_as_path=True), encoding="utf-8")
    with Image.open(HERE / "openpchem_figure_preview.png") as preview:
        preview.convert("L").save(HERE / "openpchem_figure_grayscale.png")
    result = {
        "pages": len(doc), "size_mm": size_mm, "book_pages": total,
        "teaching_pages": teaching, "support_pages": support, "count_status": "verified release pagination",
        "release_pdf": "OpenPChem_v2.1.1_2026-11-25.pdf",
        "release_pdf_sha256": "d34df0c3dad4e9aef9a6e27d6e25f534b4fb8fb20e4a289c00fb154f80e85318",
        "semester_1_pages": sum(values[key] for key in ["Foundations", "Thermo", "Kinetics"]),
        "semester_2_pages": sum(values[key] for key in ["Quantum", "Spectroscopy", "StatMech"]),
        "denominator": "Whole book: the teaching, semester and support arcs all use the same 360-degree page scale",
        "degrees_per_page": 360 / total,
        "angles_degrees": {key: round(angle, 5) for key, angle in angles.items()},
        "support_arc_degrees": round(sum(angles[key] for key in ["Data", "Solutions", "Other"]), 5),
        "ring_width_mm": 6, "pie_label_alignment": "Radial sector bisectors; left-side labels reversed for readability",
        "calendar": {"day_1": "2026-11-11", "day_15": "2026-11-25", "elapsed_days": 14},
        "calendar_day_ranges": {"planning": [1, 1], "v1": [2, 5], "v2": [11, 12], "v2.1": [13, 14], "v2.1.1": [15, 15]},
        "calendar_display": {"labels": ["Day 2–5", "11–12", "13–14", "15"], "position": "same baseline as panel B label", "planning_label": None},
        "restored_intervals": ["Nov 22-23: review and preparation", "Nov 24-25: later corrections and edition work"],
        "weekly_quota_pause_days": 6, "checker_writer_clearance_mm": 3.5,
        "english_is_main_line": True,
        "english_label_shown": False,
        "timeline_main_chain_extension_mm": 43,
        "timeline_vertical_shift_mm": 2.5,
        "right_review_label_adjustments_mm": {"horizontal_arrow_label_down": 1.2, "vertical_arrow_label_right": 1.2},
        "timeline_positions_mm": {"planning": 78, "v1": 100, "v2": 136, "v2.1": 182, "v2.1.1": 230},
        "main_chain_gaps_mm": {"v1_to_v2": 22, "v2_to_v2.1": 30, "v2.1_to_v2.1.1": 29},
        "translation_return_routing": {"German": "one orthogonal return above the chain", "Spanish pilot": "short L-return from the interval before 2.1", "Spanish point review": "vertical into 2.1.1"},
        "language_future_continuations": {"English": {"end_x_mm": 248, "y_mm": -33.5}, "German": {"end_x_mm": 248, "y_mm": -10.5}, "Spanish": {"end_x_mm": 248, "y_mm": -56.5}},
        "language_future_arrow_lengths_mm": {"English": 8, "German": 10, "Spanish": 10},
        "translation_node_centres_x_mm": {"German": 222, "Spanish": 222},
        "translation_pilot_centres_x_mm": {"German": 162, "Spanish": 162},
        "language_sources": {"German": "v2, followed by updates", "Spanish pilot": "line between v2 and v2.1 before the 2.1 release", "Spanish full run": "v2.1"},
        "translation_pilots_precede_full_runs": True,
        "translation_feedback": ["German to English 2.1", "Spanish pilot to English 2.1", "Spanish point-edition review to English 2.1.1"],
        "spanish_variants": "One translation with decimal-point and decimal-comma outputs; only the point edition supplied the depicted 2.1.1 review feedback",
        "gate_checks": ["PDF/UA-2", "axe", "320 px reflow", "regression in revision stages"],
        "pipeline_scope": "C shows the initial v1 authoring chain; later chapter-lead organization is described in the caption",
        "shared_specification_files": ["CLAUDE.md", "spec/voice_textbook.md", "spec/style_guide.md", "spec/formatting.md", "spec/figures_and_accessibility.md", "spec/notation.md"],
        "outline_source": "outline/", "chapter_stage": "Chapter editor",
        "chapter_feedback": {"from": "Chapter editor", "to": "Section editor", "style": "red dotted arrow, matching section-to-writers", "route": "beneath both editor boxes"},
        "v1_v2_edge_gap_mm": 22, "inner_label_font_pt": 7.3,
        "inner_label_radii_mm": {"F": 18.4, "Thermo": 11.2, "Kinetics": 13.0, "Quantum": 12.6, "Spectr.": 13.0, "StatMech": 13.8},
        "outer_ring_text": "Individually measured Arial glyphs; Semester 1 has a modestly tighter 20 mm optical text arc shifted outward 4.3 mm to retain its middle position; other labels retain their concentric geometry",
        "semester_1_text_arc": {"midline_radius_mm": 20, "outward_shift_mm": 4.3, "middle_position_radius_mm": 24.3, "font_pt": 9, "letter_spacing_mm": .12},
        "panel_c_vertical_shift_mm": 8,
        "human_review_return_style": "red dotted, matching the other revision returns",
        "human_review_return_horizontal_raise_mm": 2,
        "human_review_return_target": "Project rules, retained at its original position",
        "separate_input_boxes": ["Project rules", "Voice", "Style", "Formatting", "Figures & accessibility", "Notation", "Outline"],
        "input_box_width_mm": 28.4, "orchestrator_input_connector_mm": 8.8,
        "input_block_horizontal_shift_mm": 3,
        "structure_folded_into": ["Formatting", "Outline"],
        "output_label": "Textbook + website",
        "output_layout": {"inline_with_main_flow": True, "label_anchor_x_mm": 234, "node_centre_y_mm": -96},
        "review_label": "Human & ChatGPT Review",
        "writer_labels": ["Writer 1", "...", "Writer N"],
        "fonts": fonts, "text_outside_page": clipped,
        "panel_labels": [{"text": span["text"], "font": span["font"], "size_pt": round(span["size"], 2)}
                         for span in panels],
        "validation": "passed; visual review also required",
    }
    (HERE / "validation.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps({"pages": len(doc), "size_mm": size_mm, "book_pages": total,
                      "fonts": fonts, "text_outside_page": clipped}, indent=2))


if __name__ == "__main__":
    main()
