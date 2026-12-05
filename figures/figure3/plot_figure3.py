"""Figure 3 of the manuscript (176 Sol assessments, Astra arrows in the inset), from GPT's astra_repeat_check/plot.py.
Only file locations differ from the original: inputs in data/, outputs in output/, book parts from data/parts.csv."""
import csv
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle
from matplotlib.ticker import MultipleLocator
import numpy as np
from scipy.stats import norm

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
OUT = ROOT / "output"
OUT.mkdir(exist_ok=True)
STEM = "figure3"
WIDTH_MM, HEIGHT_MM = 101, 89
MAIN_MARKER_SCALE = 1.15
ELLGEN_MARKER_SCALE = 1.25
for font_file in ("arial.ttf", "arialbd.ttf"):
    font_manager.fontManager.addfont(str(Path("C:/Windows/Fonts") / font_file))
with (DATA / "scores.csv").open(encoding="utf-8-sig", newline="") as stream:
    records = list(csv.DictReader(stream))
assert len(records) == 176

COLORS = {"OpenPChem": "#164f6b", "DeVoe": "#861e3e", "Wikipedia": "#238281", "Ellgen": "#c89d36"}
MAIN = sorted((r for r in records if r["phase"] == "historical"), key=lambda r: float(r["x_position"]))
assert len(MAIN) == 101
# book parts (first and last section of each part), saved from the original run's section assignments
with (DATA / "parts.csv").open(encoding="utf-8-sig", newline="") as stream:
    parts = [dict(r, first_x=float(r["first_x"]), last_x=float(r["last_x"])) for r in csv.DictReader(stream)]
assert [p["first_section"] for p in parts] == ["0.1", "1.1", "10.1", "13.1", "21.1", "25.1"]
assert all(any(r["native_section"] == p["first_section"] and float(r["x_position"]) == p["first_x"] for r in MAIN)
           for p in parts)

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
    "font.family": "Arial", "font.size": 8.5,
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
                                          ("Wikipedia", "Wikipedia", "s"), ("Ellgen", "Ellgen", "^")]]
legend_options = dict(handles=handles, ncol=1, frameon=False, labelspacing=.45,
                      handletextpad=.45, columnspacing=1.4, borderaxespad=0)
old_legend = ax.legend(loc="lower left", bbox_to_anchor=(.015, .015),
                       fontsize=9.8, **legend_options)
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
import sys
sys.path.insert(0, str(ROOT))                  # runs from any working directory
from histogram_overlay import draw_histogram
inset = ax.inset_axes([.57, .12, .405, .22])
overlay_metadata = draw_histogram(inset, DATA, compact=True)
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
