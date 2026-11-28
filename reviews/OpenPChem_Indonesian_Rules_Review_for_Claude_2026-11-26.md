Redacted copy: personal, account and planning details removed.

# OpenPChem Indonesian pilot rules: independent review for Claude

Review date: November 26, 2026. Scope: a read-only review of the Indonesian rules package before translation. This review evaluates Indonesian independently; shared numbering with the Chinese pilot does not make Chinese language conventions applicable.

**Recommendation:** revise the author/reader pronoun rule and the protected-number contract before giving these instructions to translators. Correct the spelling rule for *pun*, reconcile the term and string contracts, and tighten evidence labels. The principal Indonesian choices—decimal comma, *Kimia Fisik*, *tetapan*, *reaktan*, *suhu*, *orde satu*, and *grafik Arrhenius*—are defensible provisional choices. This review does not recommend replacing them wholesale.

## 1. Material reviewed and limits

Authoritative package for this review:

- ZIP: `translations\id\checks\OpenPChem_id_rules_for_review.zip`
- Final ZIP size: 114,273 bytes.
- Final ZIP SHA-256: `2b933bcc38e2c22e7f1b1b593fcbda0f5328faa33f0501c55588123351e4f030`.
- Package README version: 0.1, November 26, 2026, 10:23 ET.
- Final safe extraction: `review-workspace\tmp\id_rules_review_final_2026-11-26\OpenPChem_id_rules_for_review`. Member paths were checked for traversal, absolute paths, drive syntax, and symlinks before extraction.

All eight included Markdown documents were read in full. The final archive supersedes the earlier 108,196-byte ZIP (SHA-256 `49fceca03ddad972ff878393fe1ea5eb7d89fd7d197fbe4b76fba9770451a12b`): README changed and the verification report was added; the other six documents are byte-identical. The following abbreviations point to the final extracted snapshot, so line references remain tied to the reviewed ZIP:

| Key | File | Lines |
| --- | --- | ---: |
| S | [style_id.md](<review-workspace/tmp/id_rules_review_final_2026-11-26/OpenPChem_id_rules_for_review/style_id.md>) | 528 |
| T | [termbase_id_pilot.md](<review-workspace/tmp/id_rules_review_final_2026-11-26/OpenPChem_id_rules_for_review/termbase_id_pilot.md>) | 428 |
| G | [strings_glossary_id.md](<review-workspace/tmp/id_rules_review_final_2026-11-26/OpenPChem_id_rules_for_review/strings_glossary_id.md>) | 336 |
| Q | [questions_id.md](<review-workspace/tmp/id_rules_review_final_2026-11-26/OpenPChem_id_rules_for_review/questions_id.md>) | 154 |
| RN | [research_norms.md](<review-workspace/tmp/id_rules_review_final_2026-11-26/OpenPChem_id_rules_for_review/research_norms.md>) | 401 |
| RT | [research_terms.md](<review-workspace/tmp/id_rules_review_final_2026-11-26/OpenPChem_id_rules_for_review/research_terms.md>) | 457 |
| V | [verify_result.md](<review-workspace/tmp/id_rules_review_final_2026-11-26/OpenPChem_id_rules_for_review/verify_result.md>) | 109 |
| README | [README.md](<review-workspace/tmp/id_rules_review_final_2026-11-26/OpenPChem_id_rules_for_review/README.md>) | 17 |

The final ZIP includes the independent agent's `verify_result.md`: **39 correct, one acceptable, zero wrong in 40 sampled rows**. Its evidence and statistical claims are assessed in IDR-07. The live repository's [verify_sample.md](<translations/id/termwork/verify_sample.md:3>) was also consulted: it specifies seed `20261126` and a 100-row sampling frame. That sample file and the separate Indonesian pipeline report are outside the ZIP.

The source pin is correct: annotated tag `v2.1.1` dereferences to `8ae614574490fb525e15ec30a0603016ebf1a7ea`. The last source commit is `8d38a3d3b03c3be837633562ebb39fc316ee7060`. Repository HEAD at inspection was `87c6a09f73717b9dd4a415cd2623a0d862f9fdaa`; there were no committed differences from the pinned source in `book/src` or `book/compute/ch10/ch10_04.py`. Selected English source and Indonesian implementation files were read, together with CLAUDE.md and the five shared specification files. No applicable AGENTS.md was found along the inspected paths or in the repository inventory.

No source, translation, specification, release, or build file was edited. No build, installation, native-speaker consultation, listening test, or visual inspection of a finished Indonesian edition was performed. The only deliverable write is this report; extracted scratch files were retained.

## 2. Priority findings

