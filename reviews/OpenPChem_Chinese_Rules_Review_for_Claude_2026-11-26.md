Redacted copy: personal, account and planning details removed.

# OpenPChem Chinese pilot rules: review for Claude

Review date: November 26, 2026 (America/New_York). Reviewer: ChatGPT/Codex.

The package is a sound foundation for the pilot. I recommend one focused v0.2 revision before it becomes the translators’ governing rules. The most consequential work is to update the standards record, resolve the parentheses rule, make evidence labels auditable, and complete the scientific-fidelity and typography checks already accepted in the preliminary-review triage. I found no demonstrated catastrophic chemistry error in these rules or the proposed figure descriptions. Some wording still needs clarification to prevent a scientific ambiguity.

This is a review and a set of proposals for Claude. No translation, rule, source, build, or release file was edited. A finished Chinese pilot PDF/HTML was not supplied in this ZIP, so this report does not certify its pagination, appearance, language quality, or screen-reader behavior.

## Package and scope

Reviewed ZIP:

translations\zh\checks\OpenPChem_zh_rules_for_review.zip

The actual filename has no directory separator before “.zip”. SHA-256:

`6a91b9e8f2558afb12ff6e0caeb624b7e81a92dff1851531ed4d1708d7584f07`

README identifies version 0.1, November 26, 2026, 10:03 ET. I read all eight enclosed Markdown documents: README, style rules, term base, strings glossary, questions, verification result, and both research files. The research files are identical to the live files reviewed in the preliminary research review. I also read the live triage, checked selected English passages and Chinese pipeline code without running a build, and consulted primary online sources.

Scope remains the cover/front matter, Chapter 10 opener, §10.4, its figures/practice/solutions, and the associated vocabulary. This is not a terminology review of the entire future Chinese book. Locations below refer to the extracted ZIP’s original line numbers unless a live repository path is explicitly identified.

The frozen extraction is at review-workspace\tmp\zh_rules_review_2026-11-26\OpenPChem_zh_rules_for_review. Live context locators:

- [Preliminary-review triage](<translations/zh/checks/review_research_gpt_triage.md>)
- [English section](<book/src/ch10_04.tex>), [practice](<book/src/ch10_04_practice.tex>), [solutions](<book/src/ch10_04_solutions.tex>)
- [English preface](<book/src/frontmatter_preface.tex>), [instructor page](<book/src/frontmatter_instructors.tex>)
- [Chinese settings](<translations/zh/strings_zh.py>), [HTML postprocessor](<translations/zh/postprocess_zh.py>), [blind sample](<translations/zh/termwork/verify_sample.md>)

### Priority guide

- **P1:** resolve in the governing revision before translators rely on it.
- **P2:** concrete correction or clarification for the same revision; some require a native-reader decision.
- **P3:** small editorial repair.

| ID | Priority | Action | Relationship to earlier review |
| --- | --- | --- | --- |
| ZH-01 | P1 | Correct current standards status and record the newly published 2026 successor, with explicit editions | Extends accepted standards correction with new evidence |
| ZH-02 | P1 | Resolve R31 versus R14 on parentheses around embedded English | New, confirmed conflict |
| ZH-03 | P1 | Repair evidence-status exceptions and make the independence threshold explicit | Concrete follow-through on accepted evidence-label correction |
| ZH-04 | P2 | Reconcile the 157-row blind-check frame with the packaged 162 locked rows | Undocumented sample-scope mismatch |
| ZH-05 | P2 | State Figure 1’s scatter as relative deviations in k, not a distance on the ln k axis | Scientific-clarity proposal |
| ZH-06 | P2 | Make the generic temperature-trend template direction-neutral | New internal inconsistency |
| ZH-07 | P2 | Remove unsupported claims that familiar eponyms lack established Chinese forms | New factual correction; mostly future-book scope |
| ZH-08 | P2 | Make R55’s HTML emphasis contract agree with its Latin exception and actual output classes | New rule/implementation gap |
| ZH-09 | P3 | Repair three rule cross-references and the “SI symbols” description | New editorial repairs |
| ZH-10 | P2 | Scope the ban on reader address so it preserves the English front matter’s agency | Source-comparison clarification |

## Findings and proposed actions

