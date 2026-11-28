Redacted copy: personal, account and planning details removed.

# OpenPChem HTML accessibility audit

**Date:** November 25, 2026.  
**Edition:** English v2.1; local HTML generated November 24, 2026, with LaTeXML 0.8.8.  
**Start page:** [book/html/index.html](book/html/index.html).  
**Scope:** All 241 HTML pages in that edition, its shared CSS, referenced images, and selected build code explaining confirmed defects. The textbook and its source were kept unchanged. This report is the only new project file created for this audit.

## Overall assessment

The HTML has a strong accessibility foundation. This is a substantially accessible implementation in its structure and navigation, rather than a PDF-like collection of unlabelled equation images. It uses native MathML, meaningful headings and landmarks, native disclosures, extensive figure descriptions, accessible data tables, and visible keyboard focus.

**One systemic accessibility defect is confirmed:** an HTML postprocessing rule hides some structured mathematical table headers and replaces them with text that loses scientific meaning. Ten isotope or ion labels are affected; the most serious example is the hydrogen molecular ion rendered to assistive technology as `H1+2`. Three further variable headers illustrate the same rule losing subscript or accent relationships. These replacements pass axe because they are nonempty text.

I also found **three small corrections to figure alternatives** and several optional improvements to navigation labels, table-header consistency, and very narrow Windows layouts. These are separated below from confirmed conformance defects.

**Automated result:** 510 axe-core page/state runs, zero reported violations. All 241 pages also had no document-level horizontal overflow in a calibrated test with 320 CSS pixels of usable content width, allowing a one-pixel rounding tolerance. Those results support the implementation's quality; they do not establish full WCAG or ADA compliance. In particular, the confirmed scientific-label defect is outside what those automated checks understand.

**Recommended disposition:** correct the mathematical header alternatives and the three description passages, then conduct an end-to-end screen-reader review of mathematical reading and table navigation before making a conformance claim.

## Benchmark and limits

The technical benchmark was **WCAG 2.1 Level A/AA, with additional WCAG 2.2 AA automated checks**. The U.S. Department of Justice's Title II web rule uses WCAG 2.1 AA for covered state and local government content. This report evaluates the local textbook implementation; it does not decide the legal obligations of a particular publisher, institution, or deployment. See the [DOJ explanation of the web rule](https://www.ada.gov/title-ii-web-rule/) and the [W3C WCAG 2.2 recommendation](https://www.w3.org/TR/WCAG22/).

The audit combined whole-site source analysis, rendered Chrome checks, browser accessibility-tree inspection, keyboard input tests, and selected visual and content review. It was **not** an NVDA, JAWS, VoiceOver, braille, or disabled-student usability session. Native MathML exposure in Chrome is useful evidence, but it is not proof that every expression will be spoken or navigated intelligibly in every supported assistive-technology combination. Linked PDFs, external sites, an LMS wrapper, and any different published build were outside scope.

## Confirmed defect: mathematical header alternatives lose meaning

