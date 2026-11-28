Redacted copy: personal, account and planning details removed.

# Process diary, translations

Started 2026-11-22T09:02:40 ET. Translations of the open physical chemistry textbook (version 2 as source), kept apart from
`process_diary_v2.md` so the paper can report them separately. Same rules: dated entries, appended as things happen,
never rewritten; clock times from `sh pilot/now_et.sh`.

## 2026-11-22T09:02:40 ET: the editor-in-chief's decisions for a German pilot

- OS asked to explore a German translation of one section, with a German rule file (decimal comma, terms to lock,
  house style), and suggested Section 10.4. The orchestrator recommended 10.4: about 3,200 words and three figures
  (two matplotlib plots with axis numbers, one TikZ energy profile), dense in decimals and units.
- Register (OS): "wir and sie it is (not du)": "wir" in the running text as in English; "Sie" in practice items,
  challenges and Your turn ("Berechnen Sie …"); never "du".
- OS: a separate diary for translations ("you decide"): this file.
- The pilot runs in its own fresh session (the version 2 orchestrator's context had grown large and costly); the
  English v2 source may still receive a few fixes from the cross-chapter readers, so the pilot records the commit it
  translated from.

## 2026-11-22T09:05 ET: German pilot started

- Source: commit da30ab0 (`book/src/ch10_04.tex` last changed in b7ad25a, 2026-11-22 07:42). 3,184 words in the
  section, 526 in the practice items, 893 in the solutions (wc, LaTeX included).
- Read CLAUDE.md, the five rule files, this diary and `work/v2/README.md` ("Translations"). Surveyed the build:
  `opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml` and `postprocess_html.py` hard-code the English
  names (Derivation, Example, Key idea, Why it matters, Practice and challenges, Section, Chapter, Long description,
  Method/Answer/Your turn matched by text); `ch10_04.py` writes alt texts and long descriptions as English f-strings
  and draws English figure labels; one value is a word (`s104-b-nT` = "seven"). Plan: a German overlay
  (`opchem-de.sty`, German HTML wrapper and a post-pass) that loads the English files unchanged and replaces the
  strings; a German figure script that runs the English script in-process with its output redirected, so every
  number is the English script's own.

## 2026-11-22T09:07:52 ET: step 1, German rule file and term base (drafts for OS)

- `translations/de/spec/stil_de.md`: what carries over unchanged (numbers only through `\val`, notation, anatomy,
  voice, no citations, no commercial wording), and what replaces the US mechanics: decimal comma, thin-space groups
  from five digits (four-digit numbers ungrouped, as in English), siunitx `locale=DE`, „…" quotes as Unicode in
  the source (babel shorthands would not reach LaTeXML), wir/Sie, German IUPAC names, hyphenation, the box names,
  and the German commercial texts to avoid (Atkins German editions, Wedler/Freund, Engel/Reid).
- `translations/de/spec/termbase_de.md`: core vocabulary and the 10.4 terms locked; 13 open choices in the rule
  file (D1–D13) and 5 in the term base (T1–T5) for OS. The ones that change the most text: D11 (Ü/V labels versus
  keeping P/C) and T5 (Edukte versus Reaktanten).

## 2026-11-22T09:21:48 ET: OS on the first German figures: "Edukte" is old-fashioned, "Flasche" for canister is odd

- OS saw the German figures and asked for "Reaktant (oder Ausgangsstoff)" instead of "Edukt", and questioned
  canister → Flasche (suggesting Gefäß). The registry says only that the methane came from "two gas canisters", so
  the neutral word is **Behälter** (Gefäß reads like glassware). Both applied everywhere (text, figure labels, alt
  texts, long descriptions, CSV headings, TikZ), T5 closed as Reaktanten.
- Rule added as `stil_de.md` §3a: current university German over older textbook vocabulary; name objects by
  function, not by literal translation; word values carry grammar ("vier Mal", not "vier-mal"); the adjustments
  reach every string, including the script-generated ones. Lesson for the process: my own choice of "Edukte" came
  from the German textbook tradition I was told to avoid copying; a native reader caught it at a glance.

## 2026-11-22T09:28:24 ET: steps 2–3, infrastructure and translation; first German PDF passes PDF/UA-2

- Translated 10.4 (section, practice, solutions) and the Chapter 10 opener myself (orchestrator, Opus 5.5 high),
  in about 25 minutes of writing. Numbers only through `\val`; one new pair of German macros, `\kcm` and
  `\kcmsechs`, for the units with "Molekül", because the English source writes `\mathrm{cm^3\,molecule^{-1}\,s^{-1}}`
  as raw text (a translation has to touch every one of its 40 occurrences).
- Locale-aware `\val`: the stored values stay English; `tools/de_values.py` writes a German text and math form for
  every numeric value (decimal comma, `{,}` in math, thin-space groups from five digits); `\SI`, `\num`, `\qty` are
  wrapped so that `\val` hands siunitx the English value (siunitx prints the comma). This closes the known risk
  (`\val` outside siunitx keeping its point) without touching the English source.
- Figures: `compute/ch10_04_de.py` runs the English script unchanged in-process, with `registry.ROOT` pointed at
  `translations/de/build` and matplotlib's `Text.set_text` passed through the string table (labels, decimal-comma
  ticks). It checks that the values it produces equal `book/compute/out/ch10_04.tex`. Alt texts and long
  descriptions are German templates filled with the numbers of the English text, in order, with a count check.
  Two word values surfaced ("seven", "four"); the second needed a grammar fix ("vier Mal", not "vier-mal").
- Wrappers are generated from the English ones (`tools/make_wrappers.py`), the overlay `opchem-de.sty` re-declares
  the boxes, opener, key idea, practice labels (Ü/V) and the Your-turn spacing hook, all of which the English style
  hard-codes. References to the rest of the book print as numbers from the English aux (`tools/extlabels.py`),
  and the section's counters start where the English book has them (Eq. 10.18, Figure 10.7, P10.23 ...).
- The English full print build was rewriting `book/book_print.aux` at the time, so labels came from sandbox aux
  files with Chapter 8 missing (draft build prints ??). First draft PDF: veraPDF PDF/UA-2 PASS at the first try.
  One overlay bug (a `\ref` redefinition inside a hook printed "##1") fixed.

## 2026-11-22T09:38:45 ET: step 4a, German language checker (fresh agent, Opus 5.5 high): 46 flags, all but one applied

- Final draft build before the checks: PDF/UA-2 PASS, LaTeXML "no obvious problems" after the decimal-comma math
  form was switched from `{,}` (LaTeXML parsed it as punctuation in four places) to `\mathord{,}`, as the English
  edition already does for thousands commas; zero English interface words left in the HTML.
- Checker verdict: "competent textbook prose by a chemist", physics carried over, every `\val` key and `\ref` in
  place. 4 errors, 19 should-fix, 23 suggestions. The recurring real defect is specific to German: verb-second order
  puts a formula next to a value or an equation number ("Gl. 10.19 −Ea/R" reads as a subtraction). The other is a
  handful of calques ("der Logarithmus beider Seiten", "Fassung des Diagramms", "k führen", "gepaarte Punkte",
  "nominelle Temperaturen"). It also found two places where I had not followed my own term base.
- Applied all errors and should-fix items and 22 of 23 suggestions (56 checked replacements, all applied at the first
  try); L46 (name the 10 K rule "RGT-Regel", as German students know it) goes to OS as D14, since it adds to the
  English. Two lessons recorded as rules in stil_de.md §3a: no two formulas or numbers without a word between them;
  name the operation ("logarithmieren"), not its result.

## 2026-11-22T09:59:00 ET: step 4b–5, build checker (8 flags, 7 fixed), final build, report

- Build checker (fresh agent, Opus 5.5 high): veraPDF PDF/UA-2 PASS, PDF /Lang de-DE, German /Alt on all figures,
  axe-core 0 violations in 32 runs, numbering identical to the English 10.4 (21 labels). Its finds: LaTeXML's
  siunitx wrote 90 German decimals as number, punctuation comma, number in the HTML MathML (print was right); my
  data-table regex never fired (`<td class="num">`) and nothing counted it; German compounds in two headings
  widened the page at 320 px; "Reaktanten" ran into the energy axis and "Arrhenius-Gerade," touched the dashed line;
  English "Derivation"/"Example" left in link titles. All fixed in the German pass, the string table and the TikZ
  table; the pass now counts what it changes and fails on zero. B8 (MiKTeX dehyph-exptl, a download) left to OS.
- Final builds: PDF/UA-2 PASS; LaTeXML no obvious problems; 0 split decimals, 127 table cells converted, 0 English
  words in text or attributes; reflow at 320 px 0 overflow, 0 FAIL. Figures looked at after the fix.
- Report: `translations/de/pilot_report.md` (what worked, 11 changes the English source and tools would need,
  measured time and cost, estimate about $1,000–1,300 for the whole book in German, Chinese about 1.3–1.5 times
  that, 14 + 4 open choices). OS asked for an update and for the PDF and HTML mid-run; both were sent.

## 2026-11-22T10:04:41 ET: B8 done with OS's approval: current German hyphenation patterns

- OS approved the download. `miktex packages install dehyph-exptl` (per-user MiKTeX) installed the patterns, but babel
  still fell back to legacy until `initexmf --mklangs` registered `ngerman-x-latest` in language.dat.lua (the old
  file backed up to %TEMP%). English builds are unaffected (only German documents load these patterns).
- First check misread: a rebuild that had stopped early (the PDF was open in a viewer and locked) showed no warning
  only because it never reached it. Rebuilt under another name, `de_print_hyph.pdf`: no fallback warning, PDF/UA-2
  PASS. For a full build on another machine, both steps are needed.

## 2026-11-22T10:16:58 ET: OS on the German pilot: titles too literal, English subscripts, "Gipfel"

