# PChemTextbook-paper: supporting files

Supporting files for the paper *Democratizing scientific textbooks: An agentic-AI workflow for rapid production and
evaluation* by Oliver Steinbock (Florida State University). The paper reports how Claude agents (Anthropic) wrote,
checked and translated an open physical chemistry textbook under one human editor, and how ChatGPT agents (OpenAI)
reviewed and evaluated it.

The book itself, with its sources, rule files, data registry, compute scripts, working records and ledger, is in its
own repository: https://github.com/osteinbock/PChemTextbook. This repository holds the records of the process around
it: diaries, reviews, the evaluation, the text metrics, the similarity screening, the paper's figures and the pilot
translations.

## Where to find what the paper reports

| The paper reports | Files |
| --- | --- |
| How versions 1 and 2 were planned, written and revised; decisions and pauses | `diaries/Claude_process_diary_v1.md`, `diaries/Claude_process_diary_v2.md` |
| The German and Spanish translations and the Chinese and Indonesian pilots | `diaries/Claude_process_diary_translations.md`, `diaries/Claude_process_diary_pilots_zh_id.md` |
| The rule files, data registry, compute scripts, agent roles and prompts | Book repository: `spec/`, `book/registry/`, `book/compute/`, `agents/`, `work/` |
| The 16 planted errors and the checkers that found them | Book repository: `process_diary.md` and the seeded copies in `work/ch02/02-01/` to `work/ch02/02-03/` |
| Runs, agent time, tokens and API-equivalent cost of the Claude work | Book repository: `ledger/` and `tools/project_totals.py` |
| The ChatGPT reviews: sessions, worker hours, tokens and findings | `diaries/GPT_Review_Diary.txt`; the version 1 baseline time accounting in `reviews/GPT_Review_Time_Accounting.md` and `.json` |
| The ChatGPT review of version 1 and Claude's point-by-point reply | `reviews/GPT_Review_of_v1_for_Claude.md`, `reviews/Claude_reply_letter_v2.md` |
| The reviews of the translations, the pilots and the HTML accessibility | `reviews/GPT_German_Language_Audit_*.md`, `reviews/OpenPChem_*.md`; the German audit's methodology is in the book repository under `translations/de/checks/codex_audit_2026-11-23/` |
| The editor-in-chief's own reviews of the English and German editions | `reviews/HumanReview_112126.txt`, `reviews/GermanEdition_HumanReview_112326.txt` |
| The similarity screening of selected version 1 passages | `similarity_screening/PChem_V1_Combined_Similarity_Reports.pdf` |
| The automated quality assessment (Figure 3) | `evaluation/GPT_evaluation_archive_2026-11-28.zip`; open `START_HERE.md` inside. The archive's `textbook_comparison_pilot/publication_si/figure_bundle/figure3/` draws a 184-point variant that includes the eight Fleming assessments; the paper's Figure 3 (176 points) is made by `figures/figure3/` |
| The six errors found by that assessment | Book repository: `KNOWN_ISSUES.md` and issues #1 to #6 |
| Text metrics of the book and four open textbooks (Table 1) | `text_metrics/`; open `README.md` inside |
| Figures 1 to 3 | `figures/figure1/`, `figures/figure2/` (TikZ source), `figures/figure3/` (data and plotting script) |
| The Chinese and Indonesian pilot translations | `pilot_translations/`: `Chinese_pilot_1.pdf` and `Indonesian_pilot_1.pdf` (first pass, November 26, 2026), `Chinese_pilot_2.pdf` and `Indonesian_pilot_2.pdf` (second pass, December 1, 2026) and one cover for each language. The diaries and reviews cite the first-pass files by their earlier names, `OpenPChem_zh_pilot_10.4_2026-11-26.pdf` and `OpenPChem_id_pilot_10.4_2026-11-26.pdf`. The rule files and term bases are in the book repository under `translations/zh/` and `translations/id/` |
| The second Chinese pass, a register rewrite after two native-speaking chemists read the first | `pilot_translations/Chinese_pilot_2.pdf` (the cover is unchanged); plan, rules 0.3, fidelity check and blind translation-detection test in the book repository under `translations/zh/checks/rerun2/` |
| The second Indonesian pass, a register rewrite after a native-speaking chemist read the first | `pilot_translations/Indonesian_pilot_2.pdf` (the cover is unchanged); plan, rules 0.3 and fidelity check in the book repository under `translations/id/checks/rerun2/` |

The diaries, reviews and reply letter are redacted copies, with personal, account and planning details removed; each
redacted file says so in its first line. Commit hashes cited in the diaries refer to the book's earlier
working history, which is available to editors and reviewers on request.

The evaluation archive reproduces the saved analyses and figures without new model calls. It holds the scoring
prompt, the assignment packets, every accepted review and the analysis scripts, but not the source books and articles
that were scored, which are cited by version and page.

## License

Documents, figures and data: Creative Commons Attribution 4.0 International (CC BY 4.0), in `LICENSE-content.md`.
Scripts: MIT License, in `LICENSE`. The iThenticate reports and short quotations of other works keep their own terms;
see `LICENSE-content.md`.
