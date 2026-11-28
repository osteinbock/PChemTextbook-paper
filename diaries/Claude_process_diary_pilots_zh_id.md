Redacted copy: personal, account and planning details removed.

# Process diary: Chinese (simplified) and Indonesian pilots

New diary, started after the main work (English 2.1.1, German, Spanish and Spanish-comma editions, tag `v2.1.1`) was
complete. Entries are appended as things happen and never rewritten. Times US Eastern from `pilot/now_et.sh`.
Orchestrator: Claude Opus 5.5. Every agent runs on Opus 5.5 at high
effort. Ledger: `ledger/translations.jsonl`, runs `zh-pilot` and `id-pilot`; agent list `translations/pilots/agents.txt`.

## 2026-11-26T09:04 ET: OS starts the two pilots

- OS's plan for the day: a simplified Chinese and an Indonesian pilot of the Arrhenius section with the front matter
  and a PILOT mark; review of the
  paper draft. Weekly usage 61 % at the start.
- OS's decisions: "PILOT" as a watermark on the cover and on the small-print front-matter page; the same workflow as
  for German and Spanish ("an internet search and rule files etc."); native speakers will read both pilots next week,
  so no native input today; download of open Chinese fonts approved.
- OS asks that times be tracked for the paper: wall clock, agent totals, which agents and how many, token use.
  Each agent gets a ledger line (start and end from its transcript, tokens and API-equivalent cost from
  `pilot/ledger_line.py`); the orchestrator gets its own line; a summary table closes the diary.
- Scope per language: cover and whole front matter (about 3,660 English words), the Chapter 10 opener and Section
  10.4 with practice and solutions (about 4,750 words, three figures). 10.4 was also the German and Spanish pilot.
- Workflow, as for Spanish: norms research and term research with web search (evidence for every claim), a decider
  that writes the rule file, term base and string glossary, a blind verifier, a pipeline agent that adapts the Spanish
  overlay, translators, a combined language-and-fidelity checker and a build checker, a fixer, then build and gate.
  Planned: 20 agents, 10 per language. The pipelines start beside the research, because they need only placeholder
  strings until the deciders finish.
- Offered to move the pilots into a fresh session (cheaper orchestrator turns); OS answered with the tracking request
  instead, so they run here.

## 2026-11-26T09:06 ET: wave 1, six agents