- OS: the translation is good overall, but (1) short titles translated literally read awkwardly ("… und die Schritte
  dahinter", "Verbreiteter Irrtum"; take more liberty); (2) subscripts that abbreviate English words need German rules
  (E_a,f for "forward"; vap and the other process subscripts are likely affected); (3) is "Gipfel" what Germans say for
  the top of the barrier? He suggested checking free German sources, with cheaper agents.
- Two Sonnet research agents started (web, read-only): German subscript conventions in free sources (Wikipedia,
  university lecture notes, Lexika, any free statement of the German Green Book or DIN), and German usage for the
  barrier top, Arrhenius plot, misconception box and heading style. Outputs: translations/de/checks/research_*.md.
  Sonnet here because it is lookup and collection with URLs as evidence; the rule decisions stay with the orchestrator.

## 2026-11-22T10:21:27 ET: plan after OS's comments, and a lesson about checkers

- Titles: proposed rule, titles are written fresh in German from what the section does, not translated; German
  headings are mostly plain noun phrases ("Reaktionskinetik und Mechanismen" rather than "… und die Schritte
  dahinter"). Box name: "Häufiger Irrtum" looks better than "Verbreiteter Irrtum"; the research agent checks what
  German didactics writing uses. Every German title goes to OS, as the English titles do.
- Subscripts, two kinds with different rules: (1) IUPAC process subscripts (vap, fus, sub, r, f, c, m) are
  international symbols; my working assumption is that modern German university texts keep them (Δ_vap H, Δ_r H,
  Δ_f H) while older books use Δ_V H, Δ_R H, Δ_B H, so keep IUPAC and name the quantity once in words; the research
  decides. (2) Book-specific labels (f/r for forward/reverse, i/f for initial/final) are not IUPAC and should be
  German: candidates k_hin/k_rück with E_a,hin/E_a,rück, or k_1/k_−1. Outcome planned: a symbol table in stil_de.md
  covering every English-derived subscript in spec/notation.md, so the rule holds for the whole book.
- "Gipfel" for the top of the barrier is doubtful; "Maximum", "Energiemaximum" or "Übergangszustand" are the likely
  German usage. Waiting for the evidence.
- Lesson for the paper: the language checker passed "Gipfel" and the English subscripts because I had locked them in
  the term base; a checker that reads the term base inherits the translator's blind spots. Only an outside reference
  (free sources, or OS) catches them, which argues for a source-backed term base before translating at scale.
- Next, when both agents report: draft the subscript and title rules, revise 10.4 (titles, subscripts, terms, the
  profile figure's label), rebuild, check, commit; symbol changes marked for OS.

## 2026-11-22T10:30:55 ET: research back; subscripts, titles and terms revised; rebuild passes

- Sonnet research (two agents, about 0.26 M tokens together, read-only web): German sources keep the IUPAC process
  subscripts in newer lecture notes (Δ_vap H, Δ_r H, Δ_f H; older texts write Δ_V H, Δ_R H, Δ_B H); forward/reverse
  labels are not IUPAC, Wikipedia writes k_hin/k_rück; German sources write E_A more often than E_a (8 against 3).
  Nobody writes "Gipfel" except school sites; the point is "Übergangszustand", which the English introduces only in
  11.1 ("activated complex"), so 10.4 now says "Maximum der Barriere". "Arrhenius-Auftragung" appears in no free
  source; "Arrhenius-Diagramm" does. "Reaktionsfortschritt" was not found; "Reaktionsverlauf" (axis) is. "Edukte" is
  slightly more frequent in teaching scripts than "Reaktanten" (7 against 5); OS's choice stands, evidence recorded.
  "Häufiger Irrtum" for the box (no fixed name in free sources). Headings: short noun phrases.
- Applied (30 checked edits, 31 subscript replacements): E_a,hin/E_a,rück and k_hin/k_rück through four macros, also in
  the TikZ profile; titles rewritten ("Reaktionsgeschwindigkeiten und Mechanismen", "Aktivierungsenergie und
  Arrhenius-Diagramm", "Geschwindigkeitskonstanten und Temperatur", "Linear in der inversen Temperatur", "Was eine
  kleine Erwärmung bewirkt", "Eine Barriere für Hin- und Rückreaktion", "Gekrümmte Arrhenius-Diagramme"); the
  grammar of Auftragung (f) → Diagramm (n) redone sentence by sentence. Rules: stil_de.md §4a (subscripts: IUPAC
  stays, book-specific English abbreviations become German; table) and §5a (titles written fresh); D1 decided,
  D15 (E_a or E_A) and D16 (i, f) new for OS.
- Rebuild (as de_print_v2, since de_print.pdf is locked by a viewer; build_de.ps1 got a -Job option): PDF/UA-2 PASS,
  LaTeXML no obvious problems, German pass 0 problems; profile figure looked at.
- OS asked whether the research covered the whole book's vocabulary: no, only 10.4's terms and the Part I–II
  subscripts (875 \term entries in the book, about 90 in the term base). Proposed a book-wide term-base run (five
  Sonnet collectors, one Opus decider, about $30–40). OS asked for the weekly-usage estimate of a full German
  translation; usage read 52% (Ultra) at this time.

## 2026-11-22T10:39:06 ET: book-wide term research started (OS: "run it now"); how to catch the "Gipfel" kind

- OS approved the book-wide term-base research and asked how borderline-technical words like "Gipfel" can be caught.
  He offered to review up to 50 unclear translations himself.
- Three nets, from cheapest to most targeted:
  1. Defined terms: `tools/extract_terms.py` lists all 854 \term entries with their defining sentence, by part
     (0–9: 289, 10–12: 106, 13–20: 275, 21–27: 184). Four Sonnet agents look each up in free German sources (Wikipedia
     article names, university lecture notes, Lexika), with confidence and up to 15 questions each for a native chemist.
  2. Recurring semi-technical phrases that are not terms: `tools/mine_phrases.py` mines 6,565 phrases occurring 3+
     times (error bar, rule of thumb, least-squares line, nitric oxide ...). A Sonnet agent selects those needing a
     fixed German rendering and checks the risky ones. Limitation: "top of the barrier" occurs only twice and is not in
     the list; rare wording slips through this net.
  3. Post-translation usage check: every German technical phrase of a translated section is searched in free German
     sources, and phrases with 0–1 sources are flagged. Tested blind on the pre-revision 10.4 (commit 0af40d4), to see
     whether it finds "Gipfel der Barriere", "Arrhenius-Auftragung" and "Reaktionsfortschritt" without being told.
- Then one Opus decider merges the evidence into the book-wide term base and picks at most 50 open items for OS.
  Six Sonnet agents running in parallel.

## 2026-11-22T10:43:30 ET: blind test of the post-translation usage check: all three known misses found, many false alarms

- Sonnet agent, given only the pre-revision German 10.4, listed 101 technical phrases, made 47 web requests and
  flagged 30 phrases with 0–1 sources. It found all three that OS and the earlier research had caught: Arrhenius-
  Auftragung (0 sources), Reaktionsfortschritt (0), Gipfel der Barriere (1). Recall on the known cases: 3 of 3.
- Precision is low. Some flags are plausible new finds (Hochdruckgrenzfall vs Hochdruckgrenzwert/k∞; Datenbewertung,
  empfohlener Ausdruck vs evaluierte Daten; innere Standardreaktionsenergie vs Standardreaktionsenergie; Achseneinheit;
  Formelumsatz), but several suggested alternatives are wrong physics (Exponentialfaktor → "Boltzmann-Faktor";
  lokale Aktivierungsenergie → "scheinbare Aktivierungsenergie", which is a different idea) or flag plain standard
  wording (einzelner Schritt, Radikalrekombination). Cause: the search tool returns summaries of top hits, so counts
  are lower bounds and absence is weak evidence.
- Verdict: usable as a net, not as a judge. The flags go to an Opus judge, and the residue to OS. Cost about 47 web
  requests for one section; for the book that is about 5,000 requests, which argues for running it once per chapter
  on the phrases not already in the term base.
- The 21–27 term agent (185 terms: 144 high, 36 medium, 5 low confidence) warned that its Wikipedia article names were
  from memory, not fetched: the decider must verify before anything is locked.

## 2026-11-22T10:49:56 ET: German cover

- OS asked for a German cover, text first. Proposed PHYSIKALISCHE / CHEMIE, "Ein lebendiges, anpassbares Lehrbuch"
  and "Begründet von Oliver Steinbock" (the German formula for a textbook that others continue), with an optional
  "Deutsche Ausgabe". OS: no "Deutsche Ausgabe"; options for "Begründet" (ins Leben gerufen, initiiert, angestoßen,
  eine Initiative von, ursprünglich von). OS chose "Initiiert von Oliver Steinbock".
- `translations/de/cover/make_cover_de.py` writes cover_de.tex from book/cover/cover_inter.tex (unchanged): language
  de-DE, PDF title, German alt text of the art, the four text lines; same art, Inter fonts, sizes and letter spacing.
  "PHYSIKALISCHE" (13 letters against 8) fits at the English size. LuaLaTeX twice, veraPDF PDF/UA-2 PASS.

## 2026-11-22T10:52:57 ET: all six research agents back; Opus decider started

- Evidence quality differs by part and is recorded with each file. Strongest: Chapters 10–12 (eight free scripts
  downloaded and counted) and Chapters 0–9 (330 Wikipedia titles checked by API, seven scripts counted). Weaker:
  Chapters 13–20 (half the rows from the agent's own knowledge, tagged) and 21–27 (Wikipedia titles from memory).
- Biggest finding: in the counted university scripts "Gibbs-Energie" occurs 0 times, "freie Enthalpie" about 55 and
  "freie Energie" (Helmholtz) about 35; Wikipedia's main title is "Gibbs-Energie". The term base had locked the
  opposite ("danach nie freie Enthalpie", following the English book's IUPAC rule). Also against the term base or
  my drafts: Molenbruch 28 : Stoffmengenanteil 7; "abgeschlossenes System" 25 : "isoliertes" 2; "stöchiometrischer
  Koeffizient" 34 : "stöchiometrische Zahl" 0; Wechselzahl (not Umsatzzahl) for turnover number; Flussdichte for flux.
  The pattern: where IUPAC naming and German teaching practice differ, the drafts followed IUPAC; the evidence shows
  what students actually hear. A decision of principle for OS.
- Opus decider (high effort) started: book-wide term base (translations/de/spec/termbase_de_book.md), the §4a
  subscript table for the whole book, and at most 50 items for OS (translations/de/checks/os_review.md), ordered by
  impact, verifying weak evidence where it matters.

## 2026-11-22T11:15:23 ET: book-wide German term base and 33 questions for OS

- Opus decider (high, 22 min): `translations/de/spec/termbase_de_book.md`, 777 rows (about 1,000 English terms and
  phrases), 731 locked (22 with weak evidence marked), 46 waiting on OS; §4a of stil_de.md extended to every
  word-derived subscript of the book (33 rows, D17–D23 new); `translations/de/checks/os_review.md`, 33 items ordered by
  impact (occurrences and chapters in the English book), each with options, one line of evidence, a recommendation.
- It verified weak evidence with the Wikipedia API and found several Wikipedia titles the 21–27 agent had given from
  memory to be wrong (Interkombination and Absorbanz are only redirects; Zentrifugaldehnung and Symmetrierasse have no
  article). Lesson: an agent's "from memory" sources must be checked before they decide anything.
- Item 1 is a principle: where Wikipedia/norm and the lecture scripts disagree, follow the scripts when they clearly
  prevail, unless Wikipedia calls their form outdated (which is why "Edukt" loses and "Molenbruch" loses, while
  "freie Enthalpie" wins over "Gibbs-Energie"). Symbols follow IUPAC in every case.
- Cost of the research round (nine agents, ledger run de-terms): $24.76 API-equivalent as the ledger prices them;
  token_usage.py has only Opus rates, so the seven Sonnet agents are overstated (at Sonnet rates the round is roughly
  $12–14). Weekly usage before the round: 52%.

## 2026-11-22T11:44:58 ET: German words in the English book; English terms in the German edition

- OS: the English book sometimes explains German words (gerade, ungerade, Aufbau ...); the German edition must not
  translate those explanations back. And a few English terms could be added to the German edition where they are not
  intuitive and educationally valuable.
- Inventory by grep of book/src: six places (14.3 "eigen" is German for "own"; 18.3 Aufbau principle; 18.4 the
  pronunciation of Hund; 19.3 g/u from gerade/ungerade; 13.3 Fraunhofer's German labels in caption and long
  description; 4.3 heat pumps in Germany, content that stays). Rule and table in stil_de.md §3b: the gloss is dropped,
  the content stays; translators check every section for "German", German italics and pronunciation notes.
- Second rule (§3b): the English term once in parentheses, italic with "engl.", at the definition, only where students
  will meet the English word in literature, software or instrument menus, or where the German term is not
  self-explanatory (Wechselzahl, Formelumsatz, Realgasfaktor); about 100 in the book. A Sonnet agent selects
  candidates from the 777-row term base; to be reviewed before they enter the term base.

## 2026-11-22T11:48:44 ET: English subscripts that stay are explained (OS)

- OS asked whether Hund was caught (yes: 18.4, in the §3b table) and suggested that subscripts like "vap" be explained
  in the German edition. Counted the word subscripts in book/src: trs 109, vap 88, fus 87, eq 45, mix 40, ex 32, rev 25,
  sub 13, at 11, ads/des, cat, coll, vib, abs/em, IC/ISC, ref, corr, calc/meas, mem, ind, JT, besides those the term
  base already turns German (hot/cold, sur/tot, mp/mean, obs, crit, nonexp, trial, left/right, in/out ...).
- Rule added to stil_de.md §4a: every kept subscript that abbreviates an English word is explained once at its first
  use in the book ("Δ_vap H (vap von engl. vaporization)"), including r, f, c on Δ (f and c do not suggest Bildung and
  Verbrennung); a front-matter table "Indizes aus dem Englischen" next to the constants page, generated from §4a.
  Subscripts that read the same in German (min, max, rel, eff, m, id) are not explained.

## 2026-11-22T11:49:12 ET: English terms to name in the German edition: 62 candidates

- Sonnet agent (from the term base, §3b rule): 75 candidates (Part I 27, II 16, III 16, IV 13, V 3; 54 for literature
  and software, 21 where the German is not self-explanatory), below the target of about 100 because it kept the rule
  rather than fill a quota. I dropped 13 that read alike in both languages (chemical shift, normalized, spin–orbit
  coupling, transition-state theory ...): 62 remain, e.g. rate of reaction, rate-determining step, turnover number
  (Wechselzahl), partition function (Zustandssumme), basis set, absorbance (Extinktion), degeneracy (Entartung),
  compression factor (Realgasfaktor), mole of reaction (Formelumsatz), tie line (Konode). Not yet in the term base.

## 2026-11-22T11:51:14 ET: OS trims the list of explained subscripts

- OS: mix, rev, eq and ex need no explanation for German readers (Mischung, reversibel, Gleichgewicht/Äquilibrium,
  extern read through); "otherwise I trust you". Removed from the §4a list; trs, vap, fus, sub, at, ads/des, cat, coll,
  vib, abs/em, IC/ISC, ref, corr, calc/meas, mem, ind, JT and r/f/c on Δ stay.

## 2026-11-22T12:03:40 ET: OS decides the 33 term questions; term base locked; 10.4 updated

- OS took the recommendations except: 20 Extinktion and molarer Extinktionskoeffizient ("molarer
  Absorptionskoeffizient" also fine; "Absorbanz is weird"); 23 Testfunktion ("I learned Testfunktion"; ψ_T, E_T);
  28 Übergangsbereich ("if it falls off a) is ok, but b) sounds better"); 30 Symmetrietyp, Symmetrierasse once;
  32 heiße Bande with English "hot band" once.
- termbase_de_book.md v0.3: all 777 rows locked (46 switched from "OS n" to decided), section I lists the English
  terms named once (62 plus hot band and falloff; Gibbs and Helmholtz energy belong to them because the German edition
  says freie Enthalpie/freie Energie). stil_de.md: D1, D6, D15–D23 decided; still open D2–D5, D7–D12 (number formats,
  box names, labels), separate from the term list. os_review.md records the decisions.
- 10.4 changed in two places only (innere Standardreaktionsenergie → Standardreaktionsenergie; the English gloss at the
  least-squares line), plus the opener. Rebuild de_print_v3: PDF/UA-2 PASS, LaTeXML no obvious problems, German pass
  0 problems.

## 2026-11-22T12:11:34 ET: a clarity fix and a plan for the whole German book

- OS asked about "Der Exponentialfaktor ist eine reine Zahl, also trägt A die Einheit von k": which is dimensionless?
  The sentence was right (exp(−Ea/RT) is a pure number, so A has the unit of k), but "trägt" left the reader unsure
  what carries what. Rewritten: "Der Exponentialfaktor exp(−Ea/(RT)) ist eine reine Zahl ohne Einheit; deshalb hat A
  dieselbe Einheit wie k." The English sentence is unambiguous; nothing to report to the English orchestrator.
- Weekly usage 54% (Ultra). OS wants a publishable German edition in one run. Plan proposed:
  1. Freeze the English source first (a tag on the v2 release); translate from it; later English fixes reach the
     German through the git diff of the English sources (retranslate only changed paragraphs).
  2. Preparation (about 2–3% of the week): a translator role file with the pilot's lessons; the whole-book German
     build (front matter, semester and part pages, constants page, the subscript table page, data collections and
     credits through string tables, German index sorting); the figure wrapper generalized to all 96 compute scripts.
  3. One full chapter first (Chapter 10, five sections) with the lean chain, to measure cost and time (about 3–4%).
  4. Then parallel waves by part. Per section: translator (Opus high), language checker (Opus high), fixes. Per
     chapter instead of per section: usage check (Sonnet), build/accessibility check (Opus), a consistency read.
     Book-wide: full German builds and checks, two or three cross-chapter readers.
  5. OS reviews at most about 20 flagged items per part and the list of German titles; a sample section per part
     read by OS is the main guard on "publishable".
  Estimate for German with this chain: about 35–45% of a week (the pilot's 45–65% assumed a build checker per
  section). Chinese: about 45–60%; its cheap preparation (term research with
  Sonnet, a one-section CJK typesetting pilot) can run during the German waves. It needs a native Chinese chemist in
  the role OS plays for German.

## 2026-11-22T12:15:01 ET: paused until the English version 2 is complete and locked

- OS: wait with the translations until v2 is finished and locked. State at the pause: German pilot of 10.4 done and
  checked; rules (stil_de.md), the locked book-wide term base (termbase_de_book.md, 777 rows), the English-terms list,
  the cover, and the build tools are in translations/de/. Open for OS: style items D2–D5, D7–D12 in stil_de.md. Next
  step when v2 is tagged: the preparation step of the plan above, then Chapter 10 as the first full chapter.

## 2026-11-22T13:19:03 ET: OS approves the open style items except D10

- Approved: D2–D5, D7–D9, D11–D14 (CSV keeps the decimal point; no Swiss spelling; "Abbildung" written out; "Notice
  that" rephrased; Caesium; "Jetzt Sie"; "Mathe"; Ü/V labels; "Molekül⁻¹" in units; "20 %"; the RGT-Regel named once,
  now in the 10.4 misconception box). OS asked whether D12 has an alternative (answered: cm³ s⁻¹, see below).
- D10 ("Why it matters", "Warum es zählt") not approved; OS suggested "Wozu das gut ist" or "Warum wichtig?".
  Open until he picks.

## 2026-11-22T13:24:16 ET: D10 and D12 settled; all style items decided

- OS: keep "Molekül⁻¹" in units (D12), and "Wozu das gut ist" for "Why it matters" (D10), without a question mark
  (an indirect question, like the heading "Was eine kleine Erwärmung bewirkt"; the book avoids question marks).
  Applied in opchem-de.sty and the HTML string table. stil_de.md now has no open item.
- Rebuild (de_print_v4): PDF/UA-2 PASS, LaTeXML no obvious problems, German pass 0 problems; the new opener label
  and the RGT-Regel (D14) appear in print and HTML.

## 2026-11-22T14:11:15 ET: whole German book started (OS: v2 complete)

- Source of this translation: `book/src` at commit 976908bb40d0ac89f5b9cfb446fb983fe73c3752 (main, 2026-11-22 14:02 ET,
  "formatting.md: eqchain rule"). The English final print and HTML builds were running in `book/` at the start; German
  builds stay independent of `book/` (read only) and `tools/make_sandbox.py` waits until `book/book_print.pdf` is newer
  than the start of `book/book_print.log`.
- Weekly usage at the start: 55% (Ultra). The chain is lean: one Opus lead per chapter translates the whole chapter (opener,
  sections, practice, solutions, figure strings); then a fresh German science-and-language checker per chapter and a
  fresh build-and-accessibility checker (per chapter or per group of chapters, since its gate is mostly tools); then
  fixes by the lead. Usage checked after every wave.
- Role files written by the orchestrator: `translations/de/agents/translator_de.md`, `checker_lang_de.md`,
  `checker_build_de.md`. Translators do not edit the term base (parallel chapters); they write proposals to
  `checks/chNN/terms_new.md`, titles to `titles.md`, at most 10 notes for OS, English-source errors to
  `english_issues.md`; German macros per chapter in `translations/de/macros/chNN.tex`. Only the orchestrator commits.
- Infrastructure first (pilot report §3), split between two Opus agents so that no file has two writers: (A) the build:
  whole-book and per-chapter German print and HTML builds, generated chapter wrappers, German back matter (constants,
  data collections, credits, the "Indizes aus dem Englischen" page), German index sorting, BUILD.md; (B) the figures: one
  generic runner for all compute scripts with per-section string modules, a skeleton tool, German TikZ. In parallel, the
  two test chapters (10 and 1) start translating their text, which does not depend on either.

## 2026-11-22T14:28:33 ET: translators fast; four more chapters start their text

- After 15 minutes the Chapter 10 translator had three sections (with practice and solutions) written and the Chapter 1
  translator three of four: about 4–5 minutes per section for the text. Weekly usage 55% → 56% with four agents running.
- Text translation does not depend on the infrastructure, and the pilot already showed its quality, so Chapters 0, 2, 11
  and 12 start their text now; their figures and builds wait for the tools (the role file tells them to stop at
  "text done, figures/build pending"). The test of the infrastructure stays on Chapters 1 and 10.

## 2026-11-22T14:49:49 ET: first measurements; Part I starts in full

- Translators (text only, with self-checks): Chapter 1 20 min and 0.43 M tokens; Chapter 10 (four new sections) 25 min, 0.49 M;
  Chapter 12 16 min, 0.36 M; Chapter 2 20 min, 0.42 M. Language checker, Chapter 1: 14 min, 0.41 M tokens, 58 flags
  (1 error, 17 should-fix, 40 suggestions); verdict: physics, numbers, terms, subscripts and register carried over; the
  pilot's main defect (formulas side by side) not found. Its error: „weicht Z um einen Betrag von 1 ab" (reads as "by 1").
- It also questioned two locked terms with evidence: Stahlzylinder (German says Gasflasche, Stahlflasche) and Eigenvolumen
  for excluded volume (Wikipedia: Eigenvolumen is the molecules' own volume, Kovolumen is b, about four times larger).
  Both go to OS (checks/os_items_full.md), with provisional choices applied so no chapter waits.
- Weekly usage 55% → 59% in 40 minutes (infrastructure, six translators, two checkers). Estimate: about 0.9 points per
  chapter with its checks, about 25–30 points for the book. Chapters 3–9 start now (text first).

## 2026-11-22T15:46:14 ET: figure tools ready; Part I text done; Part III starts

- Agent B's figure mechanism is ready (commit d5fe538): `compute/run_de.py` runs any of the 101 English section scripts
  unchanged (not 96: the book has 101), with a German string module per section; a skeleton tool lists every string
  (1,753 in the book). All 101 skeletons pass the runner's checks with dummy strings, and all 101 scripts reproduce
  `book/compute/out` exactly. Agent A's chapter build (`build_de.ps1 -Chapters N`, `BUILD.md`) has been used by the
  translators since about 14:30; each chapter build passes PDF/UA-2 with English figures as listed fallbacks.
- Text done and built for Chapters 0–3, 7, 9–12 (Chapters 4, 5, 6, 8 finishing). Language checks back for 0, 1, 2, 10,
  11, 12: 1–7 errors and 14–24 should-fix per chapter; verdicts alike ("physics carried over; reads as native German once
  fixed"). Recurring German defect: relative pronouns and short clauses that attach to the wrong noun. Real errors include
  "Geschwindigkeit" for a change per kelvin, "Ausscheidung" (excretion) for liver metabolism, "Säurekonstante" for a rate
  constant, "Volumenanteil" for a volume, "Quotientenregel" for the logarithm rule. Four rules made book-wide at once
  (translator role v1.1, sent to the running translators); 21 items collected for OS with provisional choices.
- My own slip: the Chapter 7 brief said "Molenbruch (locked)"; the term base locks Stoffmengenanteil. The translator
  followed the term base; the build checker's role file had the same slip, now corrected.
- Weekly usage 67% at 15:46 (55% at 14:07). Projection about 90% at the end. Chapters 13–16 start with figures and build
  in the same run, since the tools now exist.

## 2026-11-22T16:01:06 ET: usage 71%; the build checks move to one book-wide pass; a collision scanner

- Weekly usage 71% at 16:00 (67% at 15:46), about 16 points an hour with 17–18 agents. Spent so far: 16 points for the
  text of Chapters 0–12, ten language checks, six fix steps and the infrastructure; Chapters 13–19 are running. Projection
  at this cost per chapter: about 93% at the end.
- So the build-and-accessibility checker runs once over the whole German book at the end (infra A's scripted gate,
  `gate_de.ps1`: veraPDF, axe at 320/1000 px, reflow, numbers), not as a fresh agent per chapter. Each chapter keeps its
  own fresh language checker, which finds 1–10 real errors per chapter. Chapter 1 has passed the full gate already
  (infra A's test); Chapter 10's gate found one formula 349 px wide at 320 px.
- The pilot's word-order trap returns in spite of the translators' self-checks (Chapter 7: nine cases such as „bei 298 K
  19,2 kJ mol⁻¹"; Chapter 3: three; Chapter 11: three). The orchestrator wrote `tools/collisions_de.py`, a scan of the
  PDF text for unit–number, equation-number–formula and symbol–number contacts; on Chapter 7 it finds the checker's cases
  plus a few table rows. Translators run it after every build (role v1.2); checkers run it first.
- The English full build kept rewriting `book/book_print.aux`, so German chapter builds failed on cross-chapter labels;
  infra A now snapshots a complete English aux (`tools/aux_snapshot.py`) and the builds read only the snapshot.
- Chapters 0, 2 and 12 are complete apart from the gate (all flags applied, German figures, no English fallbacks) and
  committed.

## 2026-11-22T17:16:51 ET: usage 83%; fix steps move to Sonnet

- Weekly usage 83% at 17:20 (80% at 16:56). All 28 chapters and the front matter have started; Chapters 0–9, 11, 12
  are complete apart from the final gate (all flags applied, German figures, no English fallbacks, PDF/UA-2 pass) and
  committed; Chapters 15, 16, 18, 19, 21 are translated and in their language checks or fixes.
- Projection with Opus fix steps: about 96%. A fix step that resumes a translator re-reads its
  0.5–0.8 M-token context for every tool call. The judgment is already in the Opus checker's flags, each with the exact
  German replacement, so applying them is a scripted, checked step. From now on a fresh Sonnet 5.5 agent applies the
  flags as written (`translations/de/agents/fixer_de.md`), never touches `\val`, labels or numbers, lists every flag it
  could not apply, and rebuilds. Translation and checking stay on Opus 5.5 high.
- Language checks of Part III (Ch. 19: 0 errors, 9 should-fix) come in lighter than Part I (1–10 errors), partly because
  the role file grew with every rule the Part I checks produced (v1.1, v1.2) and partly because the checkers were told
  to keep suggestions few.

## 2026-11-22T17:25:40 ET: the Sonnet fixers stopped; fix steps run as fresh Opus agents

- The version 2 orchestrator reminded me of OS's standing rule (2026-11-21): every agent that edits or judges content
  runs Opus 5.5 at high effort; Sonnet only for purely mechanical, checked steps. Applying language flags is a content
  edit. I had classed it as mechanical because each flag carries the exact replacement; that was wrong, since some flags
  need judgment in context. The three Sonnet fixers (Chapters 15, 18, 21) were stopped within minutes; the Chapter 18 one
  had already applied its flags. The fixer role (v2) is now Opus high, as a fresh agent with a small context (most of the
  saving came from not resuming a 0.5–0.8 M-token translator, not from the model). Each Opus fixer also checks whatever
  the Sonnet run applied. The ledger records the stopped Sonnet runs as Sonnet.

## 2026-11-22T18:10:28 ET: orderly stop at OS's request (usage 90%); all chapters translated, 27 of 28 checked and fixed

- OS asked (through the v2.0 release session) for an orderly shutdown. No new agents after 18:02; the running fixers and the Chapter 25 translator finished their
  builds; infra agent A wrote its final report and was stopped with the whole-book draft unfinished.
- State: all 28 chapters and the front matter are translated into German, with German figure strings for all 101
  sections. Chapters 0–24 and 26–27: fresh Opus language check, every flag applied (a fresh Opus fixer from Chapter 13 on),
  chapter build PDF/UA-2 PASS, no English fallbacks; committed. Chapter 25: translated and built, no language check yet.
  Front matter: translated, not built or checked. Full gate (axe 0 at 320/1000 px, reflow): Chapters 1 and 10 only.
  The final whole-book build and gate, a book-wide build checker, and the consistency items remain.
- Measured: translators 0.36–0.79 M tokens per chapter (40–95 min, builds included); language checkers 0.27–0.52 M; fresh
  fixers 0.08–0.10 M (resuming a translator for its fixes cost 0.05–0.15 M more per chapter, and each re-read of its
  context counts). Language checks found 0–10 errors per chapter, most in Part I; the most frequent German defects were
  pronouns and relative clauses attached to the wrong noun, and number or formula collisions (caught partly by
  `collisions_de.py`). Checkers also found three tool bugs (plus-signed values, figure numbers given decimal commas,
  inflected index entries), all fixed.
- Weekly usage 55% → 90% for the whole run (about 35 points), against the plan's estimate of 35–45%.
- 47 items for OS with provisional choices (`checks/os_items_full.md`); English-source issues for the English editor
  (`checks/english_issues_all.md`, nothing edited in book/). Resume plan: the hand-over note in the shared notes folder
  (`german_full_handover.md`) and `translations/de/BUILD.md`.

## 2026-11-22T18:19:01 ET: resumed: OS wants the German edition finished

- Remaining, in order: language check and fix of Chapter 25 and the front matter; the final whole-book build and gate;
  one book-wide build-and-accessibility checker. The book-wide term choices stay with OS (items list).

## 2026-11-22T21:57:42 ET: Spanish edition: norms and term research started (release session)

- OS asked for a recommendation between a Spanish and a Chinese translation of v2 (impact, need, market, curricula,
  technical difficulty, the paper). Recommended Spanish now (large need for a free text in Latin America and among
  Hispanic students in the US, curricula like ours, low technical risk because the German pipeline already does decimal
  commas, babel, figure strings and term bases; for the paper a second, similar language measures the marginal cost of a
  language), and a one-section Chinese pilot later to measure the CJK build and accessibility chain. OS chose to start
  researching Spanish norms "like we did for German". Weekly usage 91%.
- Because OS cannot check Spanish, two changes to the German method: every claim carries an opened source, a count or a
  quotation, and "from memory" is labeled; and after the decider an independent Opus verifier re-checks a random sample
  of the term base blind, so the error rate is measured, not assumed. Rule file and questions for OS in English.
- Six agents (shared brief `translations/es/termwork/BRIEF.md`): one Opus (high) on norms (variety, register,
  decimal marker by country, quotes, sen/sin, babel-spanish and siunitx, Fisicoquímica or Química física, the Spanish
  Green Book, box names); four Sonnet term collectors on the same English term lists as the German round; one Sonnet on
  recurring phrases and anglicisms. Then one Opus decider and the verifier.

## 2026-11-22T22:55:23 ET: Spanish norms, term base and questions for OS (drafts), blind check: 0 of 60 wrong

- Six research agents (one Opus on norms, four Sonnet on terms, one Sonnet on phrases; 4–21 min each) wrote
  `translations/es/termwork/research_*.md`: about 860 terms and 150 phrases, with es.wikipedia titles checked by API
  and counts from about 160 downloaded lecture-note PDFs (Spain, Mexico, Argentina, some Chile; Colombia and Peru thin).
  rae.es, fundeu.es and the IUPAC Spanish summary refused automated fetches; claims about them are marked secondary.
- Regional splits found, the main reason the Spanish rules differ from the German: valor propio (Mexico, Spain) or
  autovalor (Argentina, Chile); disolución (Spain, Colombia) or solución (Argentina, Mexico, Chile); velocidad and
  etapa (Spain) or rapidez and paso (Mexico); colectividad, colectivo, conjunto or ensamble for ensemble; julio
  (Spain's standard) or joule (Mexico, OpenStax); the field is Química física in Spain and Fisicoquímica in Latin
  America; the decimal point (RAE 2010, Mexico, US) or the comma (Spain, most of South America, Wikipedia, OpenStax).
- Opus decider (26 min): `spec/estilo_es.md` (60 rules, 12 open), `spec/termbase_es_book.md` (1,024 rows, 627
  locked; about 290 rest on memory only and none of them is locked), `spec/strings_glossary_es.md` (192 rows for
  script-generated figure text), `checks/os_review_es.md` (28 decisions for OS in English, plus 24 questions for one
  native reviewer). It adopted the proposed framework (one neutral edition, Latin American-leaning, no vosotros, the
  other regional form named once, a back-matter table of variants, the decimal marker as a build switch with the point
  as default) and argued against it in three places with evidence: semivida for half-life (the classroom word "vida
  media" also names the lifetime τ, which the book uses), "dir/inv" subscripts, and joule or julio left to OS.
- Blind check (Opus, did not see the term base or its evidence): 60 locked rows drawn at random; 0 wrong, 2 regional
  preferences (torque, ley de velocidad), error rate 0 of 60 (95% interval 0–6%). My sampling script misread one table
  and showed the verifier three evidence cells instead of terms; the term base had the verifier's own forms there.
- What the method cannot give: the sound of the prose. The term base and rules can be checked against sources; whether
  a translated section reads like a good Spanish textbook needs one native reader.
- Cost: eight agents, about 1.5 M tokens; weekly usage 91% → 93–94%.

## 2026-11-23T00:17:26 ET: the German edition is built and passes the gate

- Chapter 25 and the front matter: fresh Opus language checks (Ch. 25: 1 error, seven plain " closing quotes that babel's
  German shorthand turned into ë; front matter: 0 errors, 9 should-fix), applied by fresh Opus fixers. The front-matter
  checker was first briefed to apply its own flags; corrected within minutes (checkers flag, only editors edit).
- Final whole-book build (four LuaLaTeX passes, about 2 h 40 min; LaTeXML about 1 h in parallel) and gate: 732 pages,
  veraPDF PDF/UA-2 PASS with /Lang de-DE, 242 HTML pages, axe-core 0 violations in 968 runs (320 and 1000 px, details closed
  and open), 0 reflow failures at 320 px, 0 number problems in 331 chapter and 6 front-matter files, 0 English fallbacks.
- A fresh book-wide build-and-accessibility checker looked at all 187 German figures and found what the scripted gate
  cannot: 16 label overlaps that exist only in the German figures (longer German words), index entries not in base form,
  two sorting slips, "beta-Carotin" in the data cards, a running head on a blank page. All fixed by a fresh Opus fixer;
  rebuild and gate passed again (commit 6d31f91). Two items (English source notes on the "Quellen" page; scope of two
  term-base rows) go to OS.
- Weekly usage at the end: 93% (55% at the start of the run, 2026-11-22 14:07 ET).
- Left for OS: 50 items with provisional choices (`translations/de/checks/os_items_full.md`), the German titles
  (`checks/chNN/titles.md`), new terms to merge into the term base (`checks/chNN/terms_new.md`), English-source issues
  for the English editor (`checks/english_issues_all.md`), and the native-speaker sample read the pilot report recommended.
  Nothing pushed.

## 2026-11-23T08:00:28 ET: OS decides the Spanish principles; external review of the rules; pilot of three sections started

- OS: "I agree on your main recommendations": one neutral Latin American-leaning edition (no vosotros, the other
  regional form named once, a back-matter table of variants), the decimal point by default with a comma build, nosotros
  in running text and usted in exercises, the title Fisicoquímica.
- OS pasted a ChatGPT review of the Spanish rule package (`translations/es/checks/review_rules_gpt.md`, summarized).
  Its strongest point is real: the term base's "name once" column, which translators are told to insert at first use,
  also holds different concepts (ion product of water / autoprotólisis), other substances, two different laws, a
  marked wrong sense and spelling notes; and "locked" was assigned mechanically, sometimes from evidence about a
  different notion (partial charges, whose Wikipedia hit was "Carga formal"). Also: no rule protected the scientific
  argument beyond the numbers, house preferences were called errors (reportar, jugar un papel, remover), and the
  planned pilot 10.4 has no sine to test "sen". One Opus agent revises the package (columns split, approved and
  verified separated, a fidelity rule and a source-error policy, a back-translated title table for OS, version 0.2).
- OS also noticed "Acre" in the German Chapter 0 opener. A scan found the opener gives no metric value (0.3 does), and
  that English spans in the German text (Thurston's Carnot page, acronym expansions, "engl." glosses) carry no language
  tag, which fails WCAG 3.1.2; both sent to the German session. Customary units and English spans are now rules for
  Spanish too.
- Pilot: 10.4 (to compare with the German pilot), 14.1 (sine, the Schrödinger equation argument) and 25.1 (states
  versus levels). One Opus agent builds the Spanish pipeline by adapting the German overlay (copies only; translations/de
  is untouched while the German session works); translators and three checkers follow (Spanish language, scientific
  fidelity English against Spanish, build and accessibility). Usage 93%.


## 2026-11-23T08:37:17 ET: Spanish build pipeline ready; pilot built with English fallbacks; gate passes

- Build agent (Opus 5.5 high), 08:01 to 08:37. `translations/es/` now holds the German pipeline copied and adapted
  (nothing in `translations/de/` or `book/` touched): print overlay `opchem-es.sty`, HTML overlay `opchem-html-es.tex`
  with a LaTeXML binding `opchemhtml-es.sty.ltxml`, one Spanish string table `strings_es.py` (box and feature names
  from estilo_es.md §9, HTML interface words, babel options, the decimal switch, "sen"), `postprocess_es.py`,
  `build_es.ps1`, `gate_es.ps1`, tools (wrappers, values, aux snapshot, index sorting, numbers, numbering, collision
  scanner), the figure runner (`compute/run_es.py`, `es_harness.py`), `strings/common.py`, TODO skeletons for 10.4,
  14.1 and 25.1, `macros/common.tex` (\kcm with molécula, \Eadir, \Eainv, \kdir, \kinv), BUILD.md.
- What differs from German: builds of single sections (`-Sections 10.4,14.1,25.1`), with the chapter opener for the
  chapter number and each counter started where the English book has it; a new gate check compares every label's
  number with the English aux (62 labels, 0 differ). The decimal marker is a switch (`-Comma`) with its own build
  tree, so the two builds never share figures or values.
- Tests before building: estilo_es.md R55 says babel-spanish (spanish.ldf) is not installed; it is (5.0q), and
  `\babelprovide[import]` loaded it anyway, with its shorthands and a comma for "." in math. Chosen: spanish.ldf with
  `es-noshorthands` (implies es-nodecimaldot), `es-nolayout`, `es-tabla`, plus `\unaccentedoperators`; PDF/UA-2 pass,
  "sen" tagged as an operator in MathML. `\foreignlanguage` alone puts no /Lang on the PDF structure; `\en{...}`
  opens a tagged Span with /Lang en-US (veraPDF pass). In LaTeXML, `\lxWithClass` at the start of a paragraph puts
  its class on the whole paragraph and splits it in two; `\en` is therefore a constructor that writes lang="en"
  itself. The German `\engl` (opchem-html-de.tex) uses `\lxWithClass` and has this bug; reported to the orchestrator.
- Bugs found by the builds: siunitx sets numbers in math, so a bare "," marker printed "340, 7 K" in the comma
  build (now `{,}`); plain spaces where no-break spaces were meant left "Example 10.4" in the HTML box titles, hidden
  by the fallback count. The Spanish pass now fails on English words in anything the build itself writes (box titles,
  labels, navigation), whether or not English source files are in the build.
- Pilot with English sources as fallbacks and the Spanish string table: print 3.4 min, HTML 4.3 min, gate 1.7 min.
  GATE PASSED: PDF/UA-2 pass, /Lang es, axe 0 violations in 76 runs, reflow 0 fails at 320 px, numbering 0 differ,
  22 English fallbacks (12 sources, 7 figures, 3 sections of figure texts). Comma build of 10.4 (5.6 min): GATE
  PASSED, 90 decimals joined in the MathML, 127 data cells with commas. The figure runner passed all checks on the
  three sections in both builds with dummy strings (comma tick labels seen in the preview).

## 2026-11-23T08:58:41 ET: language of parts (WCAG 3.1.2) and the acre; stopped at 96% before the book rebuild

- From OS's reading and the release session's scan: the Chapter 0 opener's "halben Acre" now gives the metric area
  through the existing value `s03-fr-A`; English spans in the German text (Thurston's Carnot page, acronym expansions in
  Ch. 20 and 23, every "engl." gloss, English names and titles) are wrapped in a new `\engl{…}`: in print
  `\foreignlanguage{american}` with babel's tagging metadata, so the PDF structure tree carries /Lang en-US on each span;
  in HTML a LaTeXML constructor that writes `lang="en"` without splitting the paragraph (the Spanish pipeline had found
  that the first binding could split a paragraph; the German Chapter 4 test showed no split, but the binding was changed to
  the Spanish form anyway). Evidence and the list of tagged spans: `translations/de/checks/lang_parts.md`.
- Chapter 4 gate with the final binding: PDF/UA-2 PASS, axe 0 violations in 48 runs, reflow 0, numbers 0, no fallbacks.
- Weekly usage reached 96% as the whole-book rebuild started; the agent was stopped. **The book PDF and
  HTML in translations/de are now older than the sources: run `.\build_de.ps1 -Book` and `.\gate_de.ps1 -Book`**
  (about 3 h, little token cost). Everything else is committed.

## 2026-11-23T09:03:55 ET: Spanish pilot: three sections translated, every gate passed; checker still running

- Rules 0.2 (Opus, 27 min): term base regenerated with true synonyms only in the name-once column, 11 combined rows split
  into 25, 38 duplicates merged, "approved" (620) and "verified" (590) separated; a fidelity rule and a source-error
  policy; T_low became T_baja (the Debye extrapolation runs below it, so "minimum" would be wrong); a title table with
  back-translations for OS (three box names changed: Por qué importa, Idea errónea frecuente, Una mirada al pasado).
  The IUPAC Spanish Green Book summary refused every automated fetch.
- Pipeline (Opus, 38 min): an adapted copy of the German overlay in `translations/es/` (German files untouched while
  that session worked): babel spanish, "sen", decimal point with a -Comma build, `\en{}` language tags (the German
  `\engl` splits HTML paragraphs; reported to the German session, which fixed its own), gate with a new label check.
- Translators (Opus, 19–23 min each): 10.4 with the Chapter 10 opener, 14.1, 25.1. Every gate passed: PDF/UA-2 with
  /Lang es, axe 0 violations (36 runs each), 0 pages wider than 320 px, numbers 0 problems, labels 0 differ. Spanish runs
  8–15% longer than English. 14.1: all 74 sines print "sen" in the MathML. 25.1: "state" is always estado and "level"
  nivel; the translator kept a direction right that a literal rendering would flip ("falls by the factor exp(−Δε/kT)"
  became "se multiplica por el factor", because "disminuye en un factor" reads as division). It also found one English
  wording slip for v2.1: practice item prc-ch25-bol-solvent (c) says "two states" where it means two levels.
- Each translator left notes for OS (10 each, English), new terms (13–18 each) and titles with back-translations in
  `translations/es/checks/chNN_SS/`.
- A combined Opus checker (fidelity English against Spanish, and Spanish language) was still running; its file `translations/es/checks/pilot_check.md` may be partial. Next: read its flags, one
  fixer, then the native reader.
- Cost of rules revision, pipeline and translation: $45 API-equivalent (ledger run es-pilot); weekly usage 93% → 96%.
  German stopped at 96% with OS's two fixes in (acre value, English spans tagged).

- 2026-11-23T09:09:28 ET, addendum: the checker finished. 37 flags, 0 errors, 8 should-fix, 29 minor (10.4 with opener 16, 14.1 8, 25.1 13); 7 fidelity flags, none changing a number, sign, condition or distinction. Worst: "solo" placed so that "valid only for" can read as "merely acceptable"; "por qué factor" read first as "why"; an alt text whose "#11 a #12 kelvin" sounds like a range when spoken. Verdict: fluent and faithful; before the full run, a short table of quantitative phrasings in the rules and term rows for linear momentum, "evaluated" and "ratio".

## 2026-11-23T20:17:08 ET: OS's sample comments on the German edition applied (release session)

- OS read samples and sent comments "to reveal patterns" (`translations/de/checks/os_comments_2026-11-23.md`, sorted into eight patterns). One Opus fixer (61 min) applied six: US units and references (12 places; metric first, historical figures kept beside), "Analysis" without semester counts (3), Änderungsrate for Änderungsgeschwindigkeit (22) and Ionenrumpf (1, both in the term base), ten sentences OS rewrote or flagged (formula after its noun, "die die", trailing appositions), the front matter (a shorter adaptation note; a new part "Zur deutschen Übersetzung" in the preface), and the opener section lists, which broke inside entries in every chapter (a fix in opchem-de.sty; Chapters 1–2 build passes PDF/UA-2). Left: Fig. 1.6 legend, Isofläche, the P4 rule for stil_de.md. Not rebuilt as a whole book.
- The biggest pattern needs a new role: a German-only fluency checker for sentences built like English. Three of OS's items came from the English (17.2 dr for a finite thickness, the 17.2 math note, the 17.3 ring condition, which is correct) and go to English 2.1.

## 2026-11-23T21:59:55 ET: an external audit of the German edition (Codex), and what it found that our checkers could not

- OS had ChatGPT 5.6 (Codex, one coordinator and three subagents, model and token counts not exposed) audit the German
  edition read-only, 20:37–21:55 ET. Report and annexes are now in
  `translations/de/checks/codex_audit_2026-11-23/`. It catalogues 222 groups (246 sites): 178 high-confidence groups
  (199 sites), 41 medium-confidence, 3 optional, plus 12 open editorial decisions; its own adversarial QA removed many
  raw candidates (for example every proposed "viermal" against the locked "vier Mal").
- First finding acted on: "Änderungsrateen" in 5 places, a plural broken by our own fixer an hour earlier (a blind
  replacement of "Änderungsgeschwindigkeit" that also hit "-keiten"); fixed (3165961). Lesson: a term replacement must
  be checked for every inflected form, and a build does not catch a misspelled word.
- Spot checks by the release session: real errors (a stray "die" with a false claim that kcal² kJ⁻¹ "has no energy" in
  0.1; "mal einer negativen"; "kosten Ausbeute"; "ihrer Geschichte" pointing to the wrong noun; "spaltet … auf" without
  "sich"); one item judged a preference, not an error (closed ion compounds such as "Chloridion"; both spellings are
  correct and no house rule requires one), skipped.
- Pattern for the paper: most of the audit's findings sit in text that our chapter language checkers never read,
  the script-generated figure alt texts and long descriptions, the data cards and the front matter. The checker roles
  covered chapter prose only; generated text needs its own reader.
- OS: "do it". One Opus implementer applies the 178 high-confidence groups by the audit's precedence rules, checking each
  against the current text (some sites changed after the audit read them), skipping BM-08 and anything that would touch
  a number or the science, logging file by file. The 41 medium items and the 12 open decisions wait. Weekly usage 97%.

## 2026-11-23T22:19:18 ET: the Codex audit applied: 171 of 178 high-confidence groups

- One Opus implementer (19 min) applied 171 groups in about 105 files (76 TeX sources, 27 figure-string modules, 2
  back-matter modules). Skipped 7: BM-08 by decision (closed ion compounds), 5 already fixed (the Änderungsraten
  plurals), and T09-03, an audit false positive: "folgt diese Änderung der der freien Reaktionsenthalpie" is correct
  German (article, then the demonstrative "that of"), and deleting one "der" would change the meaning. Six alt-text
  fixes were shortened because the audit's wording exceeded the string runner's length limit. Chapters 7 and 9 build
  and pass PDF/UA-2; numbers_de 0 problems in 318 files. Not yet rebuilt as a whole book (CPU only, about 3 h).
- Left: the 41 medium-confidence items (an independent judge, not OS), the 12 open decisions (a short list for OS),
  the optional polish, and a rewording of the T09-03 sentence, which is correct but clumsy.
- Agents of this stretch in the ledger (translations: de-fixes, es-pilot; v2: v21).

## 2026-11-24T00:55:59 ET: German edition takes the English 2.1 changes (orchestrator of 2.1)

- While the English full builds ran, one Opus agent (54 min) carried the 2.1 changes of Chapters 3, 10, 13, 17 and 25
  into the German sources (9 files), with four new term-base rows marked "neu v2.1" (Stefan-Boltzmann-Gesetz,
  Stefan-Boltzmann-Konstante, normaler and anomaler Zeeman-Effekt; to lock: OS). Log `translations/de/checks/v21_changes.md`.
- One Opus language checker (5 min) on the changed passages: 6 flags, 1 accepted (a should-fix in the Zeeman
  paragraph), 5 rejected (4 preferences; "um das Quadrat" would read as an additive increase).
- Chapter builds with the Chapter 13 sandbox aux for the new label: all five gates passed (PDF/UA-2, axe 0, reflow
  FAIL 0, numbers_de 0); pages against the 2026-11-22 builds: Chapter 3 20 → 20, 10 37 → 36, 13 30 → 30, 17 24 → 24,
  25 29 → 29. The orchestrator read the new 13.2, 13.4 and 17.3 German passages before committing.
- Left over: `checks/ch13/titles.md` still lists the cut box "Das Elektronenmikroskop". Not yet in a whole-book build.
- Cost: $10 API-equivalent (ledger run de-21).

## 2026-11-24T01:19:17 ET: a German fluency checker, piloted on Chapter 10

- New role `translations/de/agents/checker_fluency_de.md` (draft 0.1): German only, read as a German professor
  reads a colleague's manuscript, the English opened only afterward to confirm meaning; OS's rewrites of 2026-11-23
  (P3–P5) as model answers; flags only, each Now/Proposed an exact string, so a fixer can apply them.
- Pilot on Chapter 10 (one Opus agent, 22 min): 114 flags, 59 should-fix and 55 suggestions; 51 of 289 paragraphs
  (18%) have a should-fix. By pattern: formulas or appositions after the wrong noun (§3c) 62, English information
  order 15, ", und" chains 12, relative and participle chains 11, calques 7, nominal style 5, same stem twice 2.
  Verdict: correct and clean German, but about one paragraph in six reads like a translation.
- Not applied: OS judges a sample first. A spot check by the orchestrator found the §3c moves sound, with one
  ambiguity left (F35, "von A, der reagiert"). Book-wide, at this density (114 flags on 37 of 732 pages): about 2,300 flags.

## 2026-11-24T01:51:36 ET: first German whole-book build since 2026-11-22 stopped at one alt text

- Started 01:42 after the English 2.1 builds. It stopped in the figure-string runner: the Fig. 4.x alt text
  `s42-fig-tr-alt` had 183 characters (limit 160), from the medium-items judge (M22, 947f7a24), whose edits were
  never built. Rewritten to 154 characters, keeping the audit's point (no "leichte Säuren" misreading): "…, solche mit
  Wasserstoffbrücken darüber, leichte und saure darunter." Lesson: a fixer of generated text must run the string
  runner before it reports.
- Also seen: the Chapter 1.4 script's freshness guard (its input `book/compute/out/ch01_03.tex` older than the
  registry that the 2.1 merge copied in). Reran `compute/ch01/ch01_03.py`: values identical, figures differ only in
  timestamps (restored from git). Rebuild started 01:47.

## 2026-11-24T04:05:00 ET: German edition 2.1 built and gated

- Whole-book build 01:47 to 03:42 (116 min), then the gate to 03:59: **GATE PASSED**. Print 729 pages, 0 English
  fallbacks, veraPDF PDF/UA-2 PASS with /Lang de-DE; HTML 243 pages, axe-core 972 runs with 0 violations and 0 pages
  wider than 320 px; reflow FAIL 0 (OVERHANG 7, OK-SCROLL 151); numbers_de 331 files, 0 problems; decimals still split 0.
- 729 pages against 732 on 2026-11-23: that build came before OS's sample comments, the Codex audit fixes, the
  medium-items fixes and 2.1. Chapter 10 alone accounts for one page (37 → 36); the earlier PDF was overwritten, so
  the other two are not located. Logs: `work/v21/de_book_build_v21.txt`, `work/v21/de_book_gate_v21.txt`.
- Next for German: OS judges a sample of the Chapter 10 fluency flags before any book-wide fluency run; his 12 open
  decisions; then a final build and gate.

## 2026-11-24T08:10:00 ET: OS judges 12 of the 114 Chapter 10 fluency flags

- Sample of 12 (9 should-fix, 3 suggestions, every pattern and section), shown to OS one at a time in chat. 11 of 12
  flags real; he took 10 proposals as written, rewrote one (F35: approximation first, then "genauer gesagt ist er
  1 − e^(−kΔt)") and rejected one (F98: "now is better").
- Both misses share one cause: the rewrite left a relative pronoun that can point to two nouns or be read as subject
  or object. Added as a rule to the checker role (draft 0.2). Record: `translations/de/checks/ch10/fluency_sample_os.md`.
- Not applied yet: the 114 flags in Chapter 10, and no book-wide run (about 2,300 flags at this density).

## 2026-11-24T14:22:49 ET: the German edition becomes the translation of English 2.1: number edits, OS's decisions, a book-wide fluency pass

OS, in the morning: "I want to wrap up the German edition (as translation of 2.1) today and don't expect further
changes"; then "yes start it now" for the book-wide fluency pass, and decisions on the 12 open items.

- **English 2.1 edits carried over** (translator, Opus 5.5 high, 10:50–11:35, $8.46): the 13 number-heavy passages,
  OS's three follow-ups (0.1, 7.2, 11.3) and `\pm\nobreak`; 18 passages in 15 files, rewritten as German where the
  German sentence was built differently. 13 chapter gates passed, pages unchanged (`checks/v21_changes.md`, second set).
- **OS's decisions** (editor, 11:07–13:40, $8.25; `checks/decisions_2026-11-24.md`): 1, 2 and 5–12 as recommended;
  4 German paths in the instructors' note, the copyright page keeps the 2.1 DOI.
  Fig. 1.6 and the P4 rule had been done on 2026-11-23. While OS read the German preface, two more items came up and
  he approved them: "Version~2.0" was typed by hand in "Zur deutschen Übersetzung" (now `\opchemversion`, prints
  2.1), and the checking sentence now names the fluency check. OS: "let's [not] mess up the version numbers in the
  frontmatter … it would [be] a mistake creating a 3h delay". The editor never wrote its DONE line, although every
  chapter it touched had passed; the orchestrator closed the file at 13:10 so that the waiting fixers could start. A
  trial whole-book print by the editor (730 pages) showed "Version 2.1" on the title page, the copyright page ("Deutsche
  Übersetzung von Version 2.1"), the preface and the translation note, with the same DOI throughout.
- **Fluency pass** (checker role 0.2 with the pronoun rule; four chapter leads, each spawning a fresh checker and a
  fresh fixer per chapter, all Opus 5.5 high; 11:07–14:45): **3,642 flags, 3,598 applied** (Ch. 0–6: 736/734;
  7–13: 1,017/1,005; 14–18, 26–27: 842/828; 19–25: 1,047/1,031). Not applied: 44, either "for OS" or failing the fixer
  rules (ambiguous pronoun, changed meaning). Every chapter gate passed; pages unchanged except Ch. 10 (36 → 37) and
  Ch. 25 (29 → 30). The pilot's estimate of 2,300 was low: Chapter 10 turned out to be one of the cleaner chapters
  (should-fix share of paragraphs 7.5–32 % across chapters, pilot 18 %). Cost: 27 checkers $214.79, 28 fixers
  $37.79, four leads $20.84. A concurrency limit of 20 agents held one
  lead's checkers back about 40 minutes.
- From the leads' reports the orchestrator fixed two meaning errors: 26.2 "Hatten sich … begonnen …, so behielte" →
  "Hätten" (mixed moods), and 14.2 "als idealisiertes Wellenpaket" → "als Idealisierung eines Wellenpakets" (the
  English says the plane wave is the idealization of one).
- **OS's verdicts on the 44 "for OS" items** (`checks/fluency_for_os.md`): "everything looks good (I accept proposed
  changes)", including the colon in figure legends book-wide ("Durchgezogene Kurve: Adiabate", about 27 captions) and
  "katalytische Leistungsfähigkeit" in the term base. He asked for a check of "gestrichelt": the web fetcher got 404s
  from Duden and Wiktionary; DWDS ("stricheln": "etw. durch (kleine) Striche darstellen, zeichnen", example "eine
  gestrichelte Linie") and OS's own search confirm it. An editor is applying the verdicts now ($5.96 so far).
- English items for a later 2.2, found by the German checkers: misleading appositions in 3.2, "reaches at most" in
  6.4, "the Nernst slope" for the z = 2 value in 9.2, typed precision figures in the 9.2 solutions, ambiguous
  wording in 13.3, 14.4, 22.3 and 23.x (`checks/fluency_for_os.md`).
- The German side of today so far: about $296 in agents, orchestrator
  $8.59 since 10:45. Next: the final German whole-book build and gate (about 2¼ h), then the tag `v2.1` on the
  commit with the final German sources (OS: "Yes, tag tonight").

## 2026-11-24T18:56:41 ET: German 2.1 finished and tagged; Spanish prepared for the full run; an English-leftover check
- For-OS fixer (Opus, 2 h 20 min including 19 chapter builds): every accepted for-OS proposal applied (ch02, 04, 12,
  13, 15, 17, 19, 21, 22, 23, 25, 26, 27); the legend colon book-wide (21 captions, 54 entries; where a caption already
  had an introductory colon, that colon became a period so no sentence has two); term base "katalytische
  Leistungsfähigkeit"; stil_de.md §7 the colon rule. Left for OS's eye: ch13_04:392–393 (entry already ends in a colon).
  Record `translations/de/checks/for_os_applied_2026-11-24.md`; all 19 chapter gates passed.
- Final German book: print 87 min, HTML 44 min, gate passed: 730 pages, PDF/UA-2 PASS, axe 972 runs 0 violations,
  reflow FAIL 0 (OVERHANG 7), numbers 0 problems in 331 files, English fallbacks 0; version lines read 2.1 and the
  translation note "Deutsche Übersetzung von Version 2.1 der englischen Ausgabe". Three overfull boxes: Table 8.3 on
  p. 188 (4.0 pt) and two data-card rows on pp. 592 and 595 (under 1 pt); OS: "Leave them". Commit b8488677, tag
  `v2.1` on it (not pushed); PDF in `releases/OpenPChem_de_v2.1_2026-11-24.pdf`.
- OS noticed English chapter titles and opener text in the Spanish pilot PDFs (14.1, 25.1): the pilot never translated
  the openers, and a chapter gate lists English fallbacks without failing (only -Book fails). OS: "Checking for missed
  translation should be a workflow step". Now: every Spanish gate fails on any fallback, and a scanner
  (`tools/english_left.py`, three or more English function words per sentence; lang="en" spans skipped) runs on the
  PDF text, HTML, alt texts and long descriptions and fails on hits not in a reviewed allowlist. Tested: the pilot's
  opener found (26 hits, 0 false alarms), 10.4 clean. On the German book: 118 hits, all intended (the data-source list,
  whose English notes the book states it keeps; license quotes in the image credits; one Thurston quotation in a 4.3
  alt text); headings and figure words clean.
- Spanish: OS decided items 7 (energía libre de Gibbs), 9 (joule, watt; julio, vatio named once) and 13 (semivida;
  tiempo de vida media named once); for the other 22 open items "I trust you": recommendations adopted. OS ran the three
  pilot PDFs through ChatGPT: 19 items, register fine, five patterns
  (calqued verbs, misidentified referents, incomplete translation, imprecise terms, ambiguous quantitative phrasing);
  at least four start in the English wording (English 2.2 list). Summary `translations/es/checks/review_pilot_gpt.md`.
  One setup agent (Opus, 17 min): term base 0.3 (679 of 1018 approved; 0 wait on OS, 51 on a native reviewer), rules
  0.4 with R43d–g from ChatGPT's patterns, a combined Spanish checker (fidelity, language, fluency; opener, strings,
  alt texts, data cards included), fixer and build roles, translator v2 (whole chapter, opener first), and the run
  brief. Commit 6a96b512.
- Paper numbers (OS asked): since Nov 11 about 23.2 billion tokens and about $8,900 API-equivalent across all
  project transcripts; German edition about $1,400 and about 104 agent-hours; weekly usage 16% now.

## 2026-11-25T00:05 ET: Spanish edition: all 28 chapters and the front matter translated, checked, fixed and gated overnight
- OS: "start the spanish translation now" (20:05). Source English 2.1, `book/src` at 0130b9a0 (identical at tag v2.1);
  term base 0.3, rules 0.4, glossary 0.3 frozen at 6a96b512. Plan from the setup brief: per chapter translator (whole
  chapter, opener first) → build and gate → combined checker (fidelity, Spanish, fluency; alt texts, long descriptions,
  data cards and generated text included) → fixer → build and gate → commit. One infrastructure agent built the
  whole-book Spanish build, back matter, cover and index in parallel.
- Every chapter finished between 20:40 and 00:04; each passed all seven gate checks at its final build (PDF/UA-2 with
  /Lang es, axe 0, reflow FAIL 0, numbers, labels, 0 English fallbacks, 0 English left). The new gate checks 6 and 7
  (OS: "Checking for missed translation should be a workflow step") never had to stop a chapter at the end.
- Flags: 1,173 over 28 chapters and the front matter (about 42 a chapter; German fluency pass for comparison: 3,642),
  21 of them errors, none changing a number; the rest should-fix and suggestions, almost all applied. Typical errors: a
  phrase that reverses a relation ("menos para el helio" = "except" for "least for"; "lentitud despreciable" for
  "negligibly slow"; a slope "mayor" for a steeper negative one; OH attacking with its hydrogen), a clause attached to the
  wrong noun, an alt text that says "on a line" for "above it". The pilot sections (10.4, 14.1, 25.1) were redone from
  2.1 with their openers; most pilot findings did not recur, a few did in new sections (fixed).
- Rules learned during the run and added to the translator role (2.1) as they came from checkers: value and condition
  separated in prose (R43d), "en un factor de" only for x > 1, placement of *solo*, que/lo/la after a list of nouns,
  defined terms not as everyday words, masculine Δ and K, gas names in words in alt texts and long descriptions, box names
  in quotes, *rapidez* never for a rate, no "en equilibrio" for "poised", grep your own chapter against every rule.
- Term rows added by the orchestrator (all OPEN for the native reviewer): balanceada (ajustada named once), densidad
  molar, concentración molar, tendencia a escapar, ecuación diferencial de velocidad (vs ley de velocidad), mean square /
  rms, SALC "adaptada a la simetría"; scope notes for valor absoluto, celda, rendimiento, disolución, émbolo, alrededores.
  Rulings: equivalents named only at a `\term`; volt and ampere as SI names; no semester counts (OS's German P2).
- Detours: builds were the bottleneck. Translators waited up to 20 minutes for one of two, then four, then six build
  slots (mkdir locks), while the machine sat at 14–33 % load because agents hold a slot through the whole gate. Four
  translators and one fixer gave up after 20 minutes; the orchestrator built those through a queue script
  (`tools/slot_build.ps1`). Tool fixes: numbers_es read quantum-number pairs (1,2) as decimal commas (fixed: pairs the
  English also has are not); LaTeXML's English "In …" tooltips and "Solution of" titles in the HTML (now "En …",
  "Resolución de"); one empty agent started by mistake, stopped after 4 seconds.
- Infrastructure (9ab7517f): -Book build and gate, constants, "Subíndices del inglés", "Variantes regionales" (244 pairs),
  data collections, credits, cover, index base forms and "véase" entries. Two-chapter book test: everything passes but
  axe on the variants page (landmark-unique), fix built in but untested.
- Running at 00:05: a book-wide consistency pass (equivalents named once in book order, the late rules in early chapters,
  back-matter strings, subscripts table, computed number words, titles table, English 2.2 list) and a rehearsal
  whole-book build (es_book_rc). Then the final build and gate, the build-and-accessibility read of the whole book, and
  the report to OS.
- Cost so far: 89 Spanish agent runs, about $764 API-equivalent (ledger run es-full); weekly usage 16 % → 47 %.

## 2026-11-25T06:00 ET: Spanish 2.1 book built and gated (710 pages)
- Book-wide consistency pass (Opus, 28 min): equivalents named once in book order; box names quoted in 90 places;
  masculine Δ/K in 19 more; back-matter "densidad molar"; subscripts table and R45 +10; a word placeholder for counts
  the English script computes (8 strings); titles table (858 rows); English 2.2 candidates (141). Rehearsal book build
  stopped after 12 minutes because the pass changed its sources.
- First book build (00:16–02:58): gate passed (PDF/UA-2, axe 0 in 976 runs, reflow 0, numbers 0, labels 2,010/0,
  fallbacks 0, English left 0), 712 pages. The whole-book read (Opus, 19 min) still found 22 flags, among them one error
  no gate saw: English values written 15{,}000 printed "15,000" in 12 places, which a decimal-comma reader takes as
  fifteen (es_values.py matched only a bare comma). Fixed, with a new gate step (digit_groups_es.py). Also 16 figure
  labels made too long by Spanish, index base forms, a page-vii overflow, and the variants page promising more "véase"
  entries than the index has (reworded). es_values.py had never been tracked (a .gitignore pattern es_*.*); now it is.
- Final build (03:35–05:55): GATE PASSED, 710 pages, two overfull lines under 1 pt (data cards, as in German).
  PDF in releases/OpenPChem_es_v2.1_2026-11-25.pdf. Report to OS: translations/es/checks/report_to_os_2026-11-25.md.
- Whole Spanish run: 94 agent runs, about $795 API-equivalent, 48 agent-hours; weekly usage 16 % → 48 %. From OS's
  "start the spanish translation now" (20:05) to the gated book: about 10 hours.

## 2026-11-25T10:52 ET: 2.1.1 started: Spanish-only items, caption passes, back-matter gate hole
- OS's go for the 2.1.1 run at 10:45 (`process_diary_v2.md`, same stamp). Four translation agents (Opus 5.5 high) run
  while the English edits are still in sandboxes: ES-A Spanish 0–13 and ES-B 14–27 (T01–T10, L01–L18, N05, N12, N14,
  the four Perplexity phrases, the regional neutralizations, Hund's pronunciation, the 20.2 code comments, a grep-led
  calque pass, the caption pass); ES-X the Spanish and German back matter (E01, the English connecting prose in the
  data references and the gate hole that let it through, L17), R38 softened to a preference, the term base rows; DE-C
  the German caption pass. Brief `work/v211/translation_passes.md`. The English changes are carried into both
  translations afterward, then one checker per language reads every changed passage.
- **12:22 ET, ES-X done** (back matter and gates, Opus 5.5 high, 10:51–12:21): E01 (the doubled "matraz | balón" row,
  variants 244 → 243); Spanish connecting prose for all 70 data-source entries (`backmatter/strings_sources.py`),
  original titles, quotations and database names in their own `\en{}`, digits, authors and URLs unchanged and checked;
  the gate hole closed (no whole-entry `\en{}`, the English-left check reads the source lines; a source missing from
  the table stops the build). German had the same hole: its 69 English source entries are covered by the book's
  stated decision and now carry a language tag (`\engl{}`); the one entry that cites no document (the H⁺(aq)
  convention) is now German; the German check reads every line with the English spans removed. L17 reworded. **R38**
  in `estilo_es.md` softened: asumir, aplicar a, rango, tasa and en base a moved from "wrong sense" to "house
  preference" (the review's evidence from the DPD and Fundéu; OS left the Spanish details to Claude). Term base row
  desplegamiento (1025 → 1026). Gates: Spanish book test with back matter PASSED, German back-matter test PASSED,
  pages unchanged. Left for OS: whether the 69 German source notes should be translated too (the book says they stay
  English).
- **16:03 ET, translation passes done; carry-over running.** ES-A (Spanish 0–13) and ES-B (14–27): T01–T10, L01–L18,
  N05, N12, N14, Hund, the 20.2 code comments, the Perplexity phrases, calque pass (23 + 37 changes), caption pass (109
  of 141 and 121 of 134 captions), every chapter gate passed; Spanish Chapter 22 grew 26 → 27 pages (cause being traced
  by ES-C3). ES-B's HTML build of Chapters 21–23 hung at 12:59 with zero CPU in LaTeXML (loading kvsetkeys.sty); the
  orchestrator found it on the hourly check at 14:49, stopped it, and the rerun passed: about 1¾ h lost on that branch.
  DE-C (German captions): 260 of 275 rewritten by stil_de.md §7, semicolons 259 → 21, median longest sentence 29 → 21
  words, pages unchanged (730). A check of every number list the passes rewrote: one German and one Spanish caption
  (Fig. 17.6 axis reaches, "4,5, 15, 32") would be ambiguous with decimal commas; both captions are rewritten by the
  carry-over with a unit on each number. Two Spanish 24.3 titles that read as calques ("Cómo se olvida un pulso",
  "¿Con qué velocidad olvida un pulso la sustancia gris?") left for OS: titles are his. **OS accepted the extra page in
  Spanish Chapter 11 (20 → 21)**, relayed from the parent session: "Yes, accept it". Carry-over of the English changes:
  Spanish 0–8 (ES-C1) and 9–13 (ES-C2) done and gated, pages unchanged except Chapter 11; Spanish 14–27 (ES-C3, from
  15:45), German 0–13 (DE-C1) and 14–27 (DE-C2, from 16:03) running.
- **17:57 ET, 5.4 opener carried.** OS approved a late English change to the first sentence of 5.4 ("in every
  equilibrium it takes part in, whether it dissolves in a liquid, condenses, or reacts"; `process_diary_v2.md`, same
  stamp). German: „verhält sich in jedem Gleichgewicht, an dem es beteiligt ist, wie ein ideales Gas bei nur … bar, ob es
  sich in einer Flüssigkeit löst, kondensiert oder reagiert"; Spanish: "en todos los equilibrios en los que participa,
  tanto si se disuelve en un líquido como si se condensa o reacciona". Chapter 5 gates de_os54 and es_os54 running.
  **OS's 24.3 titles (Spanish)**, relayed from the parent session as a ChatGPT suggestion OS passed on ("that's from
  chatgpt"): subsection "Olvidar un pulso", example "¿Con qué rapidez olvida la sustancia gris un pulso?" (ES-C3 applies
  them).
- **17:58 ET:** the 5.4 change above is on hold (OS rejected that wording as well); the German and Spanish edits
  were reverted before any commit and the Chapter 5 gates stopped.
- **18:00 ET, 5.4 opener (OS's wording) carried.** German: „Kohlenstoffdioxid bei … K und … bar löst sich und
  reagiert wie ein ideales Gas bei nur … bar, als fehlte ihm ein Viertel seines Drucks." Spanish: "El dióxido de carbono
  a … K y … bar se disuelve y reacciona como un gas ideal a solo … bar, como si le faltara una cuarta parte de su
  presión." (commit 7d2fcdb7; Chapter 5 gates running).
- **18:46 ET, German and Spanish 2.1.1 sources final; book builds running.** Carry-over of the English changes:
  Spanish ES-C1 (0–8, 17 changes), ES-C2 (9–13, 22), ES-C3 (14–27, 56); German DE-C1 (0–13, 36), DE-C2 (14–27, 56);
  every chapter gate passed (German 13 print only, stopped to save time; the book gate covers it). Pages: Spanish
  Chapter 11 +1 (OS accepted) and 22 +1 (the caption pass; the chapter had filled its last page exactly); German
  Chapter 17 +1 (the taller six-panel Fig. 17.6), Chapter 7 expected back to 28 after a shorter caption. One
  independent checker per language and half read every changed passage, each rewritten caption against its English for
  meaning (a request from the parent session after the first Spanish checker found a caption that renamed an axis):
  Spanish 13 + 11 flags, 0 errors; German 5 + 12 flags, 1 error (the German caption pass had made both panels of the
  Chapter 12 flow figure relative to 1 bar, where only the viscosity is). All applied but three rejected or reworded
  with a reason (`work/v211/flags/*_log.md`). Checks that found something no gate saw: the N12 alt text that never
  reached the PDF (Spanish build now stops on string errors), a bare decimal list in the Fig. 17.6 caption that the
  decimal-comma editions would print as "4,5, 15, 32" (both translations now give each reach its unit). Word choices for
  a native reader, listed in the known issues: Spanish *parámetro de carga efectiva*, "3p_z, en corte", *núcleo ajeno al
  grupo*; German „Parameter der effektiven Ladung", „3p_z, geöffnet". Spanish book build from 18:28, German from 18:46.
- **19:48 ET, Spanish comma edition started early.** Usage 60 %, and the machine (22 logical processors) ran at about
  25 % with three book builds (English, Spanish point, German): the slow LuaLaTeX passes of a 700-page tagged book are
  single-threaded, so a fourth build costs little. The comma edition (`build_es.ps1 -Book -Comma`, its own tree
  `build_comma\`) therefore runs now beside the point edition instead of after it.
- **20:15 ET, HTML layout and the Spanish cross-link.** Asked where the Spanish HTML editions live, OS left it to
  Claude ("you suggest"). Proposed and built in:
  one site, one folder per edition, English at the root (the address the books print), German `de/`, Spanish
  `es/` (decimal point) and `es-coma/` (decimal comma). The Spanish start page now names its decimal marker and links
  the other edition with a relative path (`postprocess_es.py`, `edition_link`), tested on copies of the start page in
  both modes; both Spanish book builds were still in their print passes, so their HTML gets it.

## 2026-11-26T00:25 ET: German, Spanish and Spanish-comma 2.1.1 built and gated

- **German** (build 18:46–22:31, gate to 23:01): GATE PASSED. 731 pages (2.1: 730; the six-panel Fig. 17.6), PDF/UA-2
  PASS, `/Lang` de, no undefined references, 3 overfull boxes; HTML 243 pages, axe 972 runs 0 violations, reflow FAIL 0
  with 7 overhangs, numbers 331 files 0 problems, 0 English fallbacks. Saved as
  `releases/OpenPChem_de_v2.1.1_2026-11-25.pdf` (read-only; SHA-256 starts 4f0973ee).
- **Spanish, decimal point** (build 18:28–22:30, gate to 23:02): GATE PASSED. 712 pages (2.1: 710; Chapters 11 and 22),
  no undefined references, 2 overfull boxes; HTML 244 pages, axe 976 runs 0 violations, reflow FAIL 0 with 6
  overhangs, numbers 337 files 0 problems, 0 English fallbacks. `releases/OpenPChem_es_v2.1.1_2026-11-25.pdf`
  (SHA-256 starts aef50c1a).
- **Spanish, decimal comma** (restarted after the Chapter 3 TikZ fix; gate passed 00:22): the same counts as the point
  edition, numbers checked in comma mode. First release of this edition:
  `releases/OpenPChem_es-coma_v2.1.1_2026-11-25.pdf` (SHA-256 starts 54a6093b).
- All three start pages carry the edition links (checked in the built HTML): German to English, Spanish and
  Spanish-comma; each Spanish edition names its decimal marker and links the other one, then English and German.
- A page-by-page text diff against 2.1 (`work/v211/pdf_diff.py`) shows 595 of 731 German and 617 of 712 Spanish pages
  changed: the caption pass touched nearly every chapter and the added pages shift the rest, so it says nothing a
  reader of single pages would not; the chapter checkers (DE-K1/K2, ES-K1/K2) had already read every changed caption
  for meaning, and no further whole-book read was run.
- Cost of the translation side of 2.1.1 (16 agents, `ledger/translations.jsonl`, run v211): $185 API-equivalent;
  the orchestrator ($42 for the whole run, all editions) is in `ledger/v2.jsonl`. Weekly usage 61 % at 23:15.
