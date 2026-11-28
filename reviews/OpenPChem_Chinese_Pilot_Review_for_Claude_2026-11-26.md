Redacted copy: personal, account and planning details removed.

# Simplified Chinese translation pilot: review for Claude

Reviewed November 26, 2026. **Review only; no textbook, translation, rule, or release files were changed.**

## Verdict

The translation is a credible undergraduate physical chemistry pilot. Its main scientific terminology, factor statements, qualifications, and forward/reverse distinctions are sound. Most of the prose reads as clear written Chinese suitable for a college text. I found no wholesale untranslated passages, wrong-language headings, missing Chinese figure labels, clipped equations, or overlapping labels in the current PDF.

The principal remaining weaknesses are **typesetting around long formulas**, a **two-line spill onto an otherwise empty solutions page**, and an accessibility issue below the level tested by the conformance gate: **224 decimal-number patterns in the PDF's MathML structure are split into two numeric tokens with a period operator between them**. This is a concrete markup concern; its actual spoken effect still needs testing.

Two other corrections belong to the shared English source: the relative-uncertainty definition omits an absolute value, and numerical temperature denominators need explicit grouping. One answer has a small intermediate-rounding discrepancy. The language needs a focused native copyedit, not a complete retranslation.

This review does not substitute for continuous reading by a native Chinese chemistry editor. The proposed Chinese wording is editorial guidance. **Fresh PDF/UA-2 validation passed; no screen-reader listening test was performed.**

## Scope and reproducibility

- Input: `releases\pilots\OpenPChem_zh_pilot_10.4_2026-11-26.pdf`.
- SHA-256: `53e90c26b12c44378d7b0c280f5c970fe74386b925140bd9d3232da2a2b1584c`.
- Size: 4,179,319 bytes; 18 pages; PDF 2.0; creation time November 26, 13:04:36 Eastern.
- All 18 pages inspected as Poppler images at 150 dpi. Pages containing Figures 10.7 and 10.9 were also rendered and inspected with MuPDF to check the repaired CJK figure fonts independently.
- Read the PDF text, scientific figure alternatives, current Chinese style/terminology decisions, and current check/fix records. Cross-checked scientific relations and selected ambiguities against the English source; independently recalculated the principal examples and exercise results.
- Inspected PDF language, metadata, bookmarks, page labels, figure alternatives, table headers, and MathML structure; reran veraPDF on a frozen copy identical to the input hash.
- This build includes the repairs recorded in `translations/zh/checks/pilot_fixes.md`. In particular, the former missing-glyph problem, incorrect box/caption separators, earlier ambiguous referents, and several literal sentences have already been repaired. Superseded checker findings are not repeated as current defects.
- Page numbers below are **PDF page**, with the printed label in parentheses. PDF 11–18 are printed 1–8. PDF 9 is printed vii; PDF 10 is the intentionally blank front-matter verso.

Priorities: **P2** = address before approving this pilot as polished; **P3** = localized improvement, completion work, or a small discrepancy. No chapter-invalidating scientific error was found.

## Scientific and mathematical corrections

### ZH-01 · P2 · Relative uncertainty needs an absolute value

**Location:** PDF 9 (vii), opening note on physical constants.

Current: “相对不确定度是估计的不确定度除以该常量的值；数值采用 CODATA 推荐值。”

The denominator should be the **absolute value** of the constant. The negative electron g-factor in the same table makes this consequential: dividing a positive uncertainty by its signed value would produce a negative relative uncertainty, contrary to the table.

Minimal correction: **“相对不确定度是估计的不确定度除以该常量值的绝对值；……”** If adopting the metrologically more specific wording “相对标准不确定度”, revise the source terminology consistently rather than changing only this edition.

The table's numerical values do not require this repair: the calculation in `book/compute/make_constants.py`, around line 70, already divides by `abs(q)`. The incomplete definition is inherited from the English generated prose around lines 275–276. Correct that shared sentence and propagate it to all editions.