P1 means change before translation starts because the instruction can systematically change meaning. P2 means repair or explicitly resolve before accepting the pilot. P3 means a documented house choice or a focused editorial/native-reader decision. These priorities describe the rules package, not defects observed in a finished translation, which does not yet exist.

| ID | Priority | Finding | Classification |
| --- | --- | --- | --- |
| IDR-01 | P1 | *Kita*, *kami*, and reader address must follow source participants | Definite source-fidelity conflict |
| IDR-02 | P1 | Protect identifiers and distinguish quantity localization from digit preservation | Missing contract and verification gap |
| IDR-03 | P2 | Correct *pun*, clitic example, and the unresolved *tumbukan* break | Definite spelling defects / available norm |
| IDR-04 | P2 | Remove ambiguous alternatives from the quantitative “Use” column | Internal safety inconsistency |
| IDR-05 | P2 | Preserve the source's full AAAS institution name | Definite source/termbase mismatch |
| IDR-06 | P2 | Remove distinct concepts from “true synonym” cells | Definite schema/concept errors |
| IDR-07 | P2 | Re-audit “verified” statuses and make evidence reproducible | Evidence/status inconsistency |
| IDR-08 | P2 | Reconcile examples, English exceptions, and rule precedence | Operational contradictions |
| IDR-09 | P2 | State actual alt-text and index acceptance contracts | Implementation readiness gap |
| IDR-10 | P3 | Label SI/EYD/house typography accurately | Attribution and precision fixes |
| IDR-11 | P3 | Refocus native review and update newly sourced terms | Editorial decision / additional evidence |

### IDR-01 — Scope inclusive *kita* to shared reasoning; allow exclusive *kami* in author history

**Locations:** S R10, lines 65–69; S R11, lines 70–74; S decisions line 519; Q line 123; RN lines 187–200 and 349. Compare [English preface](<book/src/frontmatter_preface.tex:2>), especially lines 55–74 and 89–94, and [Changing this book](<book/src/frontmatter_instructors.tex:8>), especially lines 8–12 and 68–76.

The rule correctly recognizes the inclusive/exclusive distinction but applies the wrong universal conclusion: “We is kita, never kami.” The English preface explicitly annotates its *we* as the two authors. Its account of wanting to test AI authorship and first writing specifications describes the authors' past work, not work performed by the reader. Translating that narrative as *kita* changes who did the work. The same preface also contains shared or reader-facing statements; context must decide each case.

Similarly, “Running text never addresses the reader” is too broad for the authorized front matter. The source tells readers that they can rebuild the book, describes their fork, and says “the book you are reading.” Removing all such address would conflict with R37's content preservation. Chapter exposition can retain the intended impersonal register without imposing it on these passages.

**Proposed replacement for R10:**

> Use *kita* for author-and-reader reasoning. Use *kami* where “we” refers to the authors or production team and excludes the reader, particularly in the preface's history of making the book. Resolve the participant set from the paragraph and source context. A passive recasting is acceptable only if it preserves relevant agency. Do not enforce a global replacement of “we.”

**Proposed addition to R11:**

> The restriction on direct reader address applies to ordinary chapter exposition. Preserve reader address present in the front matter, adaptation instructions, headings, exercises, Your turn, and Try it; use *Anda* where appropriate.

For example, the author's “First, we wrote a specification” can become *Pertama, kami menyusun spesifikasi …*; a shared calculation can use *kita*. These are proposed working examples, not native-approved final prose. A language-agency journal article specifically explains why English *we* must be resolved as inclusive or exclusive from context: [Rachmawati, Madah 3(2), 2012, pp. 134–135](https://madah.kemendikdasmen.go.id/index.php/madah/article/download/24/19/68).

**Check after revision:** annotate every *we/our* occurrence in the preface with its participant set before translation; compare every direct *you/your* address in the instructors' page against the Indonesian.

### IDR-02 — Add an explicit protected-identifiers contract and a front-matter numeric audit

**Locations:** S R1, lines 31–36; R15–R16, lines 116–127; R27, lines 160–163; R49–R52, lines 336–357. Implementation: [numbers_id.py](<translations/id/tools/numbers_id.py:21>), lines 21–22 and 38–51; [English copyright page](<book/src/frontmatter_copyright.tex:25>), lines 25–27 and 47–58.

R1 protects scientific values but does not explicitly separate them from identifiers. A literal reading of “every number through num/SI/val” together with decimal localization could turn a model or software version into a decimal-comma quantity. The pilot already contains `Claude Opus 5.5`, `CC BY 4.0`, `WCAG 2.1`, `PDF/UA-2`, `ISO 14289-2:2024`, version `2.1.1`, URLs, DOIs, and numbered filenames. The code exempts many such strings, but the translator-facing rule should state the same contract. Exemption from checking is not preservation checking.

