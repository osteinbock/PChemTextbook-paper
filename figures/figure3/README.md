# Figure 3: one plotting script, six CSV files

Run from any working directory:

    python path/to/figure3_plot_package/plot_figure3.py

Or open a terminal in this folder and run:

    python plot_figure3.py

The script writes `output/figure3.png` (400 dpi), `figure3.pdf`, `figure3.svg` and layout metadata. It reads only the six CSV files in `data/`; it does not read textbook PDFs, assessment JSONs, project paths, or another Python module. No grading or model calls occur.

Requirements: Python 3.10 or later, Matplotlib, NumPy, SciPy, and an installed Arial font (regular and bold). The exact library versions used are in `requirements.txt`. If needed, install them with `python -m pip install -r requirements.txt`. Arial itself is not bundled. For a different font, edit `FONT_FAMILY` in the script; this can change layout.

## Inputs

- `scores.csv`: 184 plotted assessments, final rubric-first means/SDs, native/rubric counts, retained rubric means and display coordinates. No raw score changes.
- `parts.csv`: six main-book part ranges for the colored band; replaces the original section-JSON lookup.
- `sol_deviations.csv`: 86 mean-centered Sol grades from 35 repeated source-sections.
- `normal_fit.csv`: the saved Gaussian fit (σ = 0.1543788814058829); the script draws this stored fit and does not refit or change the sample.
- `histogram_bins.csv`: saved bin edges/counts; checked against the deviations.
- `astra_checks.csv`: four previously completed Astra scores and offsets from prior Sol means. These annotate the histogram and do not enter its bins or fit.

This freezes the current figure: 101 main sections, eight Fleming additions, regular black D/M labels, equal vertical arrows, sigma text at count 15.5, Arial typography, and the inset placement that avoids the new error bar. Figure-specific count assertions intentionally detect accidental missing rows. Caption counts should be revised if the dataset is changed.

The data are derived plotting inputs. Original raw reviews, source/license records, prompts, assignments, and the full study report remain in `textbook_comparison_pilot/fleming_extension/`. This plotting package needs none of those files to run.