**Priority: high; fix before accessibility sign-off.**  
**Primary criterion:** [WCAG 1.3.1, Info and Relationships](https://www.w3.org/WAI/WCAG22/Understanding/info-and-relationships.html). Relationships conveyed by mathematical placement are removed from the accessible representation.

### What the student encounters

The visible header contains structured isotope notation. The generated HTML adds `aria-hidden="true"` to its MathML and inserts a visually hidden text substitute. Chrome's accessibility tree exposes that substitute as the actual row-header name.

For example, [Chx5.Sx2.html:921](book/html/Chx5.Sx2.html:921), in Table `Chx5.T4`, displays hydrogen-1 with molecular subscript 2 and charge +. Its only accessible replacement is:

```html
<span class="visually-hidden">H1+2</span>
```

Chrome exposes a `rowheader` named `H1+2`. This does not distinguish isotope mass, number of atoms, and electrical charge. It gives a blind student less reliable chemical information than the visible notation.

### Ten labels to correct

The first seven are in [Ch24.S1.html, Table 24.1](book/html/Ch24.S1.html:217). The final three are in [Chx5.Sx2.html, Table Chx5.T4](book/html/Chx5.Sx2.html:825). Line numbers refer to the audited build.

| File and line | Visible notation | Accessible text now | Suggested accessible text |
|---|---|---|---|
| Ch24.S1.html:217 | ¹H | `H1` | hydrogen-1 |
| Ch24.S1.html:225 | ²H | `H2` | hydrogen-2, deuterium |
| Ch24.S1.html:233 | ¹³C | `C13` | carbon-13 |
| Ch24.S1.html:241 | ¹⁴N | `N14` | nitrogen-14 |
| Ch24.S1.html:249 | ¹⁵N | `N15` | nitrogen-15 |
| Ch24.S1.html:257 | ¹⁹F | `F19` | fluorine-19 |
| Ch24.S1.html:265 | ³¹P | `P31` | phosphorus-31 |
| Chx5.Sx2.html:825–826 | ¹²C¹⁶O | `C12O16` | carbon monoxide containing carbon-12 and oxygen-16 |
| Chx5.Sx2.html:903–904 | ¹⁶O¹H | `O16H1` | hydroxyl containing oxygen-16 and hydrogen-1 |
| Chx5.Sx2.html:921–922 | ¹H₂⁺ | `H1+2` | hydrogen molecular ion containing two hydrogen-1 nuclei, charge plus one |

The single-nucleus labels are easier to infer in their table context, but using element-name–mass labels removes the ambiguity. The molecular-ion replacement is the strongest failure case.

All ten replacements were verified as actual Chrome row-header names, including the seven nucleus labels in Table 24.1; this is not only a prediction from the HTML source.

### Other examples from the same substitution rule

These should be corrected or reviewed with the same change, rather than counted as independent generator defects:

| Location | Visible meaning | Replacement now | Suggested wording |
|---|---|---|---|
| [Ch25.S2.html:517](book/html/Ch25.S2.html:517) | equilibrium vibrational wavenumber, ν with tilde and subscript e, per cm | `ν~e/cm⁻¹` | equilibrium vibrational wavenumber, in reciprocal centimeters |
| [Ch25.S3.html:492](book/html/Ch25.S3.html:492) | q with subscript R | `qR` | rotational partition function, q sub R |
| [Ch27.S1.html:693](book/html/Ch27.S1.html:693) | q with subscript R,lost | `qR,lost` | partition function for the lost rotation, q sub R comma lost |

### Cause and recommended repair

The cause is [book/postprocess_html.py:469](book/postprocess_html.py:469), `math_headers()`. It calls `math_text()`, hides the native MathML, and inserts the generated text. The serializer [_mtext(), line 294](book/postprocess_html.py:294) handles `msub`, `msup`, and `msubsup`, but falls back to child-text concatenation for `mmultiscripts` and `mprescripts`. This puts an isotope's mass number after its element and flattens more complex count/charge structures. Alphabetic subscripts and accents also lose their relationships.

Prefer authored, unambiguous spoken labels for these short chemical and mathematical headers, or preserve accessible native mathematical structure after testing it in the supported screen readers. Extending a serializer requires explicit support for prescripts, subscripts, superscripts, and accents; plain descendant-text concatenation is insufficient.

Do not remove the visible typeset notation. Do not globally hide more MathML or replace whole-book mathematics with raw TeX to make a checker pass. Of 77 header cells with substitutes, many already have useful alternatives; ordinary ion strings such as `Ru(bpy)₃²⁺` retain their scripts and charge.

**Acceptance check:** the ten row-header names above should communicate the same isotope, count, and charge as the visible cell. Check the three variable examples as well. Verify both header navigation and reading of the adjacent numerical data in a real screen reader, then rerun axe. An unchanged zero-violation count alone will not verify this repair.

## Three corrections to figure alternatives

These are localized ambiguities or inaccuracies in otherwise substantial alternatives. They are content-equivalence corrections under the purpose of [WCAG 1.1.1, Non-text Content](https://www.w3.org/WAI/WCAG22/Understanding/non-text-content.html), rather than missing-alt failures. The adjacent long descriptions, captions, and data often help resolve them, so I have not scored each passage as an independently established conformance failure.

### Figure 7.8: identify composition rather than “below” and “above”

**Location:** [Ch7.S4.html:404](book/html/Ch7.S4.html:404), long description.

**Exact passage:** “The vapor squares lie to the right of the liquid circles below the azeotrope and to the left above it.”

Temperature is the vertical axis, and the azeotrope is a temperature minimum. A student using the verbal description can reasonably read “below” and “above” as positions on that axis. The intended distinction is ethanol composition.

**Suggested replacement:** “At ethanol mole fractions below the azeotropic composition, the vapor squares lie to the right of the liquid circles; at higher ethanol mole fractions, they lie to the left.”

### Figure 20.5: distinguish total helium energy from the starting orbital

**Location:** [Ch20.S3.html:245](book/html/Ch20.S3.html:245), long description.

**Exact passage:** “Round 1 lowers the energy of the starting guess, the orbital of a lone electron with no repulsion, by 104 millihartrees.”

The plotted energy change is for the helium calculation. The wording can make it sound like the graph is showing a lone electron's orbital energy instead of the total energy evaluated using an initial orbital guess.

**Suggested replacement:** “Round 1 lowers the total helium energy evaluated with the initial orbital guess by 104 millihartrees. The initial orbital is obtained without electron–electron repulsion.”

### Figure 26.1: “near the mean,” not “at the mean”

**Location:** [Ch26.S1.html:317](book/html/Ch26.S1.html:317), short alternative.

**Exact phrase:** “the peak at the mean narrows”.

The longer description correctly places the peaks just below the mean. The short alternative should agree with it.

**Suggested replacement:** “the peak near the mean narrows”.

## Optional improvements and robustness work

These are recommendations, not additional confirmed WCAG failures.

### Label the 13 remaining local contents landmarks

Bare `<nav class="ltx_TOC">` elements have no accessible label on 13 pages, alongside other navigation landmarks that are labelled. Contextual names such as “Preface contents” or “Thermodynamics chapters” make a screen reader's landmark list easier to use. This follows [W3C navigation-landmark guidance](https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/navigation.html).

Affected locations: `index.html:126`; `Chx2.html:61`; `Chx3.html:60`; `Chx5.html:65`; `Chx6.html:87`; `Chx7.html:105`; `Pt1.html:75`; `Pt2.html:63`; `Pt3.html:73`; `Pt4.html:65`; `Pt5.html:63`; `Ptx1.html:60`; `Ptx3.html:52`.

Apply this after `opener_sections()` processing in [postprocess_html.py:86](book/postprocess_html.py:86): that function currently matches the bare markup exactly. Adding attributes too early would disrupt its match. Use the same label for genuinely identical link sets, and distinguish different navigation groups.

### Add explicit column scope to the data-card headers

In [Chx5.Sx1.html:79](book/html/Chx5.Sx1.html:79), 137 data-card tables contain 548 column-header `<th>` cells without `scope="col"`. The headers are already native `<th>` elements in simple tables, so absence of scope by itself does not establish a failure. Explicit scope would make the intent consistent with the rest of the book. See [W3C's simple-table guidance](https://www.w3.org/WAI/tutorials/tables/one-header/).

Chrome retains the first stacked card as a named `table` at narrow width (“Ag silver”). Cross-check header associations in the actual supported screen-reader/browser combinations because the responsive CSS changes table descendants to block display.

### Improve layouts narrower than 320 pixels of usable content

The calibrated whole-site check provided **320 CSS pixels of usable content width**, using a 335-pixel outer viewport on this Windows Chrome installation to account for its 15-pixel vertical scrollbar. All 241 pages stayed within that content width, with a one-pixel rounding tolerance.

At a **320-pixel outer viewport**, usable width was only 305 pixels. At that stronger, narrower test, 34 pages had document-level horizontal overflow of more than one pixel; the largest was 16 pixels. For example, [Ch26.html](book/html/Ch26.html) lets its chapter-title text extend beyond the coloured heading band. Many other cases involve nonwrapping inline mathematics. These are useful responsive-layout improvements, but I have not equated this narrower test with failure at 320 usable CSS pixels. [W3C's reflow guidance](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html) also distinguishes ordinary prose from content requiring a two-dimensional layout.

Consider allowing long chapter-title words to wrap inside their flex item. For oversized inline expressions, provide local, keyboard-operable scrolling or an appropriate display layout instead of letting the whole document widen. Do not solve overflow by hiding content or shrinking all body text.

The affected pages at 305 usable pixels were: `Ch10.S4`, `Ch11.S1`, `Ch2.S4`, `Ch22.S3`, `Ch22.S4`, `Ch24.S2`, `Ch24.Sx2`, `Ch26.S3`, `Ch26`, `Ch3.S2`, `Ch4.S1`, `Ch4.S2`, `Ch4.Sx2`, and `Chx6.Sx1`, `Sx2`, `Sx3`, `Sx4`, `Sx7`, `Sx8`, `Sx10`, `Sx11`, `Sx12`, `Sx14`, `Sx15`, `Sx16`, `Sx18`, `Sx19`, `Sx21`, `Sx23`, `Sx24`, `Sx25`, `Sx26`, `Sx27`, `Sx28` (all `.html`).

Combining that narrow outer viewport with text-spacing overrides made 135 pages exceed 320 pixels of document width, with a maximum of 407 pixels. The scan detected no vertical clipping in the checked text containers. Horizontal scrolling alone is not evidence of lost content under [WCAG 1.4.12](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html), so these stress results have not been counted as 135 failures. They are useful regression cases for future narrow-screen work.

The inspected worst-case solutions page included wide, nonwrapping inline expressions, such as [Chx6.Sx8.html, p13.m1](book/html/Chx6.Sx8.html). Repeating the spacing override at a 1000-pixel outer viewport on that page, Ch10.S4.html, and Ch26.html produced no document-level horizontal overflow.

### Make repeated description controls easier to identify

The 202 figure disclosures are named “Long description” or “Long description and data.” Their adjacent position gives context, and they are accessible native controls. Adding figure numbers, such as “Figure 21.2 — long description,” would make a controls list easier to use. Lack of `aria-describedby` or the obsolete `longdesc` attribute is not itself a defect when an accessible adjacent alternative already exists.

## What was checked successfully

“No failure found” below refers to the listed checks and scope, not a complete pass of every associated success criterion.

| Area | Evidence and result |
|---|---|
| Page identification and language | All 241 pages have nonempty, unique titles and `lang="en-US"`. |
| Headings and landmarks | Every page has exactly one H1 and one main landmark. No empty headings, skipped heading levels, duplicate IDs, or broken ARIA ID references were found. This does not assess the editorial usefulness of every heading. |
| Internal navigation | All 17,823 relative anchor links resolve to existing local targets and valid HTML fragments. The 118 external anchors were identified but not fetched. |
| Disclosures | All 443 native disclosures have nonempty summaries: 241 book-navigation controls, 154 figure descriptions with data, and 48 figure descriptions without data. |
| Images | All 203 images have nonempty alternatives and existing files. All 202 textbook figure images have adjacent expandable long descriptions; the other image is the author portrait. No general missing-alt defect was found. |
| Mathematics | 47,818 native MathML elements; no empty math, `merror`, or literal unconverted TeX found in rendered math text. Chrome exposes sampled ordinary math as structured `MathMLMath`, rather than merely exposing the TeX `alttext`. The header-substitution exception is documented above. |
| Data tables | 382 data tables, all with native `<th>` headers and rectangular grids without complex spans. There are 154 native figure-data captions, 223 valid `aria-labelledby` table names, two `aria-label` table names, and three constants tables in named scrolling regions. |
| Layout tables | 1,249 equation/alignment tables and one resource-link layout table were distinguished from data tables. A sampled equation table is exposed as `LayoutTable` in Chrome. They were not incorrectly flagged for lacking data-table headers. |
| Keyboard navigation | On a section page, Tab reaches Book contents; Enter expands it; Tab enters the links; Shift+Tab and Enter return to and collapse the summary. Focus has a visible three-pixel garnet outline. |
| Wide figures | Figure 21.2's named scrolling region is focusable. Arrow-key input moved its horizontal position from 0 to 320 pixels; Tab then reached the following description summary, and Enter opened it. No trap was observed in that path. |
| Prose in tables | Table 20.1 was visually inspected at a 320-pixel outer viewport. Its “Shape and role” prose wrapped and remained visible; the apparent fixed-width source spans did not constrain it because they are inline elements. |
| Reflow | All 241 pages checked with figure descriptions expanded at 320 usable CSS pixels; no document-level overflow beyond a one-pixel tolerance. Smaller usable widths are discussed separately above. |
| Local opening | Selected pages opened through `file:///` with the shared stylesheet and font available. Sampled images loaded successfully, including the point-group section. |
| Absent features | This snapshot has no embedded form inputs, custom buttons, video, audio, or scripted interactive controls. Relevant captioning, validation, dragging, and custom-widget tests were not applicable to this snapshot. Native disclosures and scrolling regions were tested. |

### Contrast and use of colour

The defined CSS text pairings meet the usual text thresholds: slate on white **14.28:1**, secondary slate on white **7.44:1**, garnet on white **9.21:1**, chapter gold on garnet **4.75:1**, and garnet on pale gold **7.90:1**. See [opchem.css:23](book/html/opchem.css:23) and [WCAG contrast guidance](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html).

All 187 generated SVG assets received a palette/markup scan, with selected graphical checks. Main essential text/stroke colours against white range from **4.86:1 to 14.28:1**. Pale fills generally have dark outlines or provide redundant emphasis. Multi-series examples use visible distinctions beyond colour, such as dash patterns, marker shapes, line thickness, or different curve shapes. No definite essential-curve contrast or colour-only failure was retained from this review.

This assessment did not count decorative pale borders as failed controls. In particular, the pale bands in the chemical-potential graphs trace curves already distinguished by dash patterns. Apparent orange SVG paths in two assets contain only a move command and draw no segment; they are not evidence of a visible low-contrast curve.

## Coverage and reproducibility

The three parallel source reviews covered page structure/navigation, images/mathematics, and tables/CSS. Browser checks used **Chrome 159.0.8154.34** on Windows, **axe-core 4.14.0**, loaded local fonts, and local read-only HTTP delivery. The checker source was injected in memory; it was not copied into the textbook directory.

The 510 axe runs comprised:

- **482 whole-site runs:** all 241 pages at outer viewport widths 320 and 1000 pixels, with every disclosure expanded.
- **28 closed-disclosure runs:** 14 representative pages at both widths: `index`, `Chx1`, `Chx4`, `Pt1`, `Ch1`, `Ch1.S1`, `Ch7.S4`, `Ch21.S1`, `Ch20.S2`, `Ch24.S1`, `Chx5.Sx1`, `Chx5.Sx2`, `Chx6.Sx8`, and `idx` (all `.html`).

Rule tags: `wcag2a`, `wcag2aa`, `wcag21a`, `wcag21aa`, `wcag22aa`, and `best-practice`. All runs completed without reported violations. Automated contrast checks returned manual-review items for mathematical glyphs; those were not silently treated as successful contrast checks. Shared CSS colour calculations and selected graphical checks provided additional evidence.

Additional whole-site browser measurements comprised 241 calibrated reflow runs and 241 narrow-width text-spacing stress runs. The spacing override used line height 1.5, paragraph spacing 2em, letter spacing 0.12em, and word spacing 0.16em. Detected overflow was investigated rather than automatically classified as a failure.

Description-quality sampling included a systematic every-fourth selection in Chapters 13–27, short-description outliers, and targeted Figures 4.5, 6.4–6.6, 7.8, 14.4, 18.2, 20.5, 21.2, 22.6, 25.1, and 26.1. This was not an exhaustive scientific validation of every description. Figure 21.2's full decision-tree transcription and Figure 22.6's isotope positions are particularly useful accessible alternatives.

The inspected HTML tree contained **617 files, 46,233,705 bytes**. Its audit fingerprint is SHA-256 `89aa89bb6457319b980eda2ec5afc29657a558a9404e726c895fb13631303a4f`, computed by sorting relative paths, then hashing each UTF-8 path, a null byte, and the binary SHA-256 digest of that file. The CSS SHA-256 is `1dd75702a374dcc2b9510e0f2a4da4e1368882e882f16193f520b5e3c3d2b9de`. These identify this local build; conclusions should not automatically be transferred to a later regeneration.

The complete HTML-tree fingerprint was recomputed at the end and matched. No textbook HTML, CSS, image, font, or data file changed during the browser tests.

## Final validation needed after repairs

Use the screen readers and browsers the institution will support to complete three student tasks: read and navigate a mathematical derivation; identify an isotope and retrieve its row's numerical data; and interpret a complex figure through its alternative and data table. Include a stacked mobile data card and a wide equation or diagram in that review. Speech and braille behaviour, table-header associations, reading order, and local scrolling should be assessed together.

Fix the header serializer at the build stage, regenerate the HTML, and confirm the ten isotope/ion labels and the three variable examples before rerunning the whole-site checks. A short regression test that checks these actual accessible labels would be more valuable than merely asserting that axe reports zero violations.