The numeric checker also explicitly checks only `\val` keys in front-matter files. It cannot substantiate a general claim that every literal number there survived. The front matter includes literal dates, page counts, elapsed simulation time, image width, and institution/model history as well as identifiers. This is a current verification limitation, not evidence that Indonesian outputs have already corrupted those values.

**Proposed addition to R1:**

> Localize the display of quantity values, not identifiers. Keep model and software versions, release tags, commit hashes, DOIs, URLs, license and standard identifiers, file paths, command names, registry keys, labels, anchors, and chemical/isotope identifiers exactly as in the English source. Do not pass these identifiers through numeric localization. Preserve all other literal source numbers and their meaning; use quantity markup where required for localized display. Translated visible labels do not rename internal IDs.

In particular, keep `Claude Opus 5.5` and `CC BY 4.0`, while a quantity entered as `\num{0.5}` displays `0,5`. Keep the `prc-…` and `chl-…` targets when visible P/C labels become L/T. The documented formula exception also needs to be explicit: the `4` in `CH4`, unit exponents, and the `1` in `1/T` are not freely localizable data values.

**Acceptance check:** compare a protected-token inventory and literal numerical facts across all pilot front matter, rendered text, metadata, and HTML attributes. Include examples of versions, standards, DOI/URL paths, numbered source paths, `CH4`, carbon-14, and quantity `0.5` in the checker fixtures. Do not broadly run a punctuation replacement over text or attributes.

### IDR-03 — Repair three Indonesian spelling instructions

**Locations:** S R28, lines 167–172; T introductory example, line 15; S R33, lines 186–189; RN lines 138–144. The pipeline report's lines 104–109 document its current *tum-bu-kan* result.

