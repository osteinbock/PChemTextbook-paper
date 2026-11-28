"""Standalone Figure 3. Run python plot_figure3.py; reads only data/*.csv.
Requires NumPy, SciPy, Matplotlib, and an installed Arial font.
Writes PNG, PDF, SVG and layout metadata into output/.
"""
import csv
import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle
from matplotlib.ticker import MultipleLocator, MaxNLocator
import numpy as np
from scipy.stats import norm

def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))

def draw_histogram(ax, root, compact=True):
    root = Path(root)
    results = root / "data"
    residuals = [float(row["deviation_all_runs"]) for row in rows(results / "sol_deviations.csv")]
    fit = rows(results / "normal_fit.csv")[0]
    bins = rows(results / "histogram_bins.csv")
    scores = rows(results / "astra_checks.csv")
    assert len(residuals) == 86 and int(fit["book_sections"]) == 35
    assert len(scores) == 4
    edges = np.array([float(row["left"]) for row in bins] + [float(bins[-1]["right"])])
    assert np.allclose(np.diff(edges), edges[1] - edges[0])
    mu, sigma = float(fit["normal_fit_mean"]), float(fit["normal_fit_sd_mle"])
    assert abs(sigma - .1543788814058829) < 1e-12
    arrows = sorted(scores, key=lambda row: (float(row["deviation_from_sol_mean"]), row["arrow_label"]))
    deltas = [float(row["deviation_from_sol_mean"]) for row in arrows]
    left = min(float(edges[0]), min(deltas) - .10)
    right = max(float(edges[-1]), max(deltas) + .10)
    if left < edges[0]:
        left = math.floor(left * 10) / 10
    if right > edges[-1]:
        right = math.ceil(right * 10) / 10
    counts, _, _ = ax.hist(residuals, bins=edges, density=False,
                           color="#a8c4d4", edgecolor="white", linewidth=.4 if compact else .6)
    assert list(map(int, counts)) == [int(row["count"]) for row in bins]
    grid = np.linspace(left, right, 700)
    count_scale = len(residuals) * (edges[1] - edges[0])
    ax.plot(grid, count_scale * norm.pdf(grid, mu, sigma), color="#861e3e", linewidth=1 if compact else 1.3)
    # The annotation band has no observations. Only arrow x positions encode data;
    # heights and text offsets are selected for legibility, not frequencies.
    ax.set(xlim=(left, right), ylim=(0, 32), yticks=[0, 10, 20],
           xlabel="Score deviation", ylabel="Count")
    if left >= -.56 and right <= .56:
        ax.set_xticks([-.4, 0, .4])
    else:
        ax.xaxis.set_major_locator(MaxNLocator(nbins=3 if compact else 5, min_n_ticks=3))
    label_size = 6.5 if compact else 10
    tick_size = 6.5 if compact else 9
    ax.xaxis.label.set_size(label_size)
    ax.yaxis.label.set_size(label_size)
    ax.xaxis.labelpad = 1 if compact else 4
    ax.yaxis.labelpad = 1 if compact else 4
    ax.tick_params(axis="both", labelsize=tick_size, length=2 if compact else 3,
                   width=.5, pad=1.5 if compact else 3)
    ax.spines[["top", "right"]].set_visible(False)
    for spine in ("left", "bottom"):
        ax.spines[spine].set_linewidth(.5)
        ax.spines[spine].set_color("#9aabb4")
    # Main-book labels sit beside their arrows, freeing room to lower the D row.
    # Arrow x coordinates and lengths stay exact; all new labels remain regular.
    annotation_font = font_manager.FontProperties(fname=FONT_FILES["normal"], weight="normal")
    arrow_metadata = []
    for row, delta in zip(arrows, deltas, strict=True):
        is_main = row["source"] == "OpenPChem"
        label_y, tail_y = (20.6, 21.2) if is_main else (29.5, 24.7)
        tip_y = tail_y - 2.4
        alignment = ("right" if row["arrow_label"] == "M2" else "left") if is_main else "center"
        text_x = delta + ((-1 if row["arrow_label"] == "M2" else 1) * .015 * (right - left)) if is_main else delta
        vertical_alignment = "center" if is_main else "top"
        ax.text(text_x, label_y, row["arrow_label"], ha=alignment, va=vertical_alignment,
                fontproperties=annotation_font, fontsize=5.8 if compact else 9,
                color="black", fontweight="normal", zorder=9)
        annotation = ax.annotate("", xy=(delta, tip_y), xytext=(delta, tail_y),
                                xycoords="data", textcoords="data", annotation_clip=False,
                                arrowprops=dict(arrowstyle="-|>", color="black",
                                                lw=.65 if compact else 1.1,
                                                mutation_scale=5.7 if compact else 9,
                                                shrinkA=0, shrinkB=0))
        annotation.set_zorder(8)
        arrow_metadata.append(dict(job_id=row["job_id"], label=row["arrow_label"],
                                   source=row["source"], section=row["section"],
                                   score=float(row["score"]), sol_mean=float(row["sol_mean"]),
                                   deviation=delta, exact_x=delta,
                                   text_x=text_x, text_y=label_y, text_alignment=alignment,
                                   text_vertical_alignment=vertical_alignment,
                                   arrow_start_x=delta, arrow_start_y=tail_y,
                                   arrow_tip_y=tip_y, arrow_orientation="vertically down",
                                   arrow_length_count_units=2.4,
                                   annotation_color="black", label_weight="normal",
                                   vertical_position_is_annotation_only=True))
    ax.text(.98, 15.5, f"σ = {sigma:.3f}", transform=ax.get_yaxis_transform(),
            ha="right", va="center", fontsize=6 if compact else 9, color="#40555f",
            bbox=dict(facecolor="white", edgecolor="none", alpha=.9, pad=.2))
    return dict(sol_histogram_grades=len(residuals), sol_repeated_sections=35,
                sol_normal_fit_sd=sigma, astra_reviews=4,
                astra_included_in_histogram_or_fit=False, x_limits=[left, right],
                annotation_count_band=[18.8, 29.5], sigma_y_count=15.5, arrows=arrow_metadata,
                arrow_definition="Astra score minus the frozen mean of three earlier Sol scores for the same passage. Arrow height is not a frequency.")

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "output"
OUT.mkdir(exist_ok=True)
STEM = "figure3"
WIDTH_MM, HEIGHT_MM = 101, 89
MAIN_MARKER_SCALE = 1.15
ELLGEN_MARKER_SCALE = 1.25
# Arial is deliberately required rather than silently substituting another font.
# To use another installed family, change this one setting (metrics may differ).
FONT_FAMILY = "Arial"
FONT_FILES = {}
for weight in ("normal", "bold"):
    try:
        FONT_FILES[weight] = font_manager.findfont(
            font_manager.FontProperties(family=FONT_FAMILY, weight=weight),
            fallback_to_default=False)
    except ValueError as error:
        raise SystemExit("Arial is required for identical typography. Install Arial or change FONT_FAMILY in this script.") from error
    font_manager.fontManager.addfont(FONT_FILES[weight])
