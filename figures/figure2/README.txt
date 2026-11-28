OpenPChem figure: ordered translation feedback and verified pagination

The saved checkpoint before the recent feedback-line edits is preserved at:
review-workspace/output/OpenPChem_Figure_Saved_Spacious_2026-11-26
Its complete ZIP is alongside that directory. CHECKPOINT_MANIFEST.json records
SHA-256 hashes of every saved source and visual artifact. This working draft
is separate from that checkpoint. The older Saved_FutureArrows, Saved_Dayline
and Saved_Good checkpoints are also retained at their original locations.

LAYOUT
250 x 120 mm. B's diagram is 2.5 mm lower; its day labels retain the panel B
baseline. The three language continuations extend to the shared x = 248 mm
future edge. C retains its 8 mm vertical offset. Its input column and bus
are 3 mm farther right, and Textbook + website now finishes the horizontal
main flow. All red revision returns in C, including the upper human-review
return, use the same dotted style.
This revision redistributes B's existing width: v2, v2.1 and v2.1.1 are at
x = 136, 182 and 230 mm, with 30 and 29 mm gaps around v2.1. German and Spanish
share x = 222 mm and equal 32 mm box widths. Future arrows are short stubs:
8 mm for English and 10 mm for German and Spanish. Both pilots share x = 162
mm; the Spanish pilot has a simple L-return to 2.1 and leaves more room under
that release. Spectr., Quantum and Kinetics labels in A move 1.8 mm outward.
C retains its selected layout. Only the long horizontal review-feedback
stretch is 2 mm higher; its endpoints and every box remain at their original
positions. The Spanish feedback label in B is Review.
The two right-hand Review labels in B are 1.2 mm closer to their arrow strokes:
the upper label moves down and the lower label moves right. No other drawing
coordinates change in this revision.
Arial throughout, bold A/B/C.
The established seven source boxes, checker roles, lower editor return paths,
smaller radial inner labels are retained. All five ring labels use the native
CircularLabel macro: each Arial character is measured and placed individually
at its own exact circular tangent. The cap-height centreline follows the band
midpoint. Semester 1 alone has an optical adjustment: its text arc uses a
20 mm midline radius shifted 4.3 mm outward along the segment bisector. Its
centre position, 9 pt font and spacing stay fixed, but its bend is slightly
stronger. All other curved labels are unchanged. This affects typography only;
the part and semester boundaries still use the same verified page counts.
The human/AI review label remains Human & ChatGPT Review.

SELECTIVE CHANGES
A uses verified page counts, replacing the provisional estimates.
B keeps English on the main line through v2.1.1; the English label is removed.
Day 2-5, 11-12, 13-14 and 15 align with the B panel-label baseline. Only the
first range has a Day prefix; the planning number is omitted. German branches from v2 and
the Spanish pilot from the pre-2.1 interval, and the full Spanish run from 2.1.
The point/comma outputs share one Spanish node; only point-review feedback
returns from that node into 2.1.1. Review links feed
a following revision. The German return uses one rounded orthogonal route;
the Spanish pilot uses a short L-return into 2.1; Review returns vertically into 2.1.1.
Red returns show translation findings informing English.
English, German and Spanish each have a rightward continuation arrow ending
at the same x position, 248 mm. These indicate future development. The canvas
is wider to provide room for C's output on the main flow. German and Spanish
share the node centre at x = 222 mm. The Spanish
return reads Review. The current palette is retained for discussion.
C adds one Gate box. It remains a schematic of initial v1 authoring; the later
chapter-lead organization is explained in the caption. Extra reviewer names,
fully expanded translation pipelines and exhaustive update arrows are omitted.
F is defined as Foundations in the caption rather than crowded into its slice.

BUILD
  xelatex -interaction=nonstopmode -halt-on-error -no-shell-escape openpchem_figure.tex
  python check_and_export.py
Requires Arial, XeLaTeX, standalone, fontspec, TikZ; exports need PyMuPDF/Pillow.

SOURCE BUNDLE
openpchem_figure.tex / openpchem_figure.tikz   Native editable drawing.
page_counts.tex / page_counts.csv            Verified counts and angular spans.
README.txt                                   Scope, chronology and provenance.
check_and_export.py / validation.json        Validation and visual export data.

VERIFIED PAGINATION
English 2.1.1: releases/OpenPChem_v2.1.1_2026-11-25.pdf, 649 PDF pages.
SHA-256 d34df0c3dad4e9aef9a6e27d6e25f534b4fb8fb20e4a289c00fb154f80e85318
The source PDF was opened read-only and its page count and bookmarks checked.
The supplied page table and the bookmarks agree; all block starts match v2.1.

Foundations             14-27     14
Thermodynamics          28-197   170
Kinetics               198-254    57
Quantum mechanics      256-409   154
Spectroscopy           410-477    68
Statistical mechanics  478-524    47
Data                   525-555    31
Solutions              556-639    84
Other                    1-13, 255, 640-649    24

Other = front matter 12 + semester dividers 2 + image credits 2 + index 8.
Semester 1 = 241, Semester 2 = 269, teaching total = 510, support total = 139.
The validator checks that the ranges cover every page 1-649 exactly once.
Angles use pages / 649 * 360 at every level. The upper arc repeats categories
for labels and does not add pages. The word F remains the short Foundations
label; the full name is supplied in the caption. Outlines are planning sources,
not the basis used to count the finished PDF.

CHRONOLOGY AND SCOPE
Day 1 = Nov 11. Initial writing ran Nov 11-15; the quota interval until Nov 21
was about six days. v2 was produced Nov 21-22; 2.1 Nov 23-24; 2.1.1 Nov 25.
German: pilot Nov 22 morning; full run Nov 22-23; 2.1 updates thereafter.
Spanish: pilot Nov 23-24 before 2.1 was finished; its English findings fed 2.1.
The full 2.1 translation ran overnight Nov 24-25. There is one translation with
two decimal-marker outputs. The feedback into 2.1.1 came from review of the
point edition only. The main English line is not a translation branch.
The Spanish pilot's five English fixes fed 2.1; later Spanish-review findings
fed 2.1.1. German reading also informed English fixes. Returns represent these
routes; the diagram is not an exhaustive commit graph.

C intentionally shows the v1 authoring chain. The v2 diary describes chapter
leads, independent checkers and a sandbox gate. The 2.1.1 lead brief has the
same lead/check/fix/gate organization. The caption states that evolution; the
new Gate box makes the automated control explicit without a second full chain.
The shared gate criteria include PDF/UA-2, axe, 320 px reflow and regression
for later revision work.

REFERENCE FILES (READ ONLY)
OpenPChemTextbook2026/process_diary.md
OpenPChemTextbook2026/process_diary_v2.md
OpenPChemTextbook2026/translations/process_diary_translations.md
OpenPChemTextbook2026/work/v2/README.md
OpenPChemTextbook2026/work/v211/lead.md and plan.md
OpenPChemTextbook2026/CLAUDE.md and spec/
Both authorized reference folders remain read-only. No build imports or writes
to them. All new artifacts are confined to this workspace output directory.
