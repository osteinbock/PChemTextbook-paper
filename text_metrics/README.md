# Text metrics of the book and four open textbooks (Table 1)

Python scripts that measure sentence length, readability and inline math, number and punctuation load in the body
prose of the book (English, version 2.1.1) and four open physical chemistry textbooks written by people.

| File | What it does |
| --- | --- |
| `phaseA2.py` | Extraction: body prose from the PDFs (fonts, sizes and layout decide what is body text), inline math marked, sentences split. Its own report is an earlier pass |
| `fetch_lt.py` | Downloads the public LibreTexts section pages of DeVoe, Ellgen and Fleming (about one request per second) into `cache/` |
| `phaseB.py` | The values of Table 1: medians over 1,000-word chunks, inline math sorted into symbols, expressions and equations, range check and Cliff's delta |
| `phaseB_results.txt`, `phaseB_table.json` | Its output, as used for Table 1 |

## Sources

The source texts are not in this repository. Put the PDFs in `sources/` under the names below and run
`python fetch_lt.py`, then `python phaseB.py` (Python 3.12, PyMuPDF).

| Book | Read from | File in `sources/` |
| --- | --- | --- |
| The book, version 2.1.1 (and version 1, earlier pass only) | Its English PDFs in the book's Zenodo record | `PhysicalChemistry_2.1.1_English.pdf`, `PhysicalChemistry_version1_English.pdf` |
| DeVoe, *Thermodynamics and Chemistry*, 2nd ed., version 10 (January 2020) | LibreTexts: `Physical_and_Theoretical_Chemistry_Textbook_Maps/DeVoes_Thermodynamics_and_Chemistry`. The PDF (https://www2.chem.umd.edu/thermobook/) is read only for comparison: its math fonts split formulas and encode "/" as "=" | `DeVoe_Thermodynamics_and_Chemistry_2e_v10.pdf` (SHA-256 `1b2e4849bd538bf282dab8470661a50d97ae8200ff51b87d120bf39dbaff0ecd`) |
| Snee, *Free Energy* | PDF, https://pchem.digital.uic.edu/ | `Snee_Free_Energy.pdf` (SHA-256 `b7449d241b27c0edc599b1816c6dd0ef255c656563c0600d622b07d2f811c5c5`) |
| Ellgen, *Thermodynamics and Chemical Equilibrium* | LibreTexts: `Physical_and_Theoretical_Chemistry_Textbook_Maps/Thermodynamics_and_Chemical_Equilibrium_(Ellgen)` | none |
| Fleming, *Physical Chemistry* and *Quantum Chemistry with Applications in Spectroscopy* | LibreTexts: `Physical_and_Theoretical_Chemistry_Textbook_Maps/Physical_Chemistry_(Fleming)` and `.../Quantum_Chemistry_with_Applications_in_Spectroscopy_(Fleming)` | none |

The LibreTexts pages were read on 2026-11-29 (https://chem.libretexts.org/Bookshelves/...); they may have changed
since. Ellgen and Fleming render math as images in their PDFs, and DeVoe's PDF math cannot be classified, so these
three are read from the web pages, where inline math is LaTeX. On the web, part of DeVoe's prose sits in lists and
boxes that the script does not read, which leaves 72 chunks of his text.

## Version 2 (2026-12-05)

Three fixes after an audit, all in `phaseA2.py` and `phaseB.py`:

- The book is read up to its back matter (the first top-level PDF bookmark titled "Data": data tables, solutions,
  image credits, index). The web sources already skip their exercise and summary pages.
- Cross-reference numbers (Eq. 2.3, Figures 1.5 and 1.6, Section 4.6, Table 2, Chapter 12) are not counted as
  numbers. LibreTexts `\ref{...}` becomes `#` instead of the digit 1.
- A text-font subscript between two math runs may be followed by a space, so a formula such as K_sp = 1.8 × 10^−10
  counts as one formula; before, PyMuPDF's space after the subscript split it in two.