- Shared brief `translations/pilots/BRIEF.md` (scope, the PILOT watermark, OS's decisions, rules). Started in parallel:
  ZH-N and ID-N (norms with web research), ZH-T and ID-T (terms for the front matter, the Chapter 10 opener, 10.4 and
  its figures, with evidence), ZH-P and ID-P (pipelines adapted from the Spanish one; ZH-P downloads Noto Serif SC and
  Noto Sans SC and first tests Chinese line breaking with PDF/UA-2 tagging, which decides the Chinese pilot).

## 2026-11-26T09:21 ET: a hold before translation

- OS wants to show the finished rule files to ChatGPT before the pilots are translated, as he did with the Spanish rule
  package (that review found the mixed "name once" column and the mechanical "locked" status). So the run stops after
  the deciders and blind verifiers; the translators start only after OS's go and any revision from the review. The
  pipelines keep running meanwhile, since they need no rule decisions.

## 2026-11-26T09:40 ET: research back for Chinese, decider started; Indonesian norms back

- ZH-N (26 min): no decimal decision is needed (GB 3101 and GB/T 15835 set a point and space grouping); ranges with ～,
  “ ” quotes, Song body and Hei headings, no Chinese italic. babel with a font fallback for the CJK characters passes
  PDF/UA-2 with /Lang zh-Hans; ctex is listed as currently incompatible with tagging and xeCJK as unsupported. Two
  issues for the pipeline, sent to ZH-P: quotation marks and dashes print from the Latin font, and the misconception
  box sets text in italic (Noto Sans SC for now; a Kai face would need another download approval).
- ID-N (27 min): the decimal comma per EYD V and PUPI; a point groups thousands in Indonesian, so digit groups use thin
  spaces. Field name Kimia Fisik; "kita" in the text and imperatives in exercises. babel-indonesian and its
  hyphenation patterns are installed; a tagged test passed PDF/UA-2. KBBI daring stops anonymous lookups after about
  three a day; no account is created, so KBBI claims are marked unchecked. Sent to ID-P.
- ZH-T (33 min): 281 term rows, 172 with strong evidence, from 31 free course files of 14 sources (about 170,000
  characters; one shared slide lineage counted once), GB 3102 scans, 270 CNTERM single lookups, 539 zh.wikipedia
  titles (some Taiwan forms even in zh-cn view, so Wikipedia alone is not mainland evidence). Hard choices: four
  spellings of Arrhenius (Latin most common in courses); 公式 against 方程; no noun for "Arrhenius plot"; 常数 or 常量
  (the standards themselves split); bar and atm are not Chinese legal units.
- ZH-D (decider) started with the Spanish package and the lessons of its ChatGPT review built in from the start.

## 2026-11-26T09:49 ET: Chinese pipeline ready (ZH-P, 42 min)

- Noto Serif SC 2.003 and Noto Sans SC 2.004 (OFL) downloaded to `tools/fonts/noto-cjk` (URLs and SHA-256 in
  `translations/zh/BUILD.md`); they fill in the Chinese characters behind the book's own fonts, so Latin text and math
  are unchanged. Smoke test: PDF/UA-2 PASS with /Lang zh-Hans (chosen over zh-CN because it names the script), MathML
  tags kept, 134 lines without a line starting with 。，、 or ending with （《“, LaTeXML fine.
- Pilot built with English fallbacks: veraPDF PASS, axe 0 violations in 88 runs, reflow 0 at 320 px, numbering 0
  differ; the PILOT watermark is an artifact on the cover and the small-print page, text behind it at least 6.07:1.
  The gate fails only on fallbacks and English left, as it must before translation.
- Found on the way, in the released German and Spanish 2.1.1 HTML: the shared post-processor runs before the edition
  sets its page language, so 13 contents lists per edition carry the screen-reader label "Contents: …" and a few
  data-table headers speak "m sub l" (German 5 pages, Spanish 27 hits). Checked in the built HTML; screen-reader-only
  words, listed in the known-issues drafts for a later version (commit above); the Chinese build runs its language
  step first.

## 2026-11-26T09:59 ET: Indonesian pipeline ready (ID-P, 53 min)

- Comma build (default) and point build both pass every check that does not need translated text: PDF/UA-2 with /Lang
  id, the PILOT watermark an artifact on the cover and the small-print page (text behind it at least 5.5:1), axe 0
  violations in 84 runs, reflow 0 at 320 px, 21 labels 0 differ; build 5–7 min, gate about 2 min. Numbers: 0,50; 8,3145;
  12 400 (thin-space groups only, since a point groups thousands in Indonesian); percent without a space.
- Fixed on the way: the 1997 Indonesian hyphenation patterns split "-kan" as "k-an" and break "ng" (corrections in
  `hyphenation_id.tex`, native reader to check); a watermark drawn in a `picture` lost its artifact tag. New check:
  a typed English thousands group ("12,400") would read as 12.4 in a comma build, so `numbers_id.py` fails on it
  (tested with a planted line; the English 10.4 has none). The Spanish comma check lacks this test; noted, not changed.
- Open for the decider: 40 interface words, the constants-page strings, the f/r subscripts, one look for both
  watermarks (Chinese gray, Indonesian gold so far).

## 2026-11-26T10:03 ET: Chinese rules done and zipped for OS's ChatGPT review; Indonesian terms back, decider started

- ZH-D (22 min): `style_zh.md` 0.1 with 59 rules (fidelity rule with Chinese-specific checks such as 只有…才 against
  只要…就 and the scope of a negation; a table of 倍 phrasings, where 增加两倍 reads as "triples"; rules a native speaker
  could overturn marked [native]); term base 313 rows plus 17 traps, 162 approved and verified, 86 approved, 65
  provisional; each constant takes its GB name, so 常数 and 常量 stand side by side as in the standards; 阿伦尼乌斯公式
  (classroom form) with 方程 named once; kJ mol⁻¹ with a space, because 10.4 types 54 units outside siunitx and a dot
  only in siunitx would mix forms; bar kept. PILOT sentence: 这是一份试译稿：只翻译了书前部分和正文中的一节，由 Claude
  智能体完成，尚未经母语为中文的读者审读。 Five decisions for OS, 20 questions for the native reader.
- A random sample of 40 locked rows (seed 20261126) went to a blind verifier (ZH-V), which does not see the evidence.
  OS asked (through the parent session) for the package as a ZIP for ChatGPT; built at 10:03 without waiting for the
  verifier: `translations/zh/checks/OpenPChem_zh_rules_for_review.zip` (not committed); the verifier's result is added
  when it finishes.
- ID-T (57 min): 253 rows (103 strong, 80 moderate, 70 weak by a scripted grade), 35 free documents from about 20
  universities (about 430,000 words), 214 PASTI queries, about 90 KBBI lookups until the daily limit, about 700
  id.wikipedia titles. Norm against classroom: kimia fisik / kimia fisika, tetapan / konstanta, orde satu / orde
  pertama, reaktan / pereaksi, suhu / temperatur. Traps: oksida nitrat (reads as nitrate), endoterm (in KBBI a
  warm-blooded animal), gas sempurna. ID-D (decider) started at 10:04, parallel in structure to the Chinese package.

## 2026-11-26T10:17 ET: Chinese blind check 0 of 40 wrong; ChatGPT's first review triaged; final ZIP

- ZH-V (about 20 min): 40 of 40 correct (95 % interval 0–8.8 %), from GB full texts on zh.wikisource and nine mainland
  course files; CNTERM could not be used (a JavaScript-only page). Three correct rows go to the native reader (玻尔兹曼 /
  玻耳兹曼, 常量 in GB 3102.6, 缔合 or 复合). The verifier itself notes that the sample is easy (no quantum or
  spectroscopy terms), so the 0 says little about the harder rows.
- ChatGPT's review of the two research files (pasted by OS through the parent session, saved as
  `translations/zh/checks/review_research_gpt.md`): eight points, triaged in `review_research_gpt_triage.md`. Accepted
  after source checks: GB/T status of the standards, the missing CY/T 154—2017 (English inside Chinese text), binding
  science distinctions (活化能 against 能垒 and 阈能, slow step against 速率控制步骤, provenance words), protected strings
  such as version numbers (the same defect as the Psi4 "1,11" in 2.1.1), typography at reading size. Documentation only:
  integer-only digit grouping is already set. A Chinese math-speech test goes to next week (no Mandarin voice here).
  One revision (style 0.2) after ChatGPT's comparison with the rule package.
