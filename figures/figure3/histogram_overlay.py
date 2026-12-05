"""Inset of Figure 3: Sol histogram with separate Astra-minus-Sol mean arrows (from GPT's astra_repeat_check)."""
import csv
import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.lines import Line2D
from matplotlib.ticker import MaxNLocator
import numpy as np
from scipy.stats import norm

COLORS = {"OpenPChem": "#164f6b", "DeVoe": "#861e3e"}


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def draw_histogram(ax, data, compact=True):
    data = Path(data)
    residuals = [float(row["deviation_all_runs"]) for row in rows(data / "sol_deviations.csv")]
    fit = rows(data / "normal_fit.csv")[0]
    bins = rows(data / "histogram_bins.csv")
    scores = rows(data / "astra_checks.csv")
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
    annotation_font = font_manager.FontProperties(fname="C:/Windows/Fonts/arial.ttf", weight="normal")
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

