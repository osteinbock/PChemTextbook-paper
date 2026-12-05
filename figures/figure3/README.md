# Figure 3: plotting scripts and six CSV files

Run from any working directory:

    python path/to/figure3/plot_figure3.py

The script writes `output/figure3.png` (400 dpi), `figure3.pdf`, `figure3.svg` and layout metadata. It reads only
the six CSV files in `data/`; it makes no model calls and reads no textbook files.

Requirements: Python 3.10 or later, Matplotlib, NumPy, SciPy (versions in `requirements.txt`) and an installed Arial
font (regular and bold; the scripts load it from `C:/Windows/Fonts`). Another font changes the layout.

## Inputs

- `scores.csv`: the 176 Sol assessments in the main panel (101 main-book sections, 27 main-book repeats, 20 DeVoe,
  19 Wikipedia, 9 Ellgen), with rubric means, sample SDs across the rubric means and display positions.
- `parts.csv`: the six book parts for the colored band.
- `sol_deviations.csv`: 86 Sol grades from 35 repeated sections, centered on each section's mean (inset).
- `normal_fit.csv`: the normal fit to these deviations (σ = 0.154); `pooled_within_section_sd` (0.200) corrects
  for the 35 fitted section means.
- `histogram_bins.csv`: bin edges and counts, checked against the deviations.
- `astra_checks.csv`: four GPT-6.2 Astra scores and their offsets from the prior Sol means (inset arrows; not in
  the histogram or its fit).

## Origin

`plot_figure3.py` and `histogram_overlay.py` are GPT's `astra_repeat_check/plot.py` and `histogram_overlay.py` from
the evaluation workspace, changed only in where they read and write files (and the book parts come from
`parts.csv` instead of the section assignment files). Columns holding local file paths were removed from the
CSV files; no values were changed. Raw reviews, prompts and assignments are in
`evaluation/GPT_evaluation_archive_2026-11-28.zip`.

An earlier version of this folder (until commit 3f9c61d) drew a 184-point variant with the eight Fleming
assessments and a different inset; the manuscript figure is the 176-point version here.