- ZIP rebuilt with `verify_result.md` (eight files).

## 2026-11-26T10:23 ET: Indonesian rules done; blind check started; ZIP for review

- ID-D (20 min): `style_id.md` 0.1 with 59 rules numbered topic by topic like the Chinese file; term base 313 rows plus
  23 traps, 106 approved and verified, 102 approved, 105 provisional (77 for the native reader, 28 without any source).
  Fewer locked rows than Chinese (162): the free Indonesian corpus is thin for physical chemistry, and KBBI stopped
  answering after about 90 lookups. Norm against classroom: Kimia Fisik (kimia fisika named once), tetapan (the closest
  call, 11 source groups against 13, so the norm wins), orde satu, reaktan, suhu (classroom clearly prevails), laju
  rata-rata for molecular speed (the classroom kecepatan means velocity), faktor praeksponensial, grafik Arrhenius (the
  official alur also means a groove or a story plot). All 40 interface words filled; long descriptions checked by script
  for placeholders and typed digits. Recommends one watermark look for both pilots (the book's gold, text at least 5.5:1).
- Blind check ID-V on 40 random locked rows of 100 (seed 20261126) started. ZIP for OS's ChatGPT review built without
  waiting: `translations/id/checks/OpenPChem_id_rules_for_review.zip` (verify_result.md added later).

## 2026-11-26T10:42 ET: Indonesian blind check 0 of 40 wrong; final ZIP

- ID-V: 39 correct, 1 acceptable variant (the step should read "tahap reversibel"), 0 wrong (95 % interval 0–8.8 %);
  counting the variant and three native-reader notes as soft misses, 4 of 40. In all three notes (zat antara or
  intermediet, tetapan or konstanta, endotermik or endoterm) the chosen form matches PASTI and the UI and ITB lecturers,
  while students and id.wikipedia use the other. About 100 PASTI queries, four course PDFs; KBBI again at its limit.
  Easy sample, as in Chinese. Outside the sample: UI writes temperatur, not suhu.
- ZIP rebuilt with `verify_result.md`. Both packages are now with OS for the ChatGPT review; the translators wait.

## 2026-11-26T10:49 ET: ChatGPT's reviews of both rule packages; one revision per language started

- OS pasted ChatGPT's reviews (about 10:48; saved verbatim by the parent session as
  `translations/zh/checks/review_rules_gpt.md`, ZH-01 to ZH-10, and `translations/id/checks/review_rules_gpt.md`, IDR-01
  to IDR-11). Two spot checks by the parent session hold: R31 puts half-width parentheses around Latin text against R14's
  full-width 活化能（…）; "muatan elektron" listed as a true synonym of muatan elementer although e is positive.
- The six KBBI rows go to the native reader. OS's other
  Part A decisions are still open; the recommendations stand, marked provisional.