with (ROOT / "data/scores.csv").open(encoding="utf-8-sig", newline="") as stream:
    records = list(csv.DictReader(stream))
assert len(records) == 184

COLORS = {"OpenPChem": "#164f6b", "DeVoe": "#861e3e", "Wikipedia": "#238281", "Ellgen": "#c89d36", "Fleming": "#8471ab"}
MAIN = sorted((r for r in records if r["phase"] == "historical"), key=lambda r: float(r["x_position"]))
assert len(MAIN) == 101
with (ROOT / "data/parts.csv").open(encoding="utf-8-sig", newline="") as stream:
    parts = list(csv.DictReader(stream))
for part in parts:
    part["first_x"] = float(part["first_x"])
    part["last_x"] = float(part["last_x"])

PART_STYLES = {
    "Foundations": ("F", "#dfe6ed"),
    "Thermodynamics": ("Thermo.", "#d36880"),
    "Kinetics": ("Kin.", "#f0c567"),
    "Quantum mechanics": ("Quantum", "#68adc9"),
    "Spectroscopy": ("Spectr.", "#60b4a5"),
    "Statistical mechanics": ("Stat.", "#b7a7cb"),
}
assert len(parts) == 6

used_sections = {r["main_section"] for r in records if r["phase"] != "historical"}
ticks = [r for r in MAIN if r["main_section"] in used_sections]
assert len(ticks) == 23
plt.rcParams.update({
    "font.family": FONT_FAMILY, "font.size": 8.5,
    "text.color": "#23343d", "axes.labelcolor": "#23343d",
    "xtick.color": "#566871", "ytick.color": "#566871",
    "axes.linewidth": .6, "svg.fonttype": "none", "pdf.fonttype": 42,
})
fig = plt.figure(figsize=(WIDTH_MM / 25.4, HEIGHT_MM / 25.4))
# Preserve the plot field's physical size while reserving space for right labels.
AX_LEFT = 14.25 / WIDTH_MM
AX_WIDTH = 78.85 / WIDTH_MM
ax = fig.add_axes([AX_LEFT, .17, AX_WIDTH, .74])