**Authority:** [JCGM VIM3, §2.32](https://jcgm.bipm.org/vim/en/2.32.html), which defines relative standard uncertainty using the absolute value of the measured quantity value.

### ZH-02 · P2 · Group numerical temperature quantities in denominators

**Locations:** PDF 16 (6), C10.11 solution; also PDF 15 (5), P10.29, and the P10.26 solution on PDF 16.

C10.11 prints **`1/286.0 K − 1/293.8 K`**. The intended meaning is inverse temperature, but the complete quantity is not grouped as the denominator. The corresponding MathML is likewise a flat sequence with a slash, the temperature digits, a space, and `K`.

Use **`1/(286.0 K) − 1/(293.8 K)`**, or stacked fractions whose denominators each contain the complete temperature quantity. The same issue appears in normalized temperatures such as **`(T/300 K)^n`**: the intended dimensionless factor is **`[T/(300 K)]^n`**. Outer parentheses around `T/300 K` do not themselves clarify which factors belong below the slash.

Source anchors:

- `translations/zh/src/ch10_04_solutions.tex`, around line 102: the two numerical reciprocals.
- The same file, around line 43: the P10.26 normalized-temperature factor.
- `translations/zh/src/ch10_04_practice.tex`, around lines 34–37: P10.29's factors and general form.

This notation is inherited from the English source. Preserve the source value macros and units; repair the shared notation and regenerate. Do not alter the scientific values or rewrite `1000 K/T`, whose unit is already in the numerator.

**Authority:** [BIPM SI Brochure, ninth edition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf/fcf090b2-04e6-88cc-1149-c3e029ad8232), guidance on dividing quantity values with a solidus and using parentheses to remove ambiguity.

### ZH-03 · P2 · PDF MathML splits many decimal literals at the point

**Location:** semantic structure throughout the PDF; concrete example in Example 10.4 on PDF 12 (2), `T₁ = 286.0 K`.

The PDF structure has the equivalent of:

```xml
<mn>286</mn><mo>.</mo><mn>0</mn>
```

rather than the decimal literal:

```xml
<mn>286.0</mn>
```

I counted **224 adjacent `mn` / period-`mo` / `mn` patterns** in the structure traversal. Other concrete examples include `0.50`, `6.455`, and the constants-page example `1.381`. This is not a visual decimal-marker error: the printed page looks correct. The semantic representation instead asks a consumer to interpret a period between separate numbers. Some assistive software may recover the intended decimal; this review has not tested that recovery.

**Action:** investigate the PDF MathML generation and decimal tokenization. Emit complete decimal literals as numeric tokens, or otherwise establish and test an equally unambiguous representation. Keep the separate tokens for genuine operators, labels, and identifiers. A fix only to the HTML postprocessor will not repair this PDF.

The Indonesian PDF inspected in the companion review had **zero** analogous split-period or split-comma patterns, so this is a useful comparison for a minimal reproduction. Do not infer the root cause from that comparison alone; it may involve the locale and the shared math-generation layer. Check the English PDF generation before deciding the ownership of the fix.

The veraPDF pass is compatible with this finding: valid tagged structure does not prove that a numeric expression is represented optimally for speech or navigation. The [W3C MathML specification, number element](https://www.w3.org/TR/MathML3/chapter3.html#presm.mn) describes `mn` as a numeric literal and includes decimal points within the token. This report does **not** claim that the current PDF violates PDF/UA-2 or that a particular screen reader has been heard to misread it.

### ZH-04 · P3 · P10.25(b) has a small rounding inconsistency

**Location:** PDF 16 (6), answer at 260 K.

The printed answer is `9.07 × 10⁻¹⁵ cm³ molecule⁻¹ s⁻¹`. Using the problem's displayed inputs, `3.63 × 10⁻¹⁵` at 220 K and `1.78 × 10⁻¹⁴` at 300 K, and retaining precision gives `9.08405… × 10⁻¹⁵`, hence **`9.08 × 10⁻¹⁵` to three significant figures**.

`book/compute/ch10/ch10_04.py`, around lines 439–459, explains the difference: several rounded display strings are fed into subsequent calculations. The ratio, logarithm, inverse-temperature difference, `Ea/R`, exponential, and prefactor undergo intermediate rounding. The result differs by about 0.15%; this is a minor answer-key issue, not a serious chemistry error.

Calculate with unrounded intermediates and round at output. Update the common computation and regenerate all editions, checking the displayed working together. Until then, accept either 9.07 or 9.08 from students using a defensible rounding procedure.

### ZH-17 · P3 · “Less than 1.2” overstates the agreement

**Location:** PDF 16 (6), P10.29(b): “两者相差不到 1.2 kJ mol⁻¹ …”

The displayed values are 91.9 and 93.1 kJ mol⁻¹, differing by 1.2 at that precision. Retaining precision gives 91.8765 and 93.1223, a difference of approximately **1.246 kJ mol⁻¹**. Thus **不到** is too strong. Use **“两者相差约 1.2 kJ mol⁻¹ …”**, retaining the value macro.

The English source, `book/src/ch10_04_solutions.tex`, around lines 87–89, says “agree within”, which also presents the rounded difference as a bound. Change the shared prose to an approximate-difference statement. This is a small numerical-qualification issue; the conclusion that the two estimates agree closely remains sound.

## Formatting and reading comfort

### ZH-05 · P2 · Two lines spill onto a nearly empty page

**Location:** PDF 17 (7), continuation of C10.11(c).

The page contains only two lines finishing the preceding solution, followed by almost an entire blank page. The index begins on the next page. This is the clearest pagination defect in the pilot, distinct from intentionally sparse contents or index pages.

Resolve it during the final reflow: a localized solution layout adjustment, modest redistribution of existing space, or a faithful wording improvement may suffice. Preserve all explanation and keep readable type. If the overall leading changes, reassess this after the new pagination rather than forcing the current page count.

[Evidence: rendered PDF page 17](<review-workspace/tmp/pdfs/zh_pilot_review_2026-11-26/p-17.png>).

### ZH-06 · P2 · Formula-heavy lines have conspicuously stretched spacing

**Locations:** PDF 15 (5), especially P10.25 and P10.30; PDF 16 (6), especially P10.23 and P10.25; PDF 5 (iii), first author-biography line; PDF 14 (4), the line containing “图 10.7 的 56 K 温度范围内”.

Long, effectively unbreakable formulas in narrow hanging paragraphs force large gaps into preceding lines. Some Han characters are visibly spaced as individual items; elsewhere the stretch concentrates around numbers or Latin runs. The result looks unstable beside normally spaced Chinese lines. This is a production issue rather than evidence that the Chinese words are wrong.

The fixer already records B3 as **improved, not solved**: 21 lines remained above its 0.2-em median Han-gap threshold. My visual inspection independently confirms the remaining problem. Do not report the gate's “0 overfull” as proof of good justification.

Prefer displaying the few longest reaction/parameter expressions and allowing sensible mathematical breaks. A bounded review of Chinese punctuation compression and mixed-script spacing is also appropriate. Avoid globally increasing the stretch at every Han–Latin boundary merely to remove warnings; it creates the wide number gaps visible on PDF 14. A local layout solution is preferable to arbitrary source-word substitutions.

[Evidence: exercise page 15](<review-workspace/tmp/pdfs/zh_pilot_review_2026-11-26/p-15.png>) and [solutions page 16](<review-workspace/tmp/pdfs/zh_pilot_review_2026-11-26/p-16.png>).

### ZH-07 · P3 · Compare more generous leading before choosing the full-book design

The body is approximately **9.96 pt on an 11.96 pt baseline pitch**, nominally 10/12. It is legible, but the preface and solutions are dense because Han glyphs occupy much of the em. Captions and constants tables are approximately 9 pt. I found no basis for calling the whole PDF illegible or requiring a wholesale font-size increase.

The project's proposed **10/14 trial** is worthwhile. Compare actual-size printouts of PDF 6 (iv) and PDF 16 (6), with captions/boxes adjusted coherently, before approving a long-book setting. Preserve a matched visual size between Chinese and Latin text; inspect scripts and stacked fractions separately.

[W3C Chinese Text Layout Requirements](https://www.w3.org/TR/clreq/) discusses line gap, character size, line length, and consistent spacing. Its common-practice guidance supports making a comparison; it does not impose a universal 1.5–1.8 line-height rule on this two-column chemistry book. Treat 10/14 as a design experiment, not a standards-compliance correction.

### ZH-08 · P3 · Remove a conspicuous one-character continuation at a column top

**Location:** PDF 6 (iv), top of the right column.

The preceding column ends “质量经得起检”, leaving **“验。”** alone at the top of the next column. Keep the end of this paragraph together or reflow it naturally. This is a small but visible orphan-character problem. The W3C layout guidance discusses such short final lines and their pagination effects; no change of scientific content is needed.

There are other ordinary Chinese word divisions across lines. They should not all be prohibited: Chinese line breaking is character based, and making every technical term unbreakable would worsen ZH-06.

## Language, naturalness, and textbook voice

The chapter generally uses an appropriate written register. Its explanations are direct, the mathematics is introduced in words, and the prose avoids conversational particles and excessive reader exhortation. The title **活化能与阿伦尼乌斯图**, headings such as **小幅升温对速率常数的影响**, and the standard terminology are suitable. The first-use English glosses help students connect the Chinese text to scientific literature.

These are **localized copyedit proposals**, with native review preferred. They are not claims that every literal-sounding sentence is unintelligible.

| ID / priority | Location and wording | Suggested treatment |
|---|---|---|
| ZH-09 / P3 | PDF 6 (iv), opening: “以多快的速度到达终点” and “分子在这一过程中在做什么” | Both retain the English's journey/activity metaphor. Consider **“多快能达到最终状态”** and **“分子在这一过程中如何变化”**. The current prose is understandable; the alternatives sound less translated. Do not replace *最终状态* automatically with *平衡态*, which would narrow the source claim. |
| ZH-10 / P3 | PDF 11 (1): “速率常数随温度的变化远比分子速率的变化陡峭” | The earlier comparison mismatch has been repaired, but *变化陡峭* still sounds like a graph description transferred to a quantity. For this specific comparison, consider **“温度升高时，速率常数的相对增幅远大于分子平均速率的相对增幅。”** Preserve that it is a relative comparison and concerns molecular speed, not reaction rate. |
| ZH-11 / P3 | PDF 11 (1), key idea, repeated in the PDF 14 summary: “速率常数常随温度按 k = … 升高” | The modifiers around the equation make the sentence less smooth. Consider **“速率常数通常随温度升高而增大，其温度依赖关系可用 k = … 表示。因此，……”** Preserve *通常* and the equation; later exceptions must remain possible. Apply consistently to the key idea and its summary copy. |
| ZH-12 / P3 | PDF 12 (2): “两温度形式的式 (10.21)” | The repaired phrase no longer has the former “这一两” misreading, but *两温度形式* remains an awkward coined label. A descriptive sentence avoids inventing a term: **“式 (10.21) 给出了两个温度下速率常数之间的关系，也说明了一定幅度的升温能使反应加快多少。”** Keep the following dependence on activation energy and starting temperature. |
| ZH-13 / P3 | PDF 14 (4), application: “并在每个气块的温度下使用它” | Replace the dangling *use it at the temperature* construction with the actual operation: **“并根据每个气块的温度求取相应的 k 值”**. Retain the provenance of the evaluated expressions and the fixed-OH-concentration condition elsewhere in the box. |
| ZH-14 / P3 | PDF 7 (v): “要让一个人担任做决定的编辑” | Consider **“应由人类编辑作出最终决定”**. This retains the point that a human makes the editorial decisions while avoiding an English-shaped noun phrase. |

For ZH-12, there is direct classroom evidence for **定积分式** as a label for the two-temperature Arrhenius relation: [South China Normal University course review material](https://moodle.scnu.edu.cn/pluginfile.php/638689/mod_resource/content/1/2019%E7%89%A9%E5%8C%96%EF%BC%88%E4%B8%8B%EF%BC%89%E5%A4%8D%E4%B9%A0%EF%BC%883%E5%AD%A6%E6%97%B62016%E7%BA%A7%E5%8C%96%E6%95%99%E4%B8%93%E4%B8%9A%EF%BC%896-22.pdf). That is one verified institutional usage, **not proof of a universal preferred term**. Plain descriptive wording is sufficient here; do not impose *两点式* or another label as a national norm without further evidence.

The paragraph on parallel pathways is scientifically clearer after the current fix names **其速率常数** as what grows on heating. It can still be shortened into two sentences for fluency, but the larger-`A` condition and the distinction between a pathway, its barrier, and its rate coefficient must survive. Do not reintroduce the earlier defect by saying that the pathway itself “grows”.

## Index and editorial consistency

### ZH-15 · P3 · English and synonym entry points promised by R58g are absent

**Location:** PDF 18 (8).

The five headwords are correctly grouped by their Pinyin initials: A, H, N, Z. However, the index lacks the **见** references promised in R58g for first-use English terms and synonyms. Examples worth adding within this pilot are *activation energy → 见 活化能*, **阿伦尼乌斯方程 → 见 阿伦尼乌斯公式**, and **频率因子 → 见 指前因子**.

The headword/page separator is still an ASCII comma, e.g. **“活化能, 1”**. It is outside an English passage or protected identifier. Choose a Chinese index separator—such as a full-width comma—or an explicitly documented index style, and configure the index generator consistently. This is a small localization gap, not a failed translation of the headwords.

### ZH-16 · P3 · Document the constants-table exception to decimal grouping

R16 says fractional digits are ungrouped and uses `8.314462618` as its test example. PDF 9 nevertheless prints grouped fractional digits, including `8.314 462 618…` and `6.626 070 15` in the CODATA values.

Grouping long fractional strings with spaces is scientifically legitimate. The issue is the mismatch between the written project rule and generated output. Either explicitly retain a constants-table/CODATA exception or align the generator with R16. Do not strip spaces blindly from identifiers or change the underlying digits.

### Metadata and bibliographic presentation

The title correctly identifies this as a trial section: **物理化学：10.4 节（试译版）**. XMP contains matching Chinese and default titles, and the catalog language is `zh-Hans`. The author field is empty; adding it would improve cataloging, without affecting the conformance verdict.

The suggested citation uses the Chinese title with the English edition's DOI. Clarify editorially whether readers are being asked to cite the English source or this pilot translation. This is not evidence of an invalid DOI or a request to create a new one. The revised font-license paragraph accurately distinguishes fonts stored in the repository from separately obtained Noto fonts; the earlier license-location complaint should not be repeated against this build.

## Accessibility: what passed and what remains

A fresh veraPDF run reported **isCompliant=true** for the **PDF/UA-2 + Tagged PDF validation profile**, with normal job completion and no parsing, encryption, memory, or validator exception.

The structural inspection found:

- **857 Formula elements and 857 MathML math elements.** Their presence is positive evidence of semantic investment, but ZH-02 and ZH-03 show why presence/counts alone are insufficient.
- **Four Figure elements with Chinese alternatives**: the author portrait and three scientific figures. The scientific alternatives describe axes, units, markers, curves, barriers, and the relevant comparison.
- **Ten English-tagged spans**, including the first-use scientific glosses, NIST Chemistry WebBook, *fork/Fork*, and the explanatory *forward/reverse* terms. Personal names, products, symbols, file paths, and unit symbols are intentionally treated separately under R58f.
- **Four tables**, including three scientific constants tables with 15 header cells in total.
- Nine bookmarks, coherent front-matter and main-text page labels, and a marked document configured to display its document title.

The long descriptions retain important distinctions: the first plot's scatter is about 2% **in k**, not 2% of the logarithmic coordinate; the high-temperature measurement's factor 9.1 compares **rate coefficients**, not logarithms; forward and reverse energy arrows are described separately. The units in descriptions are expanded into Chinese words. These are strengths to preserve.

The figure-font fix is verified in **both Poppler and MuPDF** for Figures 10.7 and 10.9. Chinese labels are present and agree with the intended text. Marker shapes and line styles supplement color. I found no scientific graphic dependent solely on identifying a red/blue color distinction.

**Remaining test:** after the semantic repairs, conduct a real Mandarin listening/navigation session. Record the PDF reader, screen reader, math extension, voice, language settings, and versions. Test decimals such as 286.0 and 0.50, negative exponents, a fraction, chemical formulas, compound units, English switches, constants-table navigation, two-column order, and figure alternatives. `zh-Hans` is a valid language tag; do not change it solely because one speech engine has a different locale label. No claim of successful Chinese math speech is justified by the mechanical gate alone.

This was a PDF review. I did not rerun the separate HTML WCAG/reflow, formula-punctuation wrapping, or forced-colors tests. The current fix log records those tests; its earlier HTML findings should not be presented as newly observed PDF defects.

## Scientific cross-checks and resolved suspicions

The independently calculated values agree with the pilot to the displayed rounding apart from ZH-04:

| Calculation | Result / conclusion |
|---|---|
| Fit to all 14 OH + CH₄ points | `Ea/R = 1720.766 K`, `Ea = 14.307 kJ mol⁻¹`, `A = 2.07796 × 10⁻¹²`; agrees with 1721, 14.3, and 2.1 × 10⁻¹². |
| Endpoint estimates for canisters A and B | `Ea/R = 1845.46 K` and `1741.02 K`; agrees with 1846 and 1741. |
| P10.24 | `Ea = 14.1858 kJ mol⁻¹`, `A = 1.9618 × 10⁻¹²`; agrees with 14.2 and 2.0 × 10⁻¹². |
| P10.26–P10.28 | Heating factor 30.4; doubling activation energy 57.2 kJ mol⁻¹; relative changes about 1.9% and 7.7% per kelvin; estimated doubling increments 36 K and 9.0 K. |
| P10.29 | Forward/reverse energy difference 91.9 kJ mol⁻¹; thermochemical comparison 93.1 kJ mol⁻¹. |
| P10.30 | Negative activation energy −4.41 kJ mol⁻¹; 400 K/298 K rate ratio 0.635, a decrease of about 36%. |
| C10.10 | Local activation energies 15.2 and 27.0 kJ mol⁻¹; 800 K model-rate ratio 3.70. |
| C10.11 | Adjacent-pair energies 19.3, 13.0, 10.9, 15.8, 11.6, 22.7 kJ mol⁻¹; mean 15.6. |
| High-temperature and cold-air examples | Measured/Arrhenius rate ratio about 9.1 at 1234 K; cold-air rate `1.19 × 10⁻¹⁵`, comparison factors 5.3 and 5.5. |

The 14 temperatures and rate values used in the calculation match the primary [Berg et al. 2024 supplement, Table S1](https://acp.copernicus.org/articles/24/13715/2024/acp-24-13715-2024-supplement.pdf). The explanation of why adjacent-point slopes scatter more than a full-range fit is sound.

**The NO + O₂ minimum around 600 K is supported.** The IUPAC evaluation reports broader measurements that decrease, reach a minimum near 600 K, then increase. Its simpler preferred `exp(530 K/T)` expression is limited to 270–600 K and does not itself predict a minimum. The current paragraph would be clearer if it explicitly said “更宽温度范围的测量表明……” before describing the minimum. That is a source-level clarification, **not a reason to delete the observed minimum as wrong**. See [IUPAC evaluation, Atkinson et al. 2004](https://acp.copernicus.org/articles/4/1461/2004/acp-4-1461-2004.pdf), data sheet I.A3.53, printed page 1573.

**The translated slope/energy distinction is correct.** On PDF 12, the Chinese explicitly makes `Ea` the energy, rather than calling the slope `−Ea/R` an energy. The English apposition at `book/src/ch10_04.tex`, around lines 118–119, should be clarified at source level; do not “restore fidelity” by making the Chinese dimensionally wrong.

The derivation correctly retains `Ea,f − Ea,r = ΔrH° − Δνg RT = ΔrU°` for the stated ideal-gas/concentration convention, and distinguishes it from the enthalpy relation. The negative-activation-energy and parallel-pathway discussions preserve their conditions. The per-molecule methane-removal comparison now explicitly holds the OH concentration equal. I found no factor-of-two or “increase by/to n times” error in the current Chinese statements.

## Recommended handoff order

1. Repair ZH-01 and ZH-02 in the common source; resolve ZH-04 in the common numerical computation and ZH-17 in the shared agreement wording. Preserve the already correct Chinese interpretation of the slope and methane comparison.
2. Investigate ZH-03 at the PDF MathML-generation layer, with a decimal tokenization check and actual Mandarin listening test. Retain the current successful figure-font repair.
3. Apply the targeted native copyedit. Decide leading using actual-size comparisons; then fix loose formula lines, the “验。” continuation, and the two-line solutions spill during reflow.
4. Complete or explicitly defer the bilingual/synonym index and document the constants-table grouping policy.
5. Rebuild, inspect the affected pages in two PDF engines, rerun the conformance gate, and record the new input hash for the next review.

No proposed change in this report has been applied.