- ZH-R and ID-R (Opus) triage every item (and, for Chinese, the earlier research triage), check each claim at its
  source, and make one revision 0.2 per language, with a disposition table; priority before any translator prompt:
  ZH-01 to ZH-03, IDR-01 (kita or kami by who takes part) and IDR-02 (protected identifiers such as version numbers).
  They also correct the frame of the blind checks (157 of 162 and 100 of 106 locked rows were in the sampling frame).

## 2026-11-26T11:06 ET: Chinese rules 0.2 (ZH-R, 16 min)

- 19 items triaged (ZH-01 to ZH-10, the eight research points, the native-reader priorities): 13 fixed, 5 narrowed, 1
  rejected (bar, which is OS's open A5); table in `translations/zh/checks/review_rules_gpt_disposition.md`.
- P1: a standards table with identifier, edition and status (GB/T 3102.8-1993 stays the baseline; GB/T 3102.9-2026,
  in force 2028, recorded, not used; CY/T 154—2017 opened and added); full-width （） around everything inside a Chinese
  sentence, English terms included, which removes the clash between R31 and R14; "verified" now needs one of four named
  routes, so 13 rows lost the status (locked 162 → 149). The SAMR registry was unreachable (expired TLS certificate):
  the GB/T status rests on the reviewer's entries and two news reports.
- Blind-check frame: the five rows missed were section G, whose status cells carried their evidence in parentheses; both
  files now say so; the result stands.
- `strings_zh.py` follows the rules (unit products with a space, provisional A2; 第 10 章, 10.4 节; Chinese title order);
  smoke build passes except the expected fallback checks (54 → 48), prints 8.314462618, 12 345.67890 and keeps Psi4 1.11.
  Open: upright Han in HTML italics (R55) is a pipeline item for the build step.

## 2026-11-26T11:11 ET: Indonesian rules 0.2 (ID-R, about 25 min); both revisions committed

- 11 items: 9 fixed, 2 narrowed, 0 rejected (`translations/id/checks/review_rules_gpt_disposition.md`). P1: kami for the
  two authors in the front matter, kita for reasoning with the reader, Anda wherever the English addresses the reader
  (R10, R11); identifiers (versions, URLs, DOIs, licenses, labels) exempt from number localization (R1a). The value
  layer had the Psi4 defect itself, writing "1,11" for four version keys; fixed with a list of protected value keys.
- The true-synonym column held "muatan elektron" for the elementary charge (−e, not e) and four more wrong synonyms;
  moved. Four rows lost "verified" against the term base's own criterion, among them a misquoted lecturer phrase
  ("terhadap"; the notes write lawan and dengan): 314 rows, 102 locked. Blind-check frame restated (100 rows of sections
  A–F; section G's status cells carried evidence after the status); draw reproduced, verdicts unchanged.
- Build and gate after the changes: everything passes except the expected fallback and English-left checks. Open for OS:
  Part A items 1–4 (recommendations in use, provisional); A5 dropped, the six KBBI words are native-reader question B21.

## 2026-11-26T11:12 ET: OS's go for the translators

- OS: "update diary first. then start them". His Part A decisions are still open (Chinese 1–5, Indonesian 1–4): the
  translators work with the recommendations, marked provisional, so a later answer changes the text by search and
  replace or a short fixer pass.
- Four translators (Opus, high effort), one per language and part: 10.4 with the Chapter 10 opener, practice,
  solutions and figure strings; the cover and the whole front matter with the constants page. Model: the Spanish
  translator role `translations/es/agents/translator_es.md` with each language's rule package 0.2.
- Time to here: 09:04 to 11:12, research, rules (0.1), two external reviews and the revision 0.2, plus both pipelines;
  14 agents.

## 2026-11-26T11:41 ET: Indonesian front matter translated (ID-T2, 31 min)

- About 2,640 English words (front matter 2,350, constants page 240, cover 50); nothing of it is an English fallback now.
  Gate in the comma build: everything passes (PDF/UA-2, PILOT mark and contrast, axe 0, reflow, numbers, labels, English
  left 0) except 30 fallbacks, all interface strings of `strings_id.py` outside its brief (21 feature names, build-title
  words, item letters, index headings): the glossary has them, the fixer wires them. The cover's subtitle ran off the
  right edge; now two lines.
- Doubts for the checkers and OS: no sentence about the edition's paths in "Mengubah Buku Ini" (German and Spanish added
  one); the constants table groups decimals after the comma, which R16 does not want.

## 2026-11-26T11:45 ET: Chinese 10.4 translated (ZH-T1, 32 min); a pipeline filename bug fixed

- 4,748 English words became 6,073 Han characters (1.28 per English word; the style file had guessed 1.5–1.8).
  32 minutes including about 7 minutes waiting for the other translator's build lock. Gate: PDF/UA-2, PILOT mark,
  line check (783 lines, 0 bad), axe 0, reflow, numbers, digit groups and labels pass; fails on 25 empty interface
  strings (box names in `strings_zh.py`, which the glossary defines but nobody has wired) and on a pipeline bug.
- The bug: the Chinese figure runner still wrote `<section>_es.tex` (copied from Spanish) while the wrapper reads
  `_zh.tex`, so the Chinese alt texts and long descriptions never reached the build (the PDF printed "seven" and "four"
  inside Chinese sentences). One-line fix by the orchestrator in `compute/run_zh.py`. The Indonesian runner is clean.
- The translator's own fixes after the first build: temperature ranges kept on one line, break points after 、 in a long
  list of energies. Doubts first for the native reader: the 倍 sentences, the relation of activation energy to the barrier
  height (every "roughly" kept), one added sentence explaining the f and r subscripts, pinyin index keys.

## 2026-11-26T11:46 ET: Indonesian 10.4 translated (ID-T1, 34 min); wiring steps; Indonesian checker started

- ID-T1: 4,748 English words (wc) became 4,481 Indonesian words. Gate: 0 fallbacks from its own files, decimal commas
  and Indonesian labels in every figure, axe 0 in 88 runs; fails only on the 30 unwired interface words. Wrong
  hyphenation seen: eksp-resi, meng-alikan, kemiri-nganlah, Arr-henius. Doubts for the native reader: the opening of
  the misconception, two "by a factor" phrasings the table does not cover, the made-explicit "one measurement per
  canister".
- The deciders defined every interface word in the glossaries, but nobody had the task of copying them into
  `strings_zh.py` and `strings_id.py` (the pipelines had left TODOs, the translators' briefs excluded those files): a
  gap in my briefs. Two short wiring agents (ZH-W, ID-W) now copy them, fix the hyphenation, keep Han upright in HTML
  italics (R55), and gate again. ID-K (language and fidelity checker) reads the Indonesian sources meanwhile.

## 2026-11-26T11:59 ET: Indonesian language and fidelity check (ID-K): 14 flags, 0 errors

- 7 should-fix, 7 suggestions. 10.4 with the opener 9 flags, about 1.8 per 1,000 English words (1.9 on the Spanish
  basis, against Spanish 3.4 and German 10.0 for the same section); front matter 5, about 1.6. No number, sign,
  condition or distinction changed; kita, kami and Anda right. Worst: a long description in which the top of the
  barrier becomes the activation energy; a "hanya" placed so that "valid only for" can read "merely a guide" (the same
  slip the Spanish checker found with "solo"); a clause that can attach to the wrong noun. The checker notes that it is
  not native: the native read remains the fluency test.

## 2026-11-26T12:06 ET: Chinese gate passes after wiring (ZH-W); Chinese checkers started

- ZH-W: 25 interface strings copied from the glossary; Han runs inside italics wrapped as upright Hei in HTML (R55); the
  opener labels the HTML binding hard-coded in English replaced. GATE PASSED (zh_10_04): 0 fallbacks, 0 English left,
  PDF/UA-2, PILOT mark, 792 lines 0 bad, axe 0, reflow 0, numbers and labels clean. The Chinese alt texts and long
  descriptions are in the HTML; the PDF prints 七个标称温度 and 四倍 where it printed "seven" and "four". Left for the
  checkers: an ASCII colon in box titles (R35 wants ：), English tooltips "In …", one English interface word.
- ZH-K (language and fidelity) and ZH-B (build and accessibility, by eye at reading size) started in parallel.

## 2026-11-26T12:15 ET: Chinese front matter translated (ZH-T2, 62 min)

- 2,564 English words of prose (3,659 with markup) became 3,776 Han characters plus about 400 on the constants page; a
  constants generator that runs the English one unchanged and types no number. GATE PASSED (zh_fm), cover included.
  Slowest of the four translators: three full builds, the constants generator, and waits for the shared build lock.
- The fixers apply OS's decision 4 of 2026-11-24 (say where the translation's files live) the same way
  in both pilots.
- Pipeline defects it saw: Latin words hyphenated inside Chinese text (Ope-nAI, ver-aPDF), the PILOT sentence twice on the
  HTML start page, a gap under the cover title. For the build checker and fixer.

## 2026-11-26T12:19 ET: Indonesian gates pass after wiring (ID-W); build checker started

- ID-W: 30 interface words from the glossary, plus the HTML interface table (190 English words the gate then found);
  eleven wrong hyphenation breaks corrected by EYD V syllable rules, no breaks in Arrhenius and GitHub; the constants table
  now groups the integer part only (R16; the English wrapper groups decimals), so 9,192631770. Both gates pass, comma and
  point: 0 fallbacks, 0 English left, PDF/UA-2, axe 0, reflow 0, numbers and labels.
- ID-B (build and accessibility, by eye) started.

## 2026-11-26T12:19 ET: Chinese language and fidelity check (ZH-K): 17 flags, 0 errors

- 5 should-fix, 12 suggestions (4 fidelity, 1 term, 11 fluency, 1 completeness). Opener and 10.4: 13 flags, 2.5 per
  1,000 English words (2.7 on the Spanish basis; German 10.0, Spanish 3.4, Indonesian 1.9); front matter 4 (1.3). All
  twelve 倍 sentences say "to n times", not "by n times"; the 只有…才 and negation scopes are right. Worst: 甲烷分子的
  去除速率 can be read as the total removal rate where the English compares the rate per molecule (the factor 5.3 holds
  only for that reading); 这一两温度形式 is first parsed as "this one or two"; an alt text whose range would be spoken as
  symbols. Five items for OS, among them a font-license line to correct
  on the small-print page.

## 2026-11-26T12:19 ET: Chinese build check (ZH-B): 10 flags, one that the gate cannot see; fixer started

- B1 (high): the Chinese labels of Figures 10.7 and 10.9 sit in the PDF in a font format that does not match the font
  file; Poppler draws them, MuPDF (SumatraPDF, many Android readers) shows nothing or stray glyphs. veraPDF passes it,
  so the gate cannot catch it: found only by looking at the pages in a second renderer. Fix: a TrueType Noto Sans SC for
  the figure labels (covered by OS's approval of Chinese font downloads).
- Others: ASCII colons in box titles and captions (R35), wide gaps between characters near long formulas, 1 em indent
  where R57 wants 2 em, 。 at a line start after a formula in HTML (6 of 99 places at 320 px), 350 English tooltips,
  Latin hyphenation inside Chinese text; body leading offered to OS as a proposal. Clean: /Lang zh-Hans with en-US spans,
  Chinese alt text on every figure, MathML, both PILOT marks artifacts (contrast at least 6.07:1), no print line-break
  violations, upright Han in HTML italics, no horizontal scrolling at 320 px.
- ZH-F (fixer) started with both checkers' 27 flags.

## 2026-11-26T12:35 ET: Indonesian build check (ID-B): pass with 5 minor flags; fixer started

- All 19 pages and the cover read at 150 dpi: no wrong hyphenation in about 160 line-end breaks, decimal commas
  throughout, identifiers intact, no overfull boxes, watermark contrast at least 5.5:1; PDF structure: /Lang id, 28 en-US
  spans (equal to the 28 `\en{}` in the sources), Indonesian alt on all 4 figures, MathML on 868 formulas.
- Flags: the HTML groups four-digit numbers (a macro the HTML binding does not expand where Spanish writes a literal 5);
  an aria-label "298 , 15 K" (the German and Spanish HTML have the same split); the PILOT mark shows through in forced
  colors; the cover PDF's title; the XMP title split at the comma (inherited from Spanish).
- ID-F (fixer) started with 19 flags, OS's decision 4 brought in line with the other editions, and a MuPDF render of
  the figure pages (the Chinese lesson).

## 2026-11-26T12:58 ET: Indonesian pilot fixed and gated (ID-F, 23 min)

- All 14 language flags applied, none rejected; the five build flags fixed (literal 5 for the HTML digit groups plus a new
  HTML digit-group gate step, which found 26 before and 0 after; "298,15 K" in aria-labels; the mark hidden in forced
  colors; the cover's title; one XMP title). OS's decision 4 now as in the other editions. "Matematika" in mixed
  case, as the English prints "Math". Comma and point builds: GATE PASSED, 0 overfull boxes; figure pages drawn by both
  Poppler and MuPDF.
- The XMP title split is not only Indonesian: the English 2.1.1 release PDF carries dc:title as two entries, "Physical
  Chemistry: A living" and "adaptable textbook" (checked); the document-information title is whole. Added to the
  known-issues drafts of all three editions.

## 2026-11-26T13:01 ET: OS: the split XMP title stays a known issue for 2.1.1

- OS (through the parent session, verbatim "Known issue"): no rebuild of the release PDFs; tag v2.1.1 stays. The fix for
  the next version: the English template `book/book_print.tex` gets `pdftitle={{…}}`, and the German, Spanish and Chinese
  wrapper generators, which copy that line with a regex that expects single braces, are changed with it (the Indonesian
  generator already writes double braces). Held until the Chinese fixer's rebuild is done, because the Chinese generator
  reads the English template during its build.

## 2026-11-26T13:10 ET: both pilots done, gated and saved; times, agents and tokens

- Chinese fixer ZH-F (42 min): 16 of 17 language flags applied (one rejected with a reason: 和 next to 与……之差 would
  pull 反应进度 into the difference); B1 fixed with a TrueType Noto Sans SC (google/fonts, static Regular and Bold made
  from the variable font, whose default weight is Thin), so Figures 10.7 and 10.9 now draw every label in MuPDF and
  Poppler; full-width colons, 2 em indents, Chinese tooltips; no hyphenation of Latin words inside Chinese text, so the
  translator's `\mbox` workarounds are gone. Partly fixed: loose lines 28 → 21. Leading left to OS as a proposal.
- The PDF-title fix for the next version is in: `book/book_print.tex` writes `pdftitle={{…}}`, and the German, Spanish,
  Chinese and Indonesian wrapper generators expect and write double braces (tested on the template: one substitution each).
  Both pilots rebuilt with it: GATE PASSED (zh_10_04, 18 pages; id_pilot, 19 pages), each XMP title one entry now.
- Saved read-only in `releases/pilots/`: `OpenPChem_zh_pilot_10.4_2026-11-26.pdf`, `OpenPChem_id_pilot_10.4_2026-11-26.pdf`
  and the two covers. HTML: `translations/zh/build/html_zh_10_04/` and `translations/id/build_comma/html_id_pilot/`.
- **Time and cost** (`translations/pilots/summary.md`, from 24 ledger lines plus the orchestrator's):

  | | Chinese | Indonesian | Both |
  | --- | --: | --: | --: |
  | Agents | 12 | 12 | 24 |
  | Wall clock, first agent to last | 09:06–13:02 | 09:06–12:58 | 09:04–13:10 with orchestration |
  | Agent minutes | 336 | 342 | 678 (11.3 h) |
  | Tokens | 276 M | 298 M | 574 M agents, 38 M orchestrator |
  | API-equivalent cost | $98.29 | $100.49 | $210.01 with the orchestrator ($11.23) |

  By role: pipelines $37 (the most tokens, 127 M: each built and gated many times), translators $43 (4 agents), term
  research $23, fixers $17, revisers $16, norms $15, deciders $13, build checkers $12, checkers $12, wiring $7,
  verifiers $5. About two thirds of the wall clock went to research, rules and the review loop (09:06–11:12), one third to
  translation, checks and fixes (11:13–13:02). The hold for OS's ChatGPT reviews cost about 30 min (10:17–10:49).
- Flags per 1,000 English words for 10.4 (Spanish basis): German 10.0, Spanish 3.4, Indonesian 1.9, Chinese 2.7; 0 errors
  in both new languages. The build checkers found what no gate saw: unreadable Chinese figure labels in MuPDF, grouped
  four-digit numbers in the Indonesian HTML, and the split XMP title that also sits in the English 2.1.1 release.
- Weekly usage 61 % at 09:04, 68 % at 13:10 (7 points, against the 6–10 estimated in the morning).
- Waiting for the native readers next week: questions in `translations/zh/checks/questions_zh.md` and
  `translations/id/checks/questions_id.md` (Part B), the translators' notes, and OS's open Part A decisions.

## 2026-11-26T13:45 ET: ChatGPT reviews of the built pilots; one more fix pass (OS: "yes do that")

- OS had ChatGPT read both built pilots; the reviews are copied verbatim to `translations/zh/checks/review_pilot_gpt.md`
  (ZH-01 to ZH-17) and `translations/id/checks/review_pilot_gpt.md`. OS approved one short fix pass, plus a change of
  his own: the Indonesian cover title on one line, KIMIA FISIK, as the Spanish and Chinese covers set theirs.
- ZH-F2: the split decimals in the Chinese PDF's MathML structure tree (224 by ChatGPT's count, `<mn>286</mn><mo>.</mo>
  <mn>0</mn>`; Indonesian 0), checked also, read-only, in the English and Spanish 2.1.1 releases; the spill onto p. 17, a
  lone character at a column top, loose formula lines by local means only; the cover PDF title 物理化学：封面（试译版）.
  ID-F2: a stray comma, a heading split across columns, the cover title, a split-decimal check. About 15 wording
  suggestions per language go to the native readers' question files, not into the text.
- Items in the shared English source go to a new list, `work/v22/candidates_english.md` (seven items: the relative
  uncertainty of a negative constant, which is OS's own wording and needs his OK, also added to the three known-issues
  drafts; grouping of 1/(286.0 K); P10.25(b) 9.07 against 9.08 from rounded intermediates; "within 1.2" for 1.246; the
  slope/energy apposition; the NO + O2 minimum; the XMP title).

## 2026-11-26T14:21 ET: second fix pass done; a MathML defect in every decimal-point PDF, English 2.1.1 included

- ZH-F2 (31 min): the split decimals in the Chinese PDF's MathML are not a Chinese setting: luamml 0.9.3 always treats
  "." as an operator, so every decimal point gives `<mn>286</mn><mo>.</mo><mn>0</mn>`, while decimal commas are tagged
  whole (which is why ChatGPT saw none in the Indonesian comma build; its point build splits 225). A small Lua filter,
  `zh_mathml_decimal.lua`, joins them: Chinese 224 → 0, and a structure-tree checker counts them. Read-only on the
  releases: English 2.1.1 16,188 split, 0 whole (recounted by the orchestrator with the same checker), Spanish 2.1.1
  16,186. Print and HTML are unaffected; added to the English and Spanish known-issues drafts and the 2.2 list (the
  filter has no Chinese in it and can load unchanged).
- Layout: the solutions now end on p. 17 (two `\enlargethispage`), the lone character at a column top is gone, two
  practice items set as displays; 16 loose lines remain, each listed with why. Cover PDF title 物理化学：封面（试译版）.
  ID-F2 (19 min): the comma after "sekaligus", one box for "Pengetahuan Prasyarat", cover title KIMIA FISIK on one line;
  the Indonesian point build keeps its 225 split decimals (copying the filter is left for the next pass).
- Wording suggestions (Chinese 8, Indonesian 9) are native-reader questions, not applied. The `.gitignore` of the
  Chinese pilot had hidden three of its Lua files from commit c46b6f7e; now fixed and committed.
- Both gates pass; `releases/pilots/` replaced (Chinese 17 pages, Indonesian 19). Cost of the pass: $10.71 and $4.10.

## 2026-11-26T14:23 ET: OS: the split MathML decimals stay a known issue for 2.1.1

- OS (through the parent session, verbatim "Known issue"): no rebuild of the English and Spanish 2.1.1 PDFs; the local
  tag v2.1.1 stays. The fix, the Chinese pilot's MathML decimal filter, is candidate 8 for 2.2.

## 2026-11-26T14:33 ET: one small Chinese pass (OS: "Yes, small pass"); Indonesian untouched

- OS decided Chinese Part A item 2: the half-high dot in unit products (cm³·molecule⁻¹·s⁻¹, kJ·mol⁻¹), through the one
  switch for siunitx and the hand-typed units. He saw wide gaps around the numbers in "它是由 195 K 到 420 K 之间…": the
  stretch moves from the Han–Latin space to the glue between Chinese characters, in the build, not line by line. That
  sentence becomes a range, 它由 195～420 K 的测量值拟合得到 (values through `\val`). One agent, ZH-F3.
- A free Perplexity read of the Chinese pilot (pasted by OS): seven wording points go to the native-reader questions;
  two of its claims were false (raw LaTeX in the text layer: none; "(P10.28)": the English reference). One English point
  to the 2.2 list, item 9: "by about 9 %" is a linear-sum bound, so "by up to about 9 %".

## 2026-11-26T15:20 ET: small Chinese pass done (ZH-F3, 47 min)

- R18's "one switch covers both" was not true: the unit-product switch reached only siunitx. Now it also reaches the units
  typed by hand in math (the build compiles a generated copy; `src/` keeps the thin space), the figure labels, the data
  tables and the HTML MathML; 0 space-joined units in the PDF text layer. The dot is set close (kJ·mol⁻¹): with siunitx's
  spaced dot one formula became 331 px wide and failed the reflow test, so it is also split before its "=".
- Line stretch: the Han–Latin space now stretches 0.1 em instead of 0.4 em; wide gaps around numbers (over 0.5 em) 246 → 52.
  The loose-line count by the old measure rose 16 → 32, as intended: the stretch now sits between the characters.
  Line 320 and the Fig. 10.9 caption print 195～420 K through a siunitx range.
- GATE PASSED (17 pages, axe 0, reflow 0, 0 fallbacks, MathML decimals 0 split); the Chinese pilot PDF in
  `releases/pilots/` replaced; the cover is pixel-identical and stays. Questions: A2 marked decided.