groups = [
    (lambda r: r["phase"] == "historical", "OpenPChem", "o", 1.9, True),
    (lambda r: r["source"] == "OpenPChem" and r["phase"] not in ("historical", "devoe_rerun"), "OpenPChem", "o", 2.8, False),
    (lambda r: r["source"] == "OpenPChem" and r["phase"] == "devoe_rerun", "OpenPChem", "*", 4.7, True),
    (lambda r: r["source"] == "DeVoe" and r["phase"] not in ("additional_repeat", "devoe_rerun"), "DeVoe", "D", 3.0, True),
    (lambda r: r["source"] == "DeVoe" and r["phase"] == "additional_repeat", "DeVoe", "D", 3.2, False),
    (lambda r: r["source"] == "DeVoe" and r["phase"] == "devoe_rerun", "DeVoe", "*", 4.7, True),
    (lambda r: r["source"] == "Wikipedia" and r["phase"] != "additional_repeat", "Wikipedia", "s", 2.9, True),
    (lambda r: r["source"] == "Wikipedia" and r["phase"] == "additional_repeat", "Wikipedia", "s", 3.2, False),
    (lambda r: r["source"] == "Ellgen" and r["phase"] != "additional_repeat", "Ellgen", "^", 3.3, True),
    (lambda r: r["source"] == "Ellgen" and r["phase"] == "additional_repeat", "Ellgen", "^", 3.8, False),
    (lambda r: r["source"] == "Fleming", "Fleming", "p", 3.6, True),
]
plotted = 0
for z, (select, source, marker, size, filled) in enumerate(groups, 3):
    subset = [r for r in records if select(r)]
    plotted += len(subset)
    color = COLORS[source]
    for row in subset:
        x, y = float(row["display_x"]), float(row["mean"])
        if row["sample_sd"]:
            ax.errorbar(x, y, yerr=float(row["sample_sd"]), fmt="none",
                        ecolor=color, elinewidth=.45 if source == "OpenPChem" else .55,
                        capsize=.65 if source == "OpenPChem" else 1,
                        capthick=.5, zorder=z, alpha=1)
    ellgen_repeat = source == "Ellgen" and not filled
    if ellgen_repeat:
        # Knock out overlapping bars/primary symbols behind the open triangles.
        ax.plot([float(r["display_x"]) for r in subset], [float(r["mean"]) for r in subset],
                linestyle="none", marker=marker,
                markersize=size * MAIN_MARKER_SCALE * ELLGEN_MARKER_SCALE,
                markerfacecolor="white", markeredgecolor="none", zorder=z + 1)
    ax.plot([float(r["display_x"]) for r in subset], [float(r["mean"]) for r in subset],
            linestyle="none", marker=marker,
            markersize=size * MAIN_MARKER_SCALE * (ELLGEN_MARKER_SCALE if source == "Ellgen" else 1),
            markerfacecolor="none" if ellgen_repeat else color if filled else "white",
            markeredgecolor="white" if filled else color,
            markeredgewidth=1 if ellgen_repeat else .2 if filled else .7,
            alpha=1, zorder=z + 2 if ellgen_repeat else z + 1)
assert plotted == len(records)

for part in parts:
    label, color = PART_STYLES[part["name"]]
    left, right = part["first_x"] - .5, part["last_x"] + .5
    ax.add_patch(Rectangle((left, 1.025), right - left, .06,
                           transform=ax.get_xaxis_transform(), facecolor=color,
                           edgecolor="white", linewidth=.65, clip_on=False))
    ax.text((left + right) / 2, 1.055, label,
            transform=ax.get_xaxis_transform(), ha="center", va="center",
            fontsize=8, weight="bold", color="#23343d", clip_on=False)
    if part["first_x"] > 1:
        ax.axvline(left, color="#e6ebee", linewidth=.5, zorder=0)

ax.set(xlim=(0, 102), ylim=(0, 9), yticks=range(10), ylabel="Mean GPT score (0-9)")
ax.set_xticks([0, 20, 40, 60, 80, 100])
ax.xaxis.set_minor_locator(MultipleLocator(10))
ax.tick_params(axis="x", which="major", length=3, width=.6, labelsize=8.5)
ax.tick_params(axis="x", which="minor", length=1.8, width=.45)
ax.tick_params(axis="y", length=2, width=.5, labelsize=8.5)
ax.yaxis.label.set_size(10.5)
ax.yaxis.label.set_weight("bold")
ax.grid(axis="y", color="#e3eaed", linewidth=.45, zorder=0)
ax.set_axisbelow(True)
ax.spines[["top", "right"]].set_visible(False)
ax.spines[["left", "bottom"]].set_color("#9aabb4")