1. **The *pun* rule is wrong.** EYD V makes the particle separate by default, including constructions such as *apa pun* and *sekali pun*. Only listed conjunction forms are joined; current EYD lists fourteen. “Joined except when it means also” is not an adequate substitute for the rule. Replace that clause with: “*-lah, -kah,* and *-tah* attach; the particle *pun* is separate, except in the conjunction forms listed by EYD V.” Link the actual list instead of inventing a semantic shortcut. [Official EYD V: Partikel](https://ejaan.kemendikdasmen.go.id/eyd/penulisan-kata/partikel/).
2. **Do not demonstrate clitic attachment with `tetapan laju-nya`.** Use *tetapan lajunya* if that is the intended referent, or recast as *tetapan laju itu*. A metalinguistic boundary notation must be labeled as such and must not look like approved running spelling. [Official EYD V: Kata Ganti](https://ejaan.kemendikdasmen.go.id/eyd/penulisan-kata/kata-ganti/) attaches *-nya* to the preceding word.
3. **The *tumbukan* boundary need not remain an evidence-free native vote.** EYD's affixed-word rule separates an unchanged base from its affix. For *tumbuk + -an*, specify *tum-buk-an* as the normative morphology-based break and provide the necessary exception to the patterns. A global pattern that protects verb suffix *-kan* cannot distinguish it from a base ending in *k* followed by *-an*. Keep a native typographic read as a practical check, but do not present both results as equally supported by the cited norm. [Official EYD V: Pemenggalan Kata, §2](https://ejaan.kemendikdasmen.go.id/eyd/penulisan-kata/pemenggalan-kata/).

For the fidelity examples in R44.1, *tidak satu pun …* is also a clearer illustration of “none” than relying on the scope of *semua … tidak*.

### IDR-04 — Make the quantitative “Use” column unambiguous now

**Locations:** S R46, lines 290–320, especially 298–304; Q lines 132–133; G constant label line 302.

The rules identify the right risk but retain *menjadi n kali lebih cepat* and *naik dua kali lipat* in the permitted column. The first is allowed only if “nothing reads it as n + 1,” a condition a translator or automated checker cannot establish. The native questions explicitly leave the second unresolved. These alternatives are unnecessary because the same table already supplies direct ratio forms.

**Proposed actions:**

- For a factor-of-n change, use *nilai k menjadi n kali nilai semula* or *lajunya menjadi n kali laju semula*.
- For doubling, use *menjadi dua kali nilai/laju semula*; retain *penggandaan* only in a context with a clear referent.
- For the A/B question, use *tentukan rasio A terhadap B*. Remove the awkward alternative *tentukan berapa kali B nilai A*.
- Keep *bertambah sebesar d* for an amount and *menjadi x* for a final value.
- Narrow the prose warning about *hingga/sampai* to ambiguous change-by/change-to constructions. It should not forbid the table's own natural *dari a sampai b* ranges or imply that *sampai* is always wrong with quantities.
- Have the native editor polish the constants label for a tenfold change, with the fixed interpretation that K changes by a factor of ten. A possible explicit draft is *Energi per perubahan K dengan faktor sepuluh*.

These revisions remove an acknowledged ambiguity without requiring a judgment about which ambiguous expression a particular speaker happens to prefer. Preserve source variable bindings and placeholder values while recasting.

### IDR-05 — Do not replace the full institution name with an unexplained AAAS acronym

**Location:** T F, line 374. Source: [frontmatter_authors.tex](<book/src/frontmatter_authors.tex:37>), lines 37–39.

The termbase calls the source “Fellow of the AAAS” and prefers *Fellow AAAS*. The actual pinned English says “a Fellow of the American Association for the Advancement of Science,” without introducing AAAS. The proposed row silently removes the institution's name and introduces an acronym, contrary to R37.

**Action:** correct the source-key description and retain the full official institution name. For example, preserve `\en{American Association for the Advancement of Science}` upright, while the treatment of *Fellow* follows the chosen title/foreign-word rule. Do not add an acronym or replace the full name unless the editor explicitly changes that content. The same source-based check should cover the professorship, award, and institution names rather than relying solely on shortened termbase keys.

### IDR-06 — Keep distinct concepts out of the true-synonym column

**Locations:** T D, line 262; T F, line 348; schema at T lines 16–19 and S R13.

- **Elementary charge:** *muatan elektron* is listed as a true synonym `[once: no]` of *muatan elementer*. The elementary charge e is positive; an electron has charge −e. Move this to “Context form,” with the distinction stated explicitly, or omit it. If a magnitude gloss is ever needed, it must say the magnitude of the electron charge. The preferred *muatan elementer* is correct. Because the synonym is marked `[once: no]`, this is a schema/concept defect, not a claim that the current strings print a negative elementary charge. [NIST CODATA 2022 chart](https://physics.nist.gov/cuu/pdf/wall_2022.pdf) distinguishes e from the electron charge-to-mass quotient −e/m_e; [NIST elementary charge](https://physics.nist.gov/cuu/Constants/Value/e.html) gives positive e.
- **Color-vision deficiency:** *buta warna* is in the true-synonym cell while that cell itself calls it “narrower.” That is inconsistent with the schema. Move any explicitly narrower or context-dependent term to “Context form,” or revise the scope note after a native/specialist check. This review does not assert that Indonesian *buta warna* necessarily excludes partial deficiency; its actual usage may be broad. The immediate defect is the package's contradictory classification.

Audit the rest of the synonym column by concept, including rows marked `[once: no]`. “Not printed as a synonym” limits immediate output risk but does not make a false synonym valid evidence for future translators or index generation.

### IDR-07 — Make “verified” mean the documented concept, and reconcile the blind-check sampling frame

**Locations:** T verification definition, lines 30–34; rows 154, 182, 272, 369; RT method lines 10–19 and 44–48; RT source list lines 398–432; V lines 39–78, 91–109; README line 17.

The distinction between approval and verification is useful, and the stated counts are mechanically correct. Some statuses nevertheless outrun the cited evidence:

- *Jari-jari Bohr* at T line 272 is “approved; verified,” but its stated support is a WP title. RT line 223 records PASTI's different preferred form *radius Bohr*. Under the declared verification rule, the stated evidence does not verify the selected exact form. Keep the house choice; downgrade verification or add a qualifying primary attestation.
- *… terhadap …* at T line 154 is verified using 641 occurrences in 24 groups, although RT line 341 counts this general preposition in all senses. That cannot alone establish the graph-axis construction. Cite actual graph sentences from the independently listed sources.
- *Tabung gas* at T line 182 is verified through generic *tabung* counts plus a functional judgment. Those counts do not establish the exact gas-container sense. One or more appropriate laboratory attestations would improve the row; otherwise retain provisional choice without claiming it met the stated bar.
- The combined *biofisika; ilmu material* row at T line 369 is locked. RT lines 194–195 give a relevant PASTI attestation for *biofisika*, but only a WP title and one source group for *ilmu material*. Split the row or separate verification statuses.

The table can keep sensible compounds without declaring them independently attested. A derived form or phrase may be approved on compositional grounds, but “built from verified parts” is different from an opened source using that whole form for that concept. The package already uses this distinction correctly in many other rows.

**Evidence repair:** for disputed or locked terms, record the exact URL/document version, page, a short contextual concordance, source type, and which form/sense it supports. Several corpus URLs currently contain `...` or a filename pattern; these are not reproducible citations. Also separate institutional diversity from source-group diversity: UI notes and UI slides can be separate sources without becoming separate universities. Do not infer classroom prevalence merely from undifferentiated word totals in curricula.

The norm/classroom framing also needs precision. RT line 203 records KBBI's mutual definitions of *tetapan* and *konstanta*, and RT line 312 records PASTI listing both *pereaksi* and *reaktan*. A dictionary cross-reference does not by itself declare its headword nonstandard. Describe these as standard alternatives with an edition preference, supported by relevant PASTI choices and usage, rather than implying that all rejected alternatives are language errors. This does not require changing the chosen *tetapan* or *reaktan*.

**Final blind-check result.** V now supplies useful independent checks of 40 selected preferred strings: 39 CORRECT, one ACCEPTABLE, zero WRONG. Its table counts agree. The reported two-sided Clopper–Pearson interval for zero wrong out of 40, 0–8.8%, is numerically correct under the stated binomial calculation; the upper endpoint is approximately 0.088097. This review does not dispute that arithmetic.

The population statement needs repair. V lines 91–92 describe a population of **100** approved/verified rows, whereas the final termbase has **106**. The live sample file independently specifies the same 100-row frame and seed `20261126`; the seed is known. A mechanical count shows exactly 100 locked rows in A–F and six in G. It is therefore plausible that the frame excluded the feature-label rows or predates their addition, but that explanation is an inference, not documented provenance. The final package does not establish the sampled frame's original ordering, snapshot/hash, or treatment of those six rows.

Record the frame explicitly—such as A–F only, if that was the design—with stable row IDs and its input hash/order, and state what was excluded. Alternatively, redraw against all 106 with documented provenance. Do not translate a binomial interval into an unconditional guarantee that “at most about nine” terms in the final population are wrong. Nor does this sample certify all 313 rows, provisional terms, synonyms, style rules, or finished prose. V itself correctly warns that the sample is easy and has no quantum/spectroscopy terminology. It is also an independent agent check, not native validation.

The verifier's ACCEPTABLE row 26 usefully recommends generic *tahap reversibel* in the termbase, with *satu* supplied when the source explicitly says a single/one step. Retain *satu* in the actual Section 10.4 single-step context. V row 20 correctly approves preferred *Muatan elementer*; that does not assess or cure the distinct *muatan elektron* synonym-cell problem in IDR-06. Likewise, a CORRECT verdict on *ilmu material* does not automatically meet this package's stricter exact-attestation definition of “verified.”

### IDR-08 — Reconcile normative examples and English exceptions before handoff

**Locations:** S R41, lines 242–244; T line 235; S R14, lines 103–112; T lines 130, 335, 346, 353; G lines 7–8 and 12.

1. R41's model instruction says *logaritma natural*; the termbase chooses *logaritma alami* and permits the former only once at its earlier definition. Replace the normative R41 example with *ambil logaritma alami kedua ruas …*. An instruction example is likely to be copied into the pilot.
2. R14 says rare English equivalents appear once and “never as the running term.” T line 130 nevertheless prescribes *daerah fall-off*, and T line 353 has *proses build (build)* with only the parenthetical copy marked `\en`. Define an explicit exception for retained technical/interface terms, or choose an Indonesian running equivalent. Avoid a first untagged English *build* followed by its duplicate gloss.
3. For GitHub labels, distinguish the exact interface label from a foreign word used as ordinary prose. State the chosen typography and language tagging once. `\en{…}` supplies language information; it does not itself supply italics. EYD italicizes unabsorbed foreign expressions while exempting foreign proper names. [EYD V: Huruf Miring](https://ejaan.kemendikdasmen.go.id/eyd/penggunaan-huruf/huruf-miring/).
4. State precedence across S, T, and G explicitly. G already says the termbase wins on lexical disagreements. Recommended contract: approved editorial decisions govern; the termbase controls lexical forms; S controls mechanics; G records exact implementation strings; any contradiction is resolved once and propagated to all three before copying values into code. The statements that OS has not yet decided and that rows await OS are consistent descriptions of pending editorial decisions.

Research proposals can legitimately differ from the decider's final choices. Do not treat every RN/RT alternative as an error. Label those files as evidence/history; translators should use the final reconciled S/T/G set.

### IDR-09 — Define the real alt-text, language, and index acceptance checks

**Locations:** S R58b, lines 481–483; R58e–g, lines 492–501; G lines 195–199; [run_id.py](<translations/id/compute/run_id.py:157>), lines 157–163; [index_forms.py](<translations/id/tools/index_forms.py:1>), lines 1–13 and 25–29.

- **Alt length:** S calls 150 characters the gate's hard maximum. The implementation warns above 150 and fails above `max(160, English_length + 10)`. Resolve whether 150 is an editorial target or a hard acceptance rule. Current proposed figure alts are all below 150, so this discrepancy does not invalidate them. Their filled lengths are 140, 140, and 135; G's second estimate is approximate. W3C recommends a brief alternative plus a fuller description for complex images; it does not establish this book's numeric character cap. [W3C complex-image guidance](https://www.w3.org/WAI/tutorials/images/complex/).
- **Index:** the promised English/synonym “lihat” entries are not implemented: the current tool intentionally writes empty files. This is already acknowledged in S, so it is a remaining acceptance task, not a newly discovered hidden bug. Add checks for canonical Indonesian entries, permitted inflections/reduplication, English and named-synonym references, destinations, duplicates/self-references, and equivalent PDF/HTML ordering. Define treatment of accents in foreign names and sorting of hyphenated/reduplicated headwords. A–Z is a sound base; it is not the whole indexing contract.
- **Languages:** keep `lang="id"` and PDF `/Lang (id)`. English spans should use their actual language, but proper-name tagging beyond WCAG's exceptions is a useful house preference rather than a universal requirement. Attributes and flattened accessible names cannot carry internal span-language changes, so tagging does not guarantee pronunciation. [W3C language declarations](https://www.w3.org/International/questions/qa-html-language-declarations), [WCAG 2.1 Language of Parts explanation](https://www.w3.org/WAI/WCAG21/Understanding/language-of-parts.html).
- **Speech:** current NVDA 2026.1 documentation explicitly lists Indonesian among its mathematics speech languages. Do not infer that Indonesian mathematics lacks declared support from an interface-language list or from the older eSpeak note. Equally, declared support is not a successful listening test of this PDF/HTML. [NVDA 2026.1 User Guide, Math Settings → Language](https://download.nvaccess.org/releases/2026.1/documentation/userGuide.html#MathSettings).

For actual pilot acceptance, record reader, version, browser/PDF viewer, voice, math settings, and observations for one decimal comma, one grouped number, a negative value, `ln[k/unit]`, the Arrhenius derivative, and a letter subscript. A smoke-build validator pass cannot substitute for those observations.

### IDR-10 — Keep the typography choices, but describe their authority and scope accurately

**Locations:** S R15–R22, lines 116–147; R28, line 167; R36, lines 210–216; G line 39; RN lines 98–115.

| Policy | Review disposition |
| --- | --- |
| Decimal comma | Keep. The official EYD examples use it; SI allows the marker customary for the language/context. [EYD: Tanda Koma, §12](https://ejaan.kemendikdasmen.go.id/eyd/penggunaan-tanda-baca/tanda-koma/), [BIPM SI Brochure, 9th ed., v4.01, §5.4.4](https://www.bipm.org/en/publications/si-brochure). |
| Thin-space grouping from five integer digits; four digits ungrouped; fractional digits ungrouped | Defensible scientific house style. SI permits space grouping and treats grouping as a choice. Clarify that “decimals ungrouped” means fractional digits, not that `12400.5` loses its integer grouping. The live print base already sets `group-digits=integer`; no rendered grouping defect is alleged. |
| `5%` | Defensible EYD/edition choice, but an explicit departure from SI's spaced percent convention. Do not call the entire unit style uniformly SI-compliant. BIPM §5.4.7 states the spacing distinction. |
| `200–300 K`, `1–3%` | Keep if the shared design requires it. EYD's current page displays the em dash as its *tanda pisah*; it does not specifically mandate the en-dash glyph claimed by analogy in R22. Label en dash plus one trailing unit as the book's convention. Prose range markers remain available. [EYD: Tanda Pisah](https://ejaan.kemendikdasmen.go.id/eyd/penggunaan-tanda-baca/tanda-pisah/). |
| Number–unit spacing, upright unit symbols, lowercase unit names | Keep. Say “unit symbols as in English,” not “SI symbols” when the examples include bar and L, which the current brochure classifies as non-SI units. BIPM §§4–5. |
| *molekul* in kinetic units | Keep as an explicit edition choice translating an entity label. Do not change the count-to-amount basis or insert Avogadro conversions. It is not an SI unit symbol. |
| Title case | Defensible book style using EYD's title convention. Do not present every heading or UI capitalization choice as mandatory national grammar. The function-word exceptions are useful. [EYD: Huruf Kapital, §21](https://ejaan.kemendikdasmen.go.id/eyd/penggunaan-huruf/huruf-kapital/). |

Explain also that authored prose uses Unicode punctuation, while a tested TeX configuration may intentionally contain `range-phrase={--}`. R28's blanket ban on TeX ligatures should not cause editors to “repair” protected configuration code from G line 39. Literal alt/long-description strings must still use literal Unicode where required by their pipeline.

### IDR-11 — Use the native editor for fluency and disputed choices, not already resolvable evidence gaps

**Locations:** Q Part B, lines 94–144; T lines 155, 197, 214, 227, 265, 354, 364; S titles at lines 369–390.

The planned two-hour review combines 105 provisional rows, style questions, twenty bundled questions, a whole section, and a preface. Prioritize a continuous read of the actual translated preface and Section 10.4, with cover/title/box labels beside their rendered context. Then ask the few decisions that materially affect repeated wording: *tetapan/konstanta*, speed terminology, *grafik Arrhenius* and its axis, fit/intercept/error-bar language, and the feature names. Use a separate small batch for less frequent or out-of-pilot compounds.

Additional primary evidence found in this review can reduce the “no source” queue:

| Term | New evidence and recommended disposition |
| --- | --- |
| *parsel udara* | BMKG's Sangia Nibandera **May 2026 bulletin**, printed p. 27 / PDF p. 32, defines this exact meteorological term. Add the attestation; it is not merely a gift-hamper calque guessed from memory. It may remain a native choice, but the “no source at all” characterization is no longer accurate. [BMKG bulletin](https://stamet-kolaka.bmkg.go.id/assets/dokumen/1781661521_b0d8da4dca449e28bb0d.pdf). |
| *hasil kali ion air* | The language agency's **1993 Kamus Kimia: Kimia Fisika**, printed p. 50 / PDF p. 59, gives this exact equivalent for “ion product of water.” This is historical official terminology, not proof of current classroom dominance. Prefer it when explicitly naming the product; keep the K_w definition and activity/concentration convention from Chapter 8. *Tetapan ionisasi air* also occurs in teaching, so this review does not label it intrinsically ungrammatical or a different numerical constant in every use. [Official dictionary](https://repositori.kemendikdasmen.go.id/2925/1/kamus%20kimia%20%3B%20kimia%20fisika%20%20-%20191h.pdf). |
| *kuadrat terkecil*, *berbobot* | ITB's 2024 Geodetic Computation course explicitly pairs Indonesian *prinsip kuadrat terkecil* and *kuadrat terkecil berbobot* with the English terms. This supports the method and weighting vocabulary, although not the exact phrase *garis kuadrat terkecil*. Ask the native reader whether a fuller label such as *garis hasil pencocokan kuadrat terkecil* reads better in prose; judge the short figure label in its available space. [ITB GD2202](https://six.itb.ac.id/pub/kur2024/matakuliah/50468). |
| *Kimia Fisik* | The actual ITB 2024 chemistry course inventory includes *Kimia Fisik* and *Praktikum Kimia Fisik*. This independently supports the selected title without imposing it as the only national form. [ITB Chemistry curriculum 2024](https://six.itb.ac.id/pub/kur2024/105). |

Focused native questions worth retaining:

- Is *Penurunan* natural as a numbered derivation label? Generic counts of *penurunan* include “decrease,” so do not treat the count as label validation.
- Does *Tetapan Laju yang Naik bersama Suhu* read naturally, or is wording built around *seiring kenaikan suhu* clearer? Does *Pemanasan Kecil* communicate a small temperature increase naturally?
- Does *Isi Buku Ini* suggest a contents list when the source heading introduces file/build architecture? Consider *Susunan Buku Ini* or another faithful heading.
- Are *diatak*, *anggaran halaman*, *cakupan oksigen*, and the other publishing/surface-science compounds natural in their actual sentences? A transparent dictionary derivation does not establish fluency.
- Is *laju rata-rata molekul* the preferred classroom expression? Preserve the scalar/vector distinction, but narrow the explanatory claim “mean velocity of a gas is zero” to the thermal equilibrium/rest-frame context; a gas with bulk flow need not have zero mean velocity.

Back-translations help the editor inspect emphasis. They do not validate Indonesian idiom. Conversely, *Kata Pengantar* need not be rejected merely because its literal back-translation is “foreword”; *Prakata* and *Kata Pengantar* are a publishing choice for this package, to be judged in Indonesian context.

## 3. Mechanical checks and resolved nonissues

These checks were performed without importing or running the build modules:

| Check | Result |
| --- | --- |
| Numbered rules | All 59 IDs R0–R58 present; no missing number |
| Termbase section rows | A 76; B 57; C 34; D 41; E 16; F 62; G 27; total **313** |
| Trap entries | **23** |
| Status cells | approved/verified **106**; approved/not verified **102**; provisional/native/verified **17**; provisional/native/not verified **60**; provisional/no source/not verified **28** |
| Summary arithmetic | 77 native provisional + 28 no-source provisional = **105**; 106 + 102 + 105 = **313** |
| Figure alt lengths after current numeric substitution | fig1 **140**; fig2 **140** with 200 and 1234; fig3 **135** |
| fig1-long numeric placeholders | #0–#13, each exactly once |
| fig2-long numeric placeholders | #0–#21, each exactly once |
| fig3-long numeric placeholders | None, matching its source |
| Bare data numbers after placeholders removed | None under the actual pipeline numeric regex |
| Blind verification table | 40 sampled rows: **39 CORRECT, 1 ACCEPTABLE, 0 WRONG**; two-sided zero/40 interval upper endpoint **8.81%** |
| Locked sampling frame | Current A–F **100**, current G **6**; V/sample describe **100**, requiring explicit frame reconciliation |
| UTF-8 replacement characters | None in the eight package documents |

The literal `4` in `CH4` remains in the first two long descriptions. The actual pipeline deliberately excludes formula digits, so this does **not** make those templates fail the “no hand-typed data number” rule. Refine the documentation's literal “zero typed digits” claim rather than deleting the chemical identifier. Likewise, fixed unit exponents and power-of-ten scales copied from source are protected formula material.

Other matters checked and **not** raised as defects:

- The generic “runs from y1 at T1 to y2 at T2” template is neutral (*berjalan*), not an imposed increasing trend. The specific fig1 line legitimately says *naik* from its colder-point y value to its warmer-point y value.
- Fig1's scatter description already specifies *dalam k*. It preserves the source's relative-k interpretation rather than silently claiming that a percent measures geometric distance on the ln k axis.
- Fig2's final ratio is correctly stated as the measured k divided by the k predicted by the line; “on the curve” is *pada kurva*. The source ambiguity is already flagged in Q Part C.
- The threshold-oriented wording for “more energetic collisions” is supported by the actual English paragraph in `book/src/ch10_04.tex`, lines 21–26, where collisions must supply sufficient bond-rearrangement energy. It is not a demonstrated mistranslation of this passage.
- R44 correctly protects Δ_rU° versus Δ_rH°, K versus K_c, rate versus rate constant, reaction progress versus extent, and the forward/reverse symbols. The [current IUPAC activation-energy definition](https://goldbook.iupac.org/terms/view/A00102) supports retaining the temperature-derivative definition and its local interpretation rather than treating every activation energy as a fixed barrier height.
- Keeping Latin scientist names, standard symbols, formula syntax, f/r subscripts, and original label targets is appropriate. Indonesian needs no transliteration layer for the ordinary names in this pilot.
- The current SI grouping setting is inherited from the shared style; this review did not find evidence for fractional-digit grouping corruption merely because R16 omitted a configuration key.
- The source, translation, and pipeline are appropriately described as not yet native-validated. Automated smoke results and the separately reported watermark contrast are evidence about those tests, not this review's visual or usability validation.

## 4. Concrete handoff to Claude

1. Correct IDR-01 and IDR-02 before translator prompts are issued. Add participant scope and protected-token rules to both writer and fidelity-checker instructions.
2. Repair *pun*, the clitic example, *tumbukan*, the AAAS source key, and the false-synonym cells. Simplify the quantitative table to direct amount/result/ratio forms.
3. Reconcile S/T/G examples and English exceptions. Preserve RN/RT as research history, clearly marked so their rejected proposals are not copied as final instructions.
4. Audit the challenged verification statuses with exact context citations. Reconcile the supplied independent verification report's 100-row frame with the final 106 locked rows, retain the known seed and sample, and revise its population claim; recount after changing statuses.
5. Copy the reconciled strings into the intended implementation only in the subsequent authorized implementation task. Check exact key coverage and placeholder preservation. Implement the documented index mapping before claiming its cross-references exist.
6. Translate the pilot, then perform the existing build gates plus a targeted front-matter literal-number/protected-token comparison, reference/anchor checks, actual visual QA, and one recorded Indonesian speech test. Recheck the cover subtitle and figure labels at their final sizes; text-length estimates are not layout validation.
7. Give the native chemist the continuous translated texts first, with the smaller decision list from IDR-11. Record the decisions by rule/row ID and propagate them once across rules, termbase, strings, and index forms.

This report proposes changes; it applies none of them to the edition.