### ZH-01 — Standards status needs an edition policy, not just a GB-to-GB/T substitution

**Locations:** research_norms.md:50–56; research_terms.md:13–18; style_zh.md:R8/R12/R17/R49–R51; termbase_zh_pilot.md:20–31, 238–239 and the GB item references throughout.

The earlier correction is confirmed: the official registry identifies **GB/T 3102.8-1993** as current and recommended, and records its conversion to a recommended standard in 2016. The official record for **GB/T 3101-1993** also identifies a current recommended standard; it lists an active revision project. The research files’ description of these as presently mandatory is outdated. [SAMR: GB/T 3102.8-1993](https://std.samr.gov.cn/gb/search/gbDetailed?id=71F772D799E3D3A7E05397BE0A0AB82A), [SAMR: GB/T 3101-1993](https://std.samr.gov.cn/gb/search/gbDetailed?id=71F772D797FAD3A7E05397BE0A0AB82A).

**New information:** the registry now identifies **GB/T 3102.9-2026, 量和单位 第9部分：物理化学和分子物理学**, published **October 30, 2026**, effective **January 1, 2028**, replacing GB/T 3102.8-1993. It is an identical adoption of ISO 80000-9:2019. It has been published but is not yet effective on this review date. [SAMR: GB/T 3102.9-2026](https://std.samr.gov.cn/gb/search/gbDetailed?id=5F6AFB193EF77748E06397BE0A0A0B47).

That creates an especially easy citation trap: **3102.9-1993 is the atomic/nuclear-physics part used for the constants; 3102.9-2026 is the new physical-chemistry part.** Bare “GB 9-7” or “GB 3102.9” becomes unsafe without its edition and title.

**Proposed policy:**

> Record each governing standard by full identifier, year, subject, current status, and date checked. For the pilot, retain the explicitly identified current 1993 standards as the documented baseline. Record published successors separately. Compare relevant names and definitions against the 2026 physical-chemistry text when its text is obtained; document deliberate choices before adopting them. A newer number alone never changes a preferred term, symbol, or English-source quantity.

I verified the successor’s official metadata, not its full terminology tables. This report therefore makes no claim that a particular Chinese term changed in 2026. Do not mechanically replace every reference to the old .8 with .9. Do not generalize the GB/T correction to GB 3100 without checking that separate standard’s status.

Also incorporate **CY/T 154—2017, 中文出版物夹用英文的编辑规范**, already accepted for investigation in the triage. It supplies directly relevant mixed-language rules, including the parentheses distinction in ZH-02. Treat clreq as layout guidance and identify its draft status, rather than presenting it as a mandatory national standard. [Government-hosted CY/T 154 text](https://www.nppa.gov.cn/xxgk/fdzdgknr/hybz/202210/P020221004608768453140.pdf), [W3C Chinese layout requirements](https://www.w3.org/International/clreq/).

**Acceptance:** a short authority/edition table; corrected claims in both research summaries and derived rules; unambiguous old-part item citations; no unsupported claim of having compared the new full text.

### ZH-02 — Parentheses must follow the surrounding language, not the alphabet inside them

**Locations:** style_zh.md:73–77 (R14), 131–133 (R31); strings_glossary_zh.md:17.

R14 correctly gives:

`活化能（\en{activation energy}）`

R31 instead assigns half-width parentheses to “math and Latin text.” Taken literally, that would require a different form for every R14 English gloss and for other English explanations in Chinese sentences.

CY/T 154 §5.9.2.1 calls for Chinese parentheses around an explanatory English passage embedded in a Chinese sentence. Section 5.9.2.2 distinguishes parentheses internal to an English passage. The deciding factor is the punctuation’s role in its surrounding sentence. [CY/T 154, §5.9](https://www.nppa.gov.cn/xxgk/fdzdgknr/hybz/202210/P020221004608768453140.pdf).

**Suggested replacement for R31’s final sentence:**

> Use full-width （） for parenthetical explanations belonging to a Chinese sentence, including embedded English terms and names: 活化能（\en{activation energy}）. Use half-width () within mathematics, equation numbers, item labels such as (a), and English passages where the parentheses belong to the English text. Preserve parentheses inside code, identifiers, and literal strings.

This retains the intended half-width mathematical notation without contradicting R14. Check a first-use term, a person’s name, an equation reference, an item label, and a wholly English sentence in both outputs.

### ZH-03 — The evidence policy and its status cells do not fully agree

**Locations:** termbase_zh_pilot.md:20–32, 90, 342, 348, 415–417; research_terms.md:28–50; style_zh.md:61–65 (R12).

The separation of **approved** from **verified** is useful and should remain. Approval is an editorial choice; verification is an evidence claim. However:

| Row/location | Present claim | Problem/action |
| --- | --- | --- |
| language model / large language model, term base:342 | approved; verified; evidence “RT §8: WP” | WP alone is expressly excluded by lines 28–31. Supply qualifying evidence or retain approved and change to not verified. This is not a claim that 大语言模型 is a bad translation. |
| typeset, term base:348 | approved; verified; evidence “RT §8: WP” | Same status-policy conflict. 排版 is an ordinary sensible choice; an editorial approval does not need a false verification claim. |
| progress of the reaction, term base:90 | provisional (native); verified; SCNU, CTBU, ZUST, PKU | These are four named institutions but two identified lineages after the package’s own merger. Specify whether verification means three raw institutions, three independent groups, or three institutions across a stated minimum of lineages. Do not describe these as four independent attestations. |
| CC license, GitHub interface words, WCAG words, various §F rows | verified from official domain sources | These are useful primary sources, but the formal verification definition names GB/CNTERM/course routes only. Explicitly allow appropriate authoritative domain documentation; do not downgrade good official evidence just to preserve an incomplete definition. |

The last two issues need a policy clarification, rather than an invented numerical threshold imposed by this review. The research file originally distinguishes institutions and lineages; the decider should state exactly how both enter the new verification rule.

**Suggested policy amendment:**

> Verified means an inspected, retrievable source attests this form for this concept through a stated evidence route: the cited standard/dictionary entry; authoritative documentation for a license, platform, or accessibility term; or the stated independent-teaching-usage threshold. Record the route and locator. Wikipedia and search summaries are leads. A common editorial choice may be approved without being verified.

For important CNTERM choices, retain the entry identifier or stable page/capture, dictionary edition, relevant definition and field, and date inspected. A one-result lookup that lands in another discipline does not establish the intended chemistry sense. I did not independently verify all CNTERM entries through its interactive database.

**Acceptance:** correct the demonstrated status exceptions or add qualifying evidence; resolve the independence definition; recompute every count. The mechanically correct current total of 162 is a count of labels, not a validation of the evidence behind all 162 labels.

### ZH-04 — The blind-check result belongs to a 157-row frame, while this package locks 162

**Locations:** verify_result.md:92–106; README.md:12,17; termbase_zh_pilot.md:415; questions_zh.md:14. Live context: translations\zh\termwork\verify_sample.md:3.

The verification report says it sampled 40 from **157** approved/verified rows. The current package has **162**. I found the live sample file outside the ZIP: it records seed **20261126** and the same 157-row frame. Thus the seed is known; it simply is not included in the submitted ZIP. The forty result rows are present in the report.

A section-by-section count supplies a likely explanation: **A–F contain exactly 157 locked rows, and G contains five**. Those five are the worked-example label, answer-step label, contents/index, figure/table/equation references, and section/chapter/part references. The sample may intentionally exclude G rather than come from an older version. That is an inference from the counts, not confirmation of the selection procedure.

The 0/40 result and quoted 0–8.8% two-sided Clopper–Pearson interval are arithmetically reasonable under the stated binomial interpretation. I am **not** flagging the interval calculation as wrong. The problem is assigning that result to an unreconciled version/population, and treating verifier judgments as if they were a measured true error rate.

**Action:** identify the exact sampled term-base snapshot and document whether the frame deliberately covers A–F only. If so, name that scope and check G separately; otherwise reconcile the difference or draw from all eligible rows. Preserve the sample list, seed, selection procedure/order, and snapshot hash with the report. Describe the result as “no wrong terms identified by this blind agent in this sample”; retain the existing warning that the sample was easy. Avoid a population guarantee about how many genuinely wrong terms remain.

A useful small follow-up is context checking, not another broad random sample. For example, verify_result.md:104–106 leaves the sense of **association** conditional. The actual practice/solution context is the reverse of N₂O₅ dissociation into NO₂ + NO₃ (English ch10_04_practice.tex:42–50; ch10_04_solutions.tex:76–81). Put that actual radical-association context before the specialist/native reviewer. This review does not conclude that 缔合 is wrong or that every occurrence should become 复合.

### ZH-05 — Clarify the scatter statement on the logarithmic plot

**Locations:** strings_glossary_zh.md:198, 254; termbase_zh_pilot.md:153. English ch10_04.tex:73–77 and the Figure 1 long description.

Figure 1’s ordinate is ln k. Its proposed long description ends:

`各点偏离直线约为 k 的 #13%。`

That can be read as a geometric deviation on the ln k plot being a fraction of k. The English intends relative scatter **in the underlying k values**. The proposed Chinese should name those values and their comparison explicitly, just as Figure 2 already carefully explains the factor above its line as a ratio of k values.

**Suggested replacement:**

`换算为 k 值时，各测量值相对拟合值的偏差约为 #13%。`

A native scientific reader may improve the syntax while retaining that distinction. Do not add “RMS” unless it is present in the relevant English text, and do not change the number or derive a new percentage. The placeholder remains exactly once. Align the abbreviated scatter entry and phrase kit so they do not restore the ambiguity.

This is a clarification of a potentially misleading sentence, not proof that the intended statistic or computation is wrong.

### ZH-06 — A generic “runs from … to …” rule should not prescribe “rises”

**Locations:** style_zh.md:247 (R46); strings_glossary_zh.md:251 and the actual Figure 2 description at 202.

R46 maps neutral “runs from y₁ at T₁ to y₂ at T₂” to a Chinese template containing **升到**. That silently adds an increasing trend. The glossary already has the better neutral **延伸到**, which its actual Figure 2 description uses.

**Action:** change the generic R46 template to the glossary’s neutral version:

`由 T₁ 开尔文时的 y₁ 延伸到 T₂ 开尔文时的 y₂。`

Use 升到/降到 only when the English and data specify that direction. Keep the existing “temperature … 时的 value” binding, which avoids reading adjacent numbers as a range. The currently proposed Figure 2 sentence is not an instance of a wrong decreasing/increasing claim; this is a defect in the reusable rule.

### ZH-07 — “No established Chinese form” is stronger than the research supports

**Locations:** style_zh.md:263–274 (R49); questions_zh.md:51–55 (A3).

The rule’s examples of names “without any standard Chinese form” include **Koopmans** and **Davisson**. There are clearly published mainland Chinese forms:

- A primary university-journal paper uses **库普曼斯定理**, with the corresponding English Koopmans terminology. [Anhui University of Technology journal, 2021, pp. 268–274](https://xuebaozk.ahut.edu.cn/cn/article/pdf/preview/10.3969/j.issn.1671-7872.2021.03.006.pdf).
- A publisher-hosted Chinese physics text uses **戴维孙**, explicitly noting **戴维逊** as an earlier rendering, next to Davisson. [Tsinghua University Press sample, printed p. 55](https://www.tup.tsinghua.edu.cn/upload/books/yz/078955-01.pdf).

These show attestation, not a claim that this review has certified one unique national-standard personal-name spelling. They are enough to show that a pilot search should not be reported as evidence that no established Chinese form exists.

**Action:** replace the unsupported examples with “not researched to a decision in this pilot” where appropriate. Retain the sensible rule: use an established mainland term/name when documented, otherwise use Latin provisionally rather than inventing a transliteration. Separate **an established eponymous scientific term**, **a person’s name**, and **a chosen spelling among variants**. Give the native reader evidence-bearing choices, not a false absence premise.

Do not undertake an unnecessary full-book eponym sweep before this small pilot. Make the unresolved status explicit for the later chapters.

### ZH-08 — R55’s HTML recipe does not by itself preserve both upright Han and italic Latin

**Locations:** style_zh.md:381–389 (R55). Live code inspected: translations\zh\postprocess_zh.py:38–51; current smoke opchem.css:106,136,139.

R55 requires Han emphasis in upright Hei, while Latin inside that emphasis remains italic. Its suggested blanket rule `:lang(zh) em, :lang(zh) i { font-style: normal; }` also makes nested Latin inherit normal style unless it is restored explicitly. It omits LaTeXML’s `.ltx_font_italic` spans and the italic key-idea path.

The current Chinese postprocessor changes the font family of `em`, `i`, and `.ltx_font_italic`, but does **not** set their font style to normal. The base smoke CSS still declares italic styles, including `.keyidea`. Selecting a CJK sans family alone does not guarantee upright glyphs: CSS permits synthesized oblique faces when allowed. [CSS Fonts: synthesized oblique faces](https://drafts.csswg.org/css-fonts-4/#font-synthesis-style).

**Action:** express this as an output contract, then implement it using the markup actually generated: Han is upright Hei; Latin prose in a genuinely italic context stays italic; mathematics keeps its original styling; English titles and language spans retain their intended semantics. Cover the real LaTeXML classes and key-idea containers. A dedicated treatment of CJK runs or a carefully scoped no-synthesis policy may help, but a blanket reset is not sufficient without checking the Latin exception.

**Acceptance:** inspect a mixed Han/Latin emphasized sentence, a misconception sentence, a key idea, and math nested in each in print and HTML. This is a static code/rule finding; I did not render a finished Chinese output to establish that a particular published line is visibly slanted.

### ZH-09 — Small repairs that prevent agent misrouting

| Location | Present text | Correction |
| --- | --- | --- |
| style_zh.md:29, R2 | upright Latin subscripts “(R30)” | R50; R30 is lists |
| style_zh.md:76, R14 | “R40’s Latin name” | R49; R40 is connectives |
| style_zh.md:98, R19 | spoken compound unit “(R50)” | R58c and term-base §E; R50 is subscripts |
| style_zh.md:87, R17 | “SI symbols as in English (bar, K, L, …)” | “Unit symbols as in English,” with SI and source-used non-SI units distinguished. bar and L are not SI units. |

The last correction is classification, not a recommendation to change the source quantities. The current BIPM brochure lists these non-SI units separately. [BIPM SI Brochure](https://www.bipm.org/en/publications/si-brochure).

### ZH-10 — The front matter already addresses the reader

**Locations:** style_zh.md:58–60 (R11); English frontmatter_preface.tex:43–47, 89–94 and frontmatter_instructors.tex:9–11, 66–76.

R11 ends “Running text never addresses the reader.” That is too broad for the supplied source: the preface discusses the book being read and readers improving it; the instructor page describes making a fork in the reader’s own account and changing that edition. R53 already deliberately preserves the source’s “your” in its instructor-page title, so the rules acknowledge reader address in at least that setting.

**Suggested replacement for the broad final sentence:**

> Avoid adding second-person address to expository chapter prose. Preserve reader-directed meaning already present in the English front matter and instructions. Drop Chinese pronouns where natural without changing who acts, who owns the fork, or who is invited to contribute.

This does not require inserting 你 or 您 everywhere English has “you.” Chinese can often omit the pronoun naturally. It prevents a checker from treating an existing source invitation as forbidden or transferring the reader’s actions to the authors. Treat it as a scope clarification, not a finding that every proposed Chinese sentence already loses that meaning.

## Disposition of the earlier research review

The live orchestrator triage already proposes a single v0.2 revision. Keep that workflow. Do not count the following as newly discovered defects merely because they remain in the v0.1 research attachments.

| Earlier point | What this package already does | Remaining action |
| --- | --- | --- |
| Standards status | Still relies on the old metadata | Apply accepted correction, extended by ZH-01’s 2026 successor/edition issue |
| CY/T 154 | Not yet incorporated | Apply accepted addition; use its actual context rules, including ZH-02 |
| Scientific distinctions | Trap 1 correctly separates 反应进度 / 反应进程 / 反应历程. Separate slow-step and rate-determining rows already exist. R44 and the data rows distinguish reaction energy, enthalpy, k, rate, measured and evaluated values. | Preserve those strengths. Add a direct binding distinction between empirical Arrhenius activation energy and an assumed positive energy threshold/barrier height; retain the English section’s qualified single-barrier schematic. |
| Fractional digit grouping | **Resolved in the actual rule:** R16 explicitly includes `group-digits=integer`; live strings_zh.py:208 does too | Keep the requested longer-number smoke cases. Do not report a present missing-option bug. |
| bar | A5 already presents explicit choices and preserves English quantities | Leave unit/annotation policy to that existing decision. An optional SI equivalent must come through the value system. |
| Chinese math speech | R58e already says untested; B19 requests a test | Turn the accepted expanded test into a recorded result before claiming usable Chinese math speech. Do not call fallback harmless. |
| Evidence confidence | Approved and verified are already separate | Apply ZH-03’s concrete exceptions and document evidence routes |
| Typography/protected strings | R28 protects math, URLs and filenames; R34 already uses ties for short references | Finish the accepted protected-identifier rule, including software versions, and the print-size typography proof. Do not claim these safeguards are wholly absent. |

For the activation-energy addition, a suitable rule is:

> 活化能 denotes the Arrhenius quantity defined in the English section through the temperature dependence of k; it may depend on temperature or be negative. Do not replace it with 阈能 or a necessarily positive barrier height. Preserve the source’s explicitly scoped one-step energy-profile explanation. “Slow step” remains 慢步骤 unless the source actually identifies a rate-controlling step.

This is consistent with the IUPAC definition of activation energy through the temperature derivative of ln k and its definition of rate control through influence on the overall rate. [IUPAC: activation energy](https://goldbook.iupac.org/terms/view/A00102), [IUPAC: rate-controlling step](https://goldbook.iupac.org/terms/view/R05139).

## Checks that passed, and proposals I would not impose

- **Structure/counts:** all R0–R58 are present exactly once: 59 rules. The term tables contain 313 rows, agreeing with the stated 162 approved/verified, 86 approved/not verified, 7 provisional-native/verified, 45 provisional-native/not verified, and 13 provisional-no-source/not verified. There are 17 separate traps. Counts are internally consistent, subject to the evidence corrections above.
- **Long-description data:** Figure 1 has #0–#13 once each; Figure 2 has #0–#21 once each; Figure 3 requires none and contains none. No stray literal Arabic data values were found in these three templates. Keep checking after the proposed sentence changes.
- **Percent ranges:** strings_glossary_zh.md:37 already explicitly requires `range-units=repeat` for percent ranges despite the ordinary range default of single. The feared missing exception is not a rule defect here. Implement and exercise it before such a range is used; do not add a duplicate contradictory policy.
- **Collision paragraph:** R47’s 能量足够高的碰撞 is supported by the actual English ch10_04.tex:21–26, which says these collisions supply the energy needed for bond rearrangement. I do not recommend replacing that pilot sentence on the ground that “more energetic” must be a mere comparison. For future contexts, qualification must still follow the source.
- **Figure 2’s multiplicative comparison:** the Chinese explicitly compares k values, rather than saying that a logarithm is 9.1 times a logarithm. The English “times above the line” wording is already flagged for the source team; no numerical change is indicated.
- **Mainland simplification and decimal point:** coherent choices for this edition. A decimal-comma Chinese build is unnecessary. Percent spacing and unit-product style should be identified as chosen publishing conventions where they differ from another style; consistency matters more than pretending every choice is uniquely required by SI.
- **Constants:** mixed 常数/常量 names are evidence-based choices, not a demonstrated mistake. Do not force every constant name to one suffix simply for visual uniformity. Likewise, 热力学能 with 内能 named once is defensible; native-reader familiarity should decide the presentation.
- **Titles and feature names:** R53 already allows standard scientific names as titles and gives back-translations and shifts of emphasis. The Ch. 10 shift to 基元反应 is disclosed; decide it on scope and native readability, not as an unreported mistranslation. 阿伦尼乌斯图 and 实际应用 remain reasonable questions, not proven wrong-language titles.
- **English spans and identifiers:** Latin scientists’ names, chemical formulas, unit symbols, product names, URLs, standards identifiers and source-language bibliographic titles are not automatically language leakage. Keep intentional English explanations tagged according to the stated rule.
- **Subtitle and pilot notice:** the subtitle explains “living” in the intended sense, and the notice honestly states the limited translation and lack of native review. Neither should imply a reviewed full Chinese edition.

## Native-reader session: concentrate on meaning and actual pages

Keep OS’s existing five decisions in questions_zh.md Part A. Present this report with proposed v0.2 wording so those decisions have a concrete basis. Do not manufacture additional permission requests for routine rule repairs.

The native reviewer should ideally read scientific Chinese comfortably and see the English source beside the Chinese. An unprompted reading of a complete passage is more informative than agreeing to a list of suggested terms.

1. **Read the entire preface and §10.4 pilot at normal reading size.** Mark difficult or misleading sentences, then compare with the source. Include the scientific caveats, negative activation energy, ΔrU° versus ΔrH°, high-pressure-limit practice item and actual association context.
2. **Decide the high-visibility language choices.** Prioritize 活化能与阿伦尼乌斯图; the Chapter 10 title’s scope; 局部活化能; energy-profile/progress-axis wording; 热力学能/内能 presentation; individual constants; 实际应用 as the reusable feature label; and the explanatory English gloss density.
3. **Check the atmosphere terms in context.** 三氧化氮 is not demonstrated chemically wrong, but **NO₃ 自由基** keeps radical character explicit and is used by the relevant PKU research team. That team also uses 硝酸根自由基; do not strip “自由基” and turn it into the nitrate ion. Treat this as a contextual terminology choice, not a demand to replace every systematic name. [PKU laboratory report](https://ozone.pku.edu.cn/info/1015/1842.htm).
4. **Inspect typography in the actual outputs.** Cover/title page, constants page, a dense body page with inline mathematics, a long English gloss, a figure and caption, a split box, and practice/solutions. Record body/caption sizes and leading, mixed-font balance, punctuation at breaks, indentation/paragraph spacing, line-end references/quantities and label overlaps. CY/T font-size examples are not a universal minimum-size mandate. The 1.5–1.8 character estimate is planning guidance, not a quota to pad or cut the translation.
5. **Read the accessibility material aloud through the actual software.** Test a fraction, negative exponent, subscripts, a chemical formula, cm³ molecule⁻¹ s⁻¹ and the higher-order compound unit, a percentage, an English gloss, and a complete figure description. Verify especially the proposed spoken cm⁶ molecule⁻² s⁻¹ wording: “六次方厘米每平方分子每秒” needs comprehension testing, not an unsupported claim that it is standard spoken usage.

Keep `zh-Hans` as a valid text-language choice unless actual interoperability evidence justifies a more specific tag. Tag validity and mathematical speech availability are different questions. NVDA 2026.1’s Math settings explicitly list Traditional Chinese (zh-TW) and describe automatic language fallback; this does not establish failure or success for this pilot’s zh-Hans content. Record NVDA/MathCAT version, OS, browser/PDF reader, synthesizer/voice, automatic-language settings, and what was actually spoken; test VoiceOver separately. [NVDA 2026.1 Math settings](https://download.nvaccess.org/releases/2026.1/documentation/userGuide.html).

## Focused validation after Claude’s revision

These are proposed follow-up checks, not tests claimed as run by this review.

| Check | Concrete material | Pass condition |
| --- | --- | --- |
| Standards/evidence | Full standard IDs with years; affected status cells; sampled snapshot | Correct dates/statuses, retrievable evidence and reconciled counts/frame |
| Number formatting | 12345.67890; 8.314462618; a four-digit integer; 5%–8%; a quantity range; signed scientific notation | Chosen integer-only grouping; fractional digits preserved; percent repeated at both ends; source precision/signs intact |
| Protected strings | Psi4 1.11; DOI; URL; path; version and standard identifiers; equation/section numbers; code | Exact identifiers preserved through all transformations |
| Unit products | One handwritten unit expression, one siunitx expression, plot label and CSV head | Same OS-approved convention throughout; source quantities unchanged |
| Mixed punctuation/emphasis | The five ZH-02 cases and four ZH-08 cases | Context-correct brackets; upright Han; intended Latin/math styles preserved |
| Figures/accessibility | Three long descriptions, alt texts and display CSV headers | Placeholders/counts correct after edits; stated k/log distinction clear; speech results recorded |
| Reading proof | The short native-review set above in PDF and HTML | No clipping/overlap, unreadable text, broken reference/quantity, misleading label or intolerable sentence |

For Claude’s response, use a disposition table keyed by ZH-01–ZH-10 and the earlier triage items: accepted and applied, already satisfied with a locator, or deferred with a specific owner/reason. Record native decisions separately. Keep the present source-number and source-error policy intact.