label_rows = [{"section": row["native_section"], "section_index": float(row["x_position"])} for row in MAIN]

handles = [Line2D([], [], linestyle="none", marker=marker,
                  markersize=4.3 * (ELLGEN_MARKER_SCALE if source == "Ellgen" else 1),
                  markerfacecolor=COLORS[source], markeredgecolor="white", markeredgewidth=.25,
                  label=label)
           for source, label, marker in [("OpenPChem", "Main book", "o"), ("DeVoe", "DeVoe", "D"),
                                          ("Wikipedia", "Wikipedia", "s"), ("Ellgen", "Ellgen", "^"), ("Fleming", "Fleming", "p")]]
legend_options = dict(handles=handles, ncol=1, frameon=False, labelspacing=.45,
                      handletextpad=.45, columnspacing=1.4, borderaxespad=0)
old_legend = ax.legend(loc="lower left", bbox_to_anchor=(.015, .015),
                       fontsize=9.8, **{**legend_options, "handles": handles[:4]})
fig.canvas.draw()
old_box = old_legend.get_window_extent(fig.canvas.get_renderer())
old_centre_display = np.array([(old_box.x0 + old_box.x1) / 2, (old_box.y0 + old_box.y1) / 2])
legend_centre = ax.transAxes.inverted().transform(old_centre_display)
old_legend.remove()
legend = ax.legend(loc="center", bbox_to_anchor=legend_centre, fontsize=8.8, **legend_options)
fig.canvas.draw()
new_box = legend.get_window_extent(fig.canvas.get_renderer())
new_centre_display = np.array([(new_box.x0 + new_box.x1) / 2, (new_box.y0 + new_box.y1) / 2])
assert np.linalg.norm(new_centre_display - old_centre_display) < .1
(OUT / (STEM + "_legend_layout.json")).write_text(json.dumps({
    "previous_font_pt": 9.8, "font_pt": 8.8,
    "centre_axes": legend_centre.tolist(),
    "centre_shift_pixels_at_layout_dpi": float(np.linalg.norm(new_centre_display - old_centre_display)),
}, indent=2) + "\n", encoding="utf-8")

ax.set_xlabel("Section count", fontsize=10, fontweight="bold", labelpad=4)

for value, label in [(0, "Unusable"), (5, "Adequate"), (9, "Outstanding")]:
    ax.plot([1, 1.012], [value, value], transform=ax.get_yaxis_transform(),
            color="#9aabb4", linewidth=.5, clip_on=False)
    ax.text(1.055, value, label, transform=ax.get_yaxis_transform(), rotation=90,
            ha="center", va="bottom" if value == 0 else "top" if value == 9 else "center",
            fontsize=8, color="#40555f", clip_on=False)

# Keep the saved Sol-only data/fit; new Astra scores are separate arrows.
inset_bounds = [.57, .10, .405, .19]
inset = ax.inset_axes(inset_bounds)
overlay_metadata = draw_histogram(inset, ROOT, compact=True)
overlay_metadata["placement_axes"] = inset_bounds
overlay_metadata["placement_main_data"] = dict(
    x_left=102*inset_bounds[0], x_right=102*(inset_bounds[0]+inset_bounds[2]),
    y_bottom=9*inset_bounds[1], y_top=9*(inset_bounds[1]+inset_bounds[3]))
sigma = overlay_metadata["sol_normal_fit_sd"]

for suffix in ("png", "svg", "pdf"):
    fig.savefig(OUT / (STEM + "." + suffix), dpi=400, facecolor="white")
plt.close(fig)

for name, data in [(STEM + "_parts.csv", parts), (STEM + "_labels.csv", label_rows)]:
    with (OUT / name).open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(data[0]))
        writer.writeheader()
        writer.writerows(data)

(OUT / (STEM + "_arrows.json")).write_text(json.dumps(overlay_metadata, indent=2) + "\n", encoding="utf-8")

print(json.dumps({"points": plotted, "main_book_sections": 101, "parts_and_foundations": len(parts),
                  "canvas_mm": [WIDTH_MM, HEIGHT_MM], "x_axis": "regular section count",
                  "aggregation": "mean of rubric means", "error_bars": "sample SD across rubric means",
                  "inset_normal_sd": sigma,
                  "font_family": "Arial", "part_labels": "bold names, no Roman numerals", "palette": COLORS,
                  "output": str(OUT / (STEM + ".png"))}))
