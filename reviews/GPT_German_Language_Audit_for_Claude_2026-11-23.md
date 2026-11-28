Redacted copy: personal, account and planning details removed.

# German-language audit of OpenPChemTextbook2026

Prepared: 2026-11-23  
Audience: Claude or another editor implementing a later, explicitly authorized correction pass  
Audited source root: translations\de  
Audit output root: review-workspace

## Methodology summary and provenance

### Paraphrase of the user's request

Audit the current German edition under `translations/de` for the quality of its German and its translation: grammar, syntax, agreement, idiom, mistranslation, translationese, terminology, register, punctuation, compounds, residual English, and user-facing labels. Do not undertake a new scientific review unless a clear scientific error is encountered or a proposed language edit risks changing the science. Treat the entire `OpenPChemTextbook2026` tree as strictly read-only. Use several agents for a sustained review, continue digging until the marginal yield becomes unproductive, and deliver a comprehensive, implementation-oriented report for Claude. The report should state the method, number of agents, model/level, runtime evidence, and token usage where those data are actually available.

### Team, assignments, and model disclosure

The audit used **one coordinator and three subagents**: four Codex agents in total, with no model or reasoning-level overrides.

| Worker | Primary assignment | Later independent work |
|---|---|---|
| Coordinator | Corpus split, authorization boundary, initial consolidation, cross-book checks, final deduplication and assembly | Rechecked systematic families and reconciled the independent QA reports |
| Subagent 1 | Chapters 00–09, including opener/main/practice/solution TeX and early strings | Adversarial QA of the Chapters 19–27/global deep report |
| Subagent 2 | Chapters 10–18 and their strings | Adversarial QA of Chapters 10–18 and Chapters 00–09; cross-book micro-audit |
| Subagent 3 | Chapters 19–27, front matter, backmatter, late strings, and user-facing style labels | Global recurring-pattern pass, methodology draft, and micro-audit QA |

The exposed model description is **Codex, based on the GPT-5 family**. The exact deployment identifier and reasoning-effort level were not exposed by the runtime, so they are not guessed here. No subagent override was supplied. Per-agent and aggregate token counts were also not exposed; the report therefore says **not available** rather than inventing an estimate.

A brief local experiment with **Ollama `llama3:8b`** was attempted as a supplementary screener and then abandoned because its output was too noisy for this editorial task. It was not used as an adjudicator or source of evidence. **No retained finding, replacement, severity decision, coverage claim, or conclusion depends on Ollama.**

### Method

1. Three nonoverlapping chapter-band audits read the current TeX source, including openers, main sections, practices, and solutions. User-visible German Python-string values were distinguished from English keys, comments, identifiers, and scaffolding.
2. The first reports were consolidated by exact current location. An adversarial pass removed duplicates, false positives, scientifically unsafe wording changes, and LaTeX/Python-escaping risks.
3. All three chapter bands then received new-findings-only deep rereads. Whole-book sibling searches tested recurring patterns such as missing reflexive `sich`, malformed mathematical products, ambiguous denominator phrasing, literal-label syntax, dangling attachments, and compound spelling.
4. Cross-agent QA reopened every deep-pass candidate in context. In particular, it rejected many superficially plausible `mal` findings where `gleich`, `von`, `zu`, or another expression legitimately governed the entire dative product phrase.
5. The coordinator reconciled the four final queues. Three valid literal-label groups covering four sites had been dropped circularly by two reports as duplicates of one another; they are restored exactly once in the controlling manifest in Section XII.

### Coverage and read-only compliance

- All **339 TeX files** under `translations/de/src` were covered: **68,652 physical lines**. The agents read all 337 content files; `src/extlabels.tex` and `src/pilot_body.tex` were checked separately.
- All **102 German string modules** were covered: **8,032 physical lines**.
- All **four backmatter Python files** were covered: **1,737 physical lines**.
- The **175-line German style overlay**, the locked style guide, the termbase, current flags/fixes, and matching English passages needed to establish meaning were checked.
- This was a language/translation audit, not a fresh rendered-PDF, layout, accessibility, or scientific peer review.
- No file under `OpenPChemTextbook2026` was changed, deleted, renamed, generated, or created. The newest source-file modification observed under `translations/de/src` was `src/ch19_01.tex` at **2026-11-23 20:08:25 -05:00**, before the earliest audit artifact. All audit deliverables were written only under `review-workspace`.

### Verifiable timing evidence and its limits

All timestamps are America/New_York (`UTC-05:00`). Artifact timestamps are not presented as full agent runtimes: reading and reasoning began before files were created, agents ran concurrently, and the runtime did not expose exact turn starts or total elapsed time.

| Evidence | Timestamp or interval |
|---|---|
| Earliest visible audit artifact created | 2026-11-23 **20:37:55** |
| Initial band/string reports produced | **20:37:55–20:51:46** |
| Initial consolidated report created/last written | **20:54:55 / 20:58:23** |
| Chapters 10–18 deep pass, explicitly captured in-pass interval | **21:10:30–21:19:36** (9 min 6 s; not the full pass) |
| Chapters 10–18 adversarial QA completed | **21:28:29** |
| Cross-book micro-audit completed | **21:34:54** |
| Chapters 00–09 deep pass / adversarial QA completed | **21:39:55 / 21:47:40** |
| Chapters 19–27/global deep pass completed | **21:41:26** |
| Chapters 19–27/global QA, explicitly captured interval | **21:41:56–21:49:27** (7 min 31 s) |
| Final manifest reconciliation checkpoint | **21:55:07** |

The visible artifact-and-integration window reached **at least 1 hour 17 minutes 12 seconds** at that checkpoint. True total labor was longer, but exact per-agent and overall runtimes are not exposed and are not estimated.

## Executive verdict

The present German edition is already strong and unusually consistent for a translation of this size. This is a residual audit after a substantial earlier correction pass, not a first-pass diagnosis. The remaining problems are sparse in the chapter prose and cluster more strongly in generated figure/accessibility strings, front matter, and backmatter.

After the initial pass and the new-findings-only deep passes were independently pruned, this report controls:

- **178 high-confidence implementation groups covering 199 concrete edit sites**: the initial 20 ERROR plus 47 SHOULD-FIX groups, and 111 newly validated high-confidence groups;
- **41 medium-confidence review groups covering 44 sites**, which should be considered individually rather than applied mechanically;
- **3 optional polish groups covering 3 sites**, which are defensible as written and must not be treated as defects.

In total, the report and its normative annexes catalogue **222 groups covering 246 concrete sites**, excluding the open editorial/tooling decisions. The controlling deep-pass manifest is in Section XII. The adversarial QA files named there supersede the raw deep-pass reports wherever they conflict.

No source file was changed, deleted, or created anywhere under OpenPChemTextbook2026 during this audit.

## Authorization boundary

This report is not authorization to edit the German repository. The user explicitly permitted read access only for this audit. Do not modify anything under OpenPChemTextbook2026 unless the user gives a later, explicit write instruction.

## Scope and coverage

- All 339 TeX files under translations/de/src were covered: 68,652 physical lines.
- Three independent agents read all 337 content TeX files: all openers, main sections, practice problems, solutions, and six frontmatter files.
- The two remaining infrastructure files, src/extlabels.tex and src/pilot_body.tex, were checked separately; neither contains a language defect.
- All 102 German string modules were covered: 8,032 physical lines. English lookup keys, comments, identifiers, and empty extraction scaffolds were not mistaken for rendered German.
- Four backmatter Python files were audited: 1,737 physical lines.
- The 175-line German style overlay and its user-facing labels were checked.
- The locked German style guide and termbase were used as controlling references.
- Matching English source was consulted only where needed to establish meaning or identify a calque.

The chapter split was:

| Range | TeX files | TeX lines | String modules |
|---|---:|---:|---:|
| Chapters 00–09 | 127 | 24,641 | 39 |
| Chapters 10–18 | 102 | 22,372 | 31 |
| Chapters 19–27 plus front matter | 108 | 21,247 | 31 plus common.py |

This was a German-language and translation audit. It was not a new scientific peer review. Obvious scientific risks introduced by proposed wording were checked and removed. There was no fresh rendered-PDF, layout, or accessibility-tool audit.

## Historical context

The repository already records 842 chapter-level findings from an earlier pass: 42 errors, 337 should-fix items, and 463 suggestions. The associated fixes files indicate that the great majority were applied or consciously resolved. Those old records were used only as leads. Every item below was rechecked against the live source, and already-fixed wording is not repeated.

## Severity and implementation rules

- ERROR: an objective typo, agreement/syntax failure, residual mistranslation, or violation of a locked terminology rule.
- SHOULD-FIX: genuinely nonidiomatic, misleading, ambiguous, or English-shaped German for which the proposed repair preserves meaning.
- DEEP HIGH-CONFIDENCE: a new second-pass item that survived source reinspection and adversarial QA; treat it as part of the implementation queue even where the raw report originally called it `should-fix` rather than `error`.
- MEDIUM-CONFIDENCE REVIEW: a worthwhile but less objective fluency improvement; inspect individually and do not apply mechanically.
- OPTIONAL: defensible current German; change only if the author explicitly wants the polish.
- OPEN DECISION: an editorial, terminology-scope, layout, or tooling choice; never apply silently.

When implementation is authorized:

1. Preserve all labels, references, macros, equation environments, placeholders, registry keys, and computed values.
2. Do not alter the English source under book/src.
3. Apply ERROR and SHOULD-FIX items first. Keep OPTIONAL and OPEN DECISION items in a separate commit or leave them untouched.
4. Do not make broad synonym substitutions. Several apparently unusual forms are deliberate house style.
5. In Python string literals, preserve doubled TeX backslashes. A literal \b inside an ordinary Python string is a backspace escape.
6. Re-run the German build and the existing language/string checks after any authorized edits.

# I. Chapter TeX findings, Chapters 00–09

## T00-01 — SHOULD-FIX — src/ch00_01.tex:203–204

Current:

    Auf eine Energie in Kilokalorien angewandt, hinterlässt
    die falsche die Einheit $\mathrm{kcal^2\,kJ^{-1}}$, die keine Energie hat.

Replace with:

    Wenden wir den Faktor falsch herum auf eine Energie in Kilokalorien an, bleibt die unübliche
    Mischform $\mathrm{kcal^2\,kJ^{-1}}$ stehen; die Einheit Kilokalorie kürzt sich also nicht weg.

Reason: An Einheit hat keine Energie is unidiomatic. Do not say that the hybrid unit is not an energy unit: dimensionally, kcal² kJ⁻¹ still has the dimension of energy.

## T03-01 — SHOULD-FIX — src/ch03_01_solutions.tex:20

Current:

    Die Gleichung verbrennt zwei Mol Wasserstoff, also ist ...

Replace with:

    Nach der Gleichung verbrennen zwei Mol Wasserstoff, also ist ...

Reason: A chemical equation does not itself burn a substance.

## T04-01 — SHOULD-FIX — src/ch04_01_solutions.tex:4–5

Current:

    Jede Art, die Tintenmoleküle zwischen den Wassermolekülen unterzubringen, ist ein Mikrozustand,
    und da sich die Energie kaum ändert, sind sie etwa gleich wahrscheinlich.

Replace with:

    Jede Art, die Tintenmoleküle zwischen den Wassermolekülen unterzubringen, ist ein Mikrozustand;
    da sich die Energie kaum ändert, sind diese Mikrozustände etwa gleich wahrscheinlich.

Reason: Sie can be recovered semantically, but its nearest explicit plural antecedent is Tintenmoleküle. The explicit noun removes a real ambiguity.

## T07-01 — SHOULD-FIX — src/ch07_01.tex:106

Current:

    Gegen \(x_\mathrm{B}\) aufgetragen, hängt das molare Volumen von Ethanol und Wasser unter die
    Gerade durch, die ...

Replace with:

    Gegen \(x_\mathrm{B}\) aufgetragen, liegt das molare Volumen von Ethanol und Wasser unter der
    Geraden, die ...

Reason: Unter die Gerade durchhängen is awkward and case-unstable here.

## T07-02 — ERROR — src/ch07_02.tex:101

Current:

    Eine positive Zahl mal einer negativen ist negativ, also ist jeder Term ...

Replace with:

    Das Produkt aus einer positiven und einer negativen Zahl ist negativ, also ist jeder Term ...

Reason: Mal einer negativen is malformed in this construction.

## T07-03 — ERROR — src/ch07_02.tex:157–158

Current:

    Ein Mol Luft in seine reinen Komponenten zu zerlegen kostet mindestens ...,
    gleich mit welcher Maschine.

Replace with:

    Ein Mol Luft in seine reinen Komponenten zu zerlegen kostet mindestens ...,
    ganz gleich, welche Maschine eingesetzt wird.

Reason: Gleich mit welcher Maschine is not a complete idiomatic equivalent of regardless of which machine.

## T08-01 — SHOULD-FIX — src/ch08_01.tex:19–20

Current:

    Die Gleichgewichtszusammensetzung jedes Gemischs derselben Stoffe bei derselben Temperatur
    genügt dieser einen reinen Zahl.

Replace with:

    Die Gleichgewichtszusammensetzung jedes Gemischs derselben Stoffe bei derselben Temperatur
    erfüllt dieselbe, durch die dimensionslose Zahl \(K\) ausgedrückte Gleichgewichtsbedingung.

Reason: A composition does not einer Zahl genügen. Do not replace this with wird durch dieselbe Zahl bestimmt: the surrounding paragraph explicitly says that K alone does not uniquely determine the composition.

## T08-02 — SHOULD-FIX — src/ch08_02_practice.tex:47–48

Current:

    ... bei konstanten anderen beiden Stoffmengen ...

Replace with:

    ... wenn die beiden anderen Stoffmengen konstant gehalten werden ...

Reason: The adjective/determiner order is unidiomatic and obscures which amounts are fixed.

## T08-03 — SHOULD-FIX — src/ch08_03.tex:309–310

Current:

    In reinem Wasser sind die gelösten Ionen so wenige, dass \(\gamma_\pm\approx1\) ist ...

Replace with:

    In reinem Wasser ist die Konzentration der gelösten Ionen so gering, dass
    \(\gamma_\pm\approx1\) ist ...

Reason: Die Ionen sind so wenige is English-shaped. Konzentration, not the absolute number of ions in an unspecified sample, is the scientifically relevant quantity.

## T08-04 — SHOULD-FIX — src/ch08_04.tex:425

Current:

    Sie reichern sich im Kreislauf an und kosten Ausbeute ...

Replace with:

    Sie reichern sich im Kreislauf an und mindern die Ausbeute ...

Reason: Ausbeute kosten is a direct English calque.

## T09-01 — SHOULD-FIX — src/ch09_01.tex:383–384

Current:

    Ihre Enthalpie steigt stärker, um \(\Delta_\mathrm{r}H^\circ=...\)

Replace with:

    Ihre Enthalpie steigt um einen größeren Betrag, nämlich um
    \(\Delta_\mathrm{r}H^\circ=...\)

Reason: Steigt stärker, um does not idiomatically express a larger numerical increase.

## T09-02 — ERROR — src/ch09_02.tex:78–79

Current:

    die \val{s92-k-diff}~mV Unterschied sind die Streuung zwischen zwei Datensammlungen.

Replace with:

    der Unterschied von \val{s92-k-diff}~mV entspricht der Streuung zwischen zwei Datensammlungen.

Reason: Singular Unterschied conflicts with the plural article and verb.

## T09-03 — ERROR — src/ch09_02.tex:427

Current:

    Änderung der der freien Reaktionsenthalpie.

Replace with:

    Änderung der freien Reaktionsenthalpie.

Reason: Accidental duplicate article.

## T09-04 — ERROR — src/ch09_03.tex:50–51

Current:

    ... ein Satz von Zellen, die in Reihe geschaltet sind, der Pluspol jeder Zelle mit dem Minuspol
    der nächsten verbunden.

Replace with:

    ... ein Satz von Zellen, die in Reihe geschaltet sind, wobei der Pluspol jeder Zelle mit dem
    Minuspol der nächsten verbunden ist.

Reason: The English absolute construction was carried over without a finite German predicate.

## T09-05 — SHOULD-FIX — src/ch09_03_practice.tex:44–45

Current:

    Bei einer Hyperkaliämie steigt die Konzentration der Kaliumionen im Blut über ihren Normalbereich.

Replace with:

    Bei einer Hyperkaliämie steigt die Konzentration der Kaliumionen im Blut über den Normalbereich hinaus.

Reason: German requires über ... hinaus for exceeding a range.

# II. Chapter TeX findings, Chapters 10–18

## T10-01 — ERROR — src/ch10_01_practice.tex:8

Replace Änderungsrateen with Änderungsraten.

## T10-02 — SHOULD-FIX — src/ch10_02.tex:334–335

Current:

    Die Luft enthält $p/(RT)$ ... \SI{\val{s102-no-cair}}{\mole\per\litre} Moleküle

Replace with:

    Die Stoffmengenkonzentration der Luft beträgt
    $p/(RT)$ ... \SI{\val{s102-no-cair}}{\mole\per\litre}

Reason: The recast is clearer and terminologically exact. The original is understandable technical shorthand, so this is not classified as an objective error.

## T10-03 — SHOULD-FIX — src/ch10_02_practice.tex:29–30

Current:

    Die Luft enthält \SI{\val{s102-no-cair}}{\mole\per\litre} Moleküle

Replace with:

    Die Stoffmengenkonzentration der Luft beträgt
    \SI{\val{s102-no-cair}}{\mole\per\litre}

Reason: Same construction as T10-02; both rendered occurrences require the same decision.

## T10-04 — SHOULD-FIX — src/ch10_03.tex:150–151

Current:

    Das ist die Aussage, die Abschnitt~\ref{sec-ch08-shifting} für eine Reaktion in einem einzigen
    Schritt beiläufig gemacht hat, jetzt hergeleitet.

Replace with:

    Damit ist nun die Aussage hergeleitet, die Abschnitt~\ref{sec-ch08-shifting} für eine Reaktion
    in einem einzigen Schritt beiläufig gemacht hat.

Reason: Jetzt hergeleitet has no clean syntactic attachment.

## T10-05 — SHOULD-FIX — src/ch10_03.tex:364–365

Current:

    In diesem Augenblick beträgt das Technetium-99m den Anteil \val{s103-bmax} des anfänglichen
    Molybdän-99

Replace with:

    In diesem Augenblick beträgt der Anteil des Technetium-99m, bezogen auf die anfängliche Menge
    an Molybdän-99, \val{s103-bmax}

Reason: A nuclide itself does not idiomatically einen Anteil betragen.

## T10-06 — ERROR — src/ch10_03.tex:420

Replace Änderungsrateen with Änderungsraten.

## T10-07 — ERROR — src/ch10_04.tex:431–432

Current:

    Über einen weiten Temperaturbereich ist das Arrhenius-Diagramm selbst eines einzelnen Schritts
    gekrümmt, ihre Aktivierungsenergie ändert sich also mit der Temperatur.

Replace with:

    Über einen weiten Temperaturbereich ist das Arrhenius-Diagramm selbst eines einzelnen Schritts
    gekrümmt, die Aktivierungsenergie dieses Schritts ändert sich also mit der Temperatur.

Reason: Ihre has no grammatically viable antecedent: Diagramm is neuter and Schritt is masculine.

## T10-O1 — OPTIONAL — src/ch10_05.tex:252–253

Current:

    Ziehen der Wurzel auf beiden Seiten ergibt mit $(ab)^{1/2}=a^{1/2}b^{1/2}$ die Beziehung

Optional replacement:

    Ziehen wir auf beiden Seiten die Wurzel, so ergibt sich mit
    $(ab)^{1/2}=a^{1/2}b^{1/2}$ die Beziehung

Reason: The current nominal construction is stiff but grammatical.

## T11-01 — ERROR — src/ch11_03.tex:310

Replace Änderungsrateen with Änderungsraten.

## T11-02 — ERROR — src/ch11_03.tex:312

Replace Änderungsrateen with Änderungsraten.

## T11-03 — ERROR — src/ch11_03_solutions.tex:54

Replace Änderungsrateen with Änderungsraten.

There are no high-confidence main-text findings in Chapters 12–14 or 17–18. The three occurrences of vier Mal in Chapters 10, 15, and 16 are intentionally correct under the locked house style and must not be changed to viermal.

# III. Chapter TeX findings, Chapters 19–27

## T19-01 — SHOULD-FIX — src/ch19_04.tex:249–258

Current structure:

    Der Mittelwert ... beträgt \SI{...}{...}, sodass
    \begin{align*}
      \Delta &= ...\\
             &= \SI{\val{s194-pa-hf-ev}}{\electronvolt}
    \end{align*}
    ist, mit \SI{\val{s194-eNA}}{\kilo\joule\per\mole} pro Elektronenvolt, und
    $|\chi_\mathrm{F}-\chi_\mathrm{H}|=...$.

Replace the surrounding prose with:

    Der Mittelwert der beiden Bindungen gleicher Atome beträgt
    \SI{\val{s194-pa-hf-mean}}{\kilo\joule\per\mole}. Damit erhalten wir
    \begin{align*}
      \Delta&=\SI{\val{s194-D0-HF}}{\kilo\joule\per\mole}\\
      &\quad-\SI{\val{s194-pa-hf-mean}}{\kilo\joule\per\mole}\\
      &=\SI{\val{s194-pa-hf-exc}}{\kilo\joule\per\mole}\\
      &=\SI{\val{s194-pa-hf-ev}}{\electronvolt}.
    \end{align*}
    Mit dem Umrechnungsfaktor
    \SI{\val{s194-eNA}}{\kilo\joule\per\mole} je Elektronenvolt gilt
    $|\chi_\mathrm{F}-\chi_\mathrm{H}|=\val{s194-pa-hf-ev}^{1/2}=\val{s194-pa-hf}$.

Retain the following sentence beginning Der Überschuss ist.

Reason: The finite verb of sodass ... ist is delayed across a four-line display, after which the sentence resumes with the English-shaped mit ... pro Elektronenvolt. The revised conversion sentence deliberately says Umrechnungsfaktor; do not equate one electronvolt directly with a molar energy.

## T26-O1 — OPTIONAL — src/ch26_01.tex:74–80

Current:

    Diese Summe,
    \begin{equation}
      Q=\sum_i\mathrm{e}^{-\beta E_i},
      \label{eq-ch26-can-Q}
    \end{equation}
    ist die \term{kanonische Zustandssumme}.

Optional replacement:

    Diese Summe ist die \term{kanonische Zustandssumme}:
    \begin{equation}
      Q=\sum_i\mathrm{e}^{-\beta E_i}.
      \label{eq-ch26-can-Q}
    \end{equation}

Reason: The recast is shorter, but the current appositional display is standard mathematical German. Do not count it as a defect. If this optional change is made, verify the preferred house placement of equation punctuation relative to \label.

No other current chapter-text defect met the high-confidence threshold in Chapters 19–27.

# IV. Frontmatter findings

## FM-01 — SHOULD-FIX — src/frontmatter_instructors.tex:17–20

Current:

    Der Text liegt als \LaTeX{} in \path{book/src/}, eine Datei je Abschnitt, mit den Übungen und
    Lösungen in eigenen Dateien. ... Die Datenwerte stehen in \path{book/registry/data.json}, jeder
    mit seiner Quelle, die Bilder anderer Urheber in \path{book/registry/images.json} mit ihren Lizenzen.

Replace with:

    Der Text liegt im \LaTeX{}-Format unter \path{book/src/} vor, mit einer Datei je Abschnitt und
    eigenen Dateien für Übungen und Lösungen. Keine Zahl im Text ist von Hand getippt. Die
    Datenwerte stehen jeweils mit ihrer Quelle in \path{book/registry/data.json}; die Bilder anderer
    Urheber stehen mit ihren Lizenzen in \path{book/registry/images.json}.

Reason: The first sentence uses a loose English apposition; the last joins independent locative statements by commas and omits the second verb.

## FM-02 — SHOULD-FIX — src/frontmatter_instructors.tex:47–50

Current:

    fünf Prüfer lasen den Entwurf dann unabhängig voneinander, auf Fachinhalt, Zahlen, Stil,
    Didaktik und den Build; ein Redakteur entschied über ihre Befunde

Replace with:

    fünf Prüfer prüften den Entwurf dann unabhängig voneinander auf Fachinhalt, Zahlen, Stil,
    Didaktik und den Build; ein Redakteur entschied, wie mit ihren Befunden umzugehen war

Reason: Einen Entwurf auf etwas lesen is not idiomatic, and one normally decides how to handle findings rather than entscheidet über Befunde.

## FM-03 — SHOULD-FIX — src/frontmatter_preface.tex:68–69

Current:

    Fünf unabhängige Prüfer lasen jeden Entwurf auf Fachinhalt, Zahlen, Stil, Didaktik und den
    technischen Build. Ein Redakteur entschied dann über ihre Befunde.

Replace with:

    Fünf unabhängige Prüfer prüften jeden Entwurf auf Fachinhalt, Zahlen, Stil, Didaktik und den
    technischen Build. Ein Redakteur entschied dann, wie mit ihren Befunden umzugehen war.

Reason: Same repeated calque as FM-02.

## FM-04 — SHOULD-FIX — src/frontmatter_instructors.tex:60–61

Current:

    Prüfer melden; nur der Redakteur ändert den Text.

Replace with:

    Prüfer melden ihre Befunde; nur der Redakteur ändert den Text.

Reason: Bare Prüfer melden is incomplete in this sense.

## FM-05 — SHOULD-FIX — src/frontmatter_instructors.tex:79–81

Current:

    wenn Sie dieses Buch nennen, auf die Lizenz verlinken und Ihre Änderungen angeben.

Replace with:

    wenn Sie dieses Buch als Quelle angeben, auf die Lizenz verlinken und Ihre Änderungen angeben.

Reason: Ein Buch nennen does not idiomatically express the licensing instruction credit this book.

## FM-06 — SHOULD-FIX — src/frontmatter_preface.tex:43–44

Current:

    enden mit einer ähnlichen Aufgabe, die Sie selbst versuchen können.

Replace with:

    enden mit einer ähnlichen Aufgabe, die Sie selbst bearbeiten können.

Reason: One can sich an einer Aufgabe versuchen, but not idiomatically eine Aufgabe versuchen.

## FM-07 — SHOULD-FIX — src/frontmatter_preface.tex:46–47

Current:

    Kästen Aus der Praxis verbinden die Physik mit Labor, Medizin und Industrie, während ein
    Rückblick ein Stück ihrer Geschichte erzählt.

Replace with:

    Kästen \emph{Aus der Praxis} verbinden die Physik mit Labor, Medizin und Industrie, während
    ein \emph{Rückblick} ein Stück der Fachgeschichte erzählt.

Reason: Ihrer is ambiguous and attaches most readily to the nearest feminine noun, Industrie, while the English refers to the history of the subject.

## FM-08 — OPTIONAL — src/frontmatter_preface.tex:89–93

Current:

    Die Quelldateien, ... sind alle offen, damit andere ... auf seiner Grundlage ein eigenes
    beginnen können.

Optional replacement:

    Die Quelldateien, das Datenregister, die Skripte und die Regeldateien, nach denen die Agenten
    arbeiteten, stehen sämtlich offen zur Verfügung, damit andere das Buch verbessern, um
    ausgelassene Themen erweitern oder auf seiner Grundlage ein eigenes Buch beginnen können.

Reason: The current wording is understandable, and ein eigenes is a valid ellipsis. If polished, preserve the intended openness and reusability; frei zugänglich alone can narrow the meaning to mere access.

## FM-09 — SHOULD-FIX — src/frontmatter_preface.tex:100–102

Current:

    Jedes Kapitel durchlief eine unabhängige Sprachprüfung und die Prüfungen des Builds auf
    Barrierefreiheit, Zahlen und Satz.

Replace with:

    Jedes Kapitel durchlief eine unabhängige Sprachprüfung sowie Build-Prüfungen zu
    Barrierefreiheit, Zahlen und Drucksatz.

Reason: Prüfungen des Builds suggests that the build itself is examined, while Satz can mean a sentence rather than typesetting.

# V. Backmatter and generated-data findings

## BM-01 — SHOULD-FIX — backmatter/strings_back.py:15

Replace:

    Jede Zeile liest sich als Gleichung:

with:

    Jede Zeile ist als Gleichung zu lesen:

Reason: Liest sich als is a direct English calque in this context.

## BM-02 — SHOULD-FIX — backmatter/strings_back.py:140–142

Replace:

    dem Datenregister des Buches, derselben Datei, die die Rechnungen lesen

with:

    dem Datenregister des Buches, derselben Datei, die von den Rechenskripten eingelesen wird

Reason: Calculations do not read a file; programs or scripts do.

## BM-03 — ERROR — backmatter/strings_back.py:142–144

Current:

    ausgewertete Referenzdaten, etwa Stoffeigenschaften von Fluiden, die aus an viele Experimente
    angepassten Referenzgleichungen berechnet sind.

Replace with:

    empfohlene Referenzdaten, etwa aus Referenzgleichungen berechnete Stoffeigenschaften von
    Fluiden; die Gleichungen sind an zahlreiche Experimente angepasst.

Reason: The locked termbase maps evaluated data to empfohlen, not ausgewertet. The current relative clause can also attach grammatically to Fluiden instead of Stoffeigenschaften.

## BM-04 — SHOULD-FIX — backmatter/strings_back.py:159–160

Current:

    Diese Tabellen stellen die Werte der Karten nebeneinander, die am häufigsten verglichen werden.

Replace with:

    Diese Tabellen stellen die am häufigsten miteinander verglichenen Werte der Karten nebeneinander.

Reason: The current relative clause most readily modifies Karten, although the values are what is compared.

## BM-05 — SHOULD-FIX — backmatter/strings_back.py:174–179

Current fragment:

    Standarddruck ...; Ionen in wässriger Lösung nach der Konvention, dass H$^{+}$(aq) die
    Bildungsenthalpie und die Entropie null hat.

Replacement German:

    Standarddruck $p^\circ=\SI{1}{\bar}$; für Ionen in wässriger Lösung gilt die Konvention, dass
    Bildungsenthalpie und Entropie von H$^{+}$(aq) gleich null gesetzt werden.

Implementation warning: this is an ordinary Python string. The source literal must contain doubled TeX backslashes:

    Standarddruck $p^\\circ=\\SI{1}{\\bar}$; ...

Reason: The current semicolon is followed by a fragment, and eine Größe null haben is not idiomatic.

## BM-06 — SHOULD-FIX — backmatter/strings_back.py:192–195

Replace the phrase:

    auf der Ein-Bar-Basis des Buches

with:

    bei dem im Buch verwendeten Standarddruck von \SI{1}{\bar}

Implementation warning: in the Python source literal, write:

    bei dem im Buch verwendeten Standarddruck von \\SI{1}{\\bar}

Reason: Ein-Bar-Basis is an English compound calque.

## BM-07 — ERROR — backmatter/strings_data.py:90

Replace:

    "Eisen, alpha"

with:

    "α-Eisen"

Reason: Alpha is residual English/spelled-out Greek in a rendered German card title. The file already uses α-D-Glucose and β-Carotin.

## BM-08 — SHOULD-FIX — backmatter/strings_data.py:75, 93, 96–98, 100, 103, 112, 117, 122, 128

Apply these exact compound corrections:

| Line | Current | Replacement |
|---:|---|---|
| 75 | Chlorid-Ion | Chloridion |
| 93 | Wasserstoff-Ion | Wasserstoffion |
| 96 | Hydroxid-Ion | Hydroxidion |
| 97 | Hydrogenphosphat-Ion | Hydrogenphosphation |
| 98 | Hydrogensulfat-Ion | Hydrogensulfation |
| 100 | Wasserstoff-Molekülion, Diwasserstoff-Kation | Wasserstoffmolekülion, Diwasserstoffkation |
| 103 | Dihydrogenphosphat-Ion | Dihydrogenphosphation |
| 112 | Kalium-Ion | Kaliumion |
| 117 | Permanganat-Ion | Permanganation |
| 122 | Distickstoff-Kation | Distickstoffkation |
| 128 | Disauerstoff-Kation | Disauerstoffkation |

Reason: These are ordinary German technical compounds, which the house style writes together. Names containing oxidation-state parentheses, such as Kupfer(II)-Ion, are a separate justified case and must not be globally altered.

## BM-09 — SHOULD-FIX — backmatter/strings_data.py:376

Replace:

    Spin-Bahn-Kopplungskonstante (Grundzustand, {0})

with:

    Spin-Bahn-Konstante (Grundzustand, {0})

Reason: The locked termbase distinguishes Spin-Bahn-Kopplung from Spin-Bahn-Konstante.

## BM-10 — SHOULD-FIX — backmatter/strings_data.py:381–386

Replace all three occurrences of:

    Ortho-para-Umwandlung

with:

    Ortho-Para-Umwandlung

Reason: The coordinated nominal combining forms take parallel capitalization, matching the chapter text.

## BM-11 — SHOULD-FIX — backmatter/strings_data.py:479–480

Current:

    Sättigungskorrelation für gelösten Sauerstoff (Süßwasser unter Luft, {0}~atm, {1}--{2})

Replace with:

    Sättigungskorrelation für gelösten Sauerstoff
    (Süßwasser im Gleichgewicht mit Luft bei {0}~atm, {1}--{2})

Reason: Süßwasser unter Luft is not idiomatic and does not state the saturation condition clearly.

# VI. User-visible string findings, Chapters 00–09

All nine items in this section are classified SHOULD-FIX. They are rendered German values, not English dictionary keys or comments.

## S00-01 — SHOULD-FIX — strings/ch00_01.py:61

Current:

    Energien pro Mol, logarithmische Achse: RT bei Raumtemperatur liegt unter Wasserstoffbrücke,
    sichtbaren Photonen, kovalenten Bindungen und Verbrennung.

Replace with:

    Energien pro Mol, logarithmische Achse: RT bei Raumtemperatur liegt unter den Energien einer
    Wasserstoffbrücke, sichtbarer Photonen, kovalenter Bindungen und einer Verbrennung.

Reason: The current coordination mixes a bare singular with dative plurals and omits the relation actually being compared.

## S00-02 — SHOULD-FIX — strings/ch00_02.py:73

Current:

    ... dass jede Halbwertszeit dieselbe waagerechte Strecke und denselben senkrechten Abfall
    ausmacht, einen Faktor ein halb.

Replace with:

    ... dass jede Halbwertszeit dieselbe waagerechte Strecke umfasst und die Konzentration dabei
    jeweils um den Faktor ein halb abnimmt.

Reason: Einen Faktor ein halb is left unattached.

## S01-01 — SHOULD-FIX — strings/ch01_02.py:23–24

Current:

    Erwärmen von #0 auf #1 K erhöht den Anteil schneller als #2 m/s von #3 auf #4.

Replace with:

    Erwärmen von #0 auf #1 K erhöht den Anteil der Moleküle mit Geschwindigkeiten über #2 m/s
    von #3 auf #4.

Reason: Den Anteil schneller als lacks the noun to which the comparison belongs and can make schneller appear to modify erhöht.

## S02-01 — SHOULD-FIX — strings/ch02_01.py:17–18

Current:

    Schema eines Systems in seiner Grenze: Wärme und Arbeit, die hineingehen, zählen positiv,
    solche, die es verlassen, negativ.

Replace with:

    Schema eines Systems innerhalb seiner Systemgrenze: Wärme und Arbeit, die hineingehen, zählen
    positiv, solche, die es verlassen, negativ.

Reason: A system is not idiomatically in seiner Grenze.

## S05-01 — SHOULD-FIX — strings/ch05_03.py:41–42

Current:

    Die Kurve des idealen Gases steigt um Kilojoule pro Mol, flüssiges Wasser bleibt nahe null.

Replace with:

    Die Kurve des idealen Gases steigt um mehrere Kilojoule pro Mol, flüssiges Wasser bleibt nahe null.

Reason: Um Kilojoule requires a quantity word in German; the English plural means several kilojoules.

## S06-01 — SHOULD-FIX — strings/ch06_04.py:39–40

Current:

    Ihre Summe, die durchgezogene Kurve, steigt bis zu einem Maximum vom #8-Fachen der thermischen
    Energie ...

Replace with:

    Ihre Summe, die durchgezogene Kurve, steigt bis zu einem Maximum in Höhe des #8-Fachen der
    thermischen Energie ...

Reason: Ein Maximum vom ...-Fachen is not idiomatic for the numerical height of a maximum.

## S07-01 — SHOULD-FIX — strings/ch07_04.py:94

Current:

    Zwei Phasendiagramme von Benzol und Toluol: Die Dampfkurve liegt auf der benzolreichen Seite der
    Flüssigkeitskurve, bei fester Temperatur und bei #0 atm.

Replace with:

    Zwei Phasendiagramme von Benzol und Toluol, eines bei fester Temperatur und eines bei #0 atm:
    Die Dampfkurve liegt jeweils auf der benzolreichen Seite der Flüssigkeitskurve.

Reason: The current placement makes both conditions appear to apply simultaneously to one diagram.

## S07-02 — SHOULD-FIX — strings/ch07_04.py:140

Current:

    Offene Quadrate, durch eine gestrichelte Linie verbunden, gemessen, fallen ...
    Gefüllte Kreise, durch eine durchgezogene Linie verbunden, gemessen, fallen ...

Replace with:

    Gemessene offene Quadrate, die durch eine gestrichelte Linie verbunden sind, fallen ...
    Gemessene gefüllte Kreise, die durch eine durchgezogene Linie verbunden sind, fallen ...

Reason: The isolated postposed gemessen has no natural attachment.

## S08-01 — SHOULD-FIX — strings/ch08_03.py:41–42

Current:

    Die beiden kreuzen sich bei einhalb bei pH #5, ... mit einer gepunkteten waagerechten Linie bei einhalb.

Replace with:

    Die beiden kreuzen sich bei einem Anteil von jeweils einem Halb bei pH #5, dem pKa-Wert, den
    eine gepunktete senkrechte Linie markiert; eine gepunktete waagerechte Linie liegt bei einem Halb.

Reason: Einhalb is not the standard spelling or inflected form here; after bei, ein Halb becomes einem Halb. The recast also removes the unclear final mit attachment.

# VII. User-visible string findings, Chapters 10–18

## S10-01 — SHOULD-FIX — strings/ch10_02.py:46–47

Current:

    Konzentration und Logarithmus sind gegen die Zeit gekrümmt, ihr Kehrwert ist eine Gerade.

Replace with:

    Konzentration und Logarithmus sind gegen die Zeit gekrümmt; der Kehrwert der Konzentration ist
    eine Gerade.

Reason: Ihr can refer to the coordinated plural or to Konzentration; the intended third plot is specifically the reciprocal concentration.

## S10-02 — ERROR — strings/ch10_03.py:27

Replace:

    Anteil beta, aus reinem alpha

with:

    Anteil in der β-Form, aus reiner α-Lactose

Reason: Lowercase English alpha/beta remains in a German CSV heading.

## S10-03 — ERROR — strings/ch10_03.py:28

Replace:

    Anteil beta, aus reinem beta

with:

    Anteil in der β-Form, aus reiner β-Lactose

Reason: Same residual-English and terminology defect as S10-02.

## S12-01 — SHOULD-FIX — strings/ch12_02.py:38–39

Current:

    Von #0 bis #1 s wird die Glocke pro zehnfacher Zeit etwa dreimal so breit, ihr Maximum fällt.

Replace with:

    Von #0 bis #1 s wird die Glocke mit jeder Verzehnfachung der Zeit etwa dreimal so breit;
    ihr Maximum sinkt.

Reason: Pro zehnfacher Zeit is not idiomatic; the semicolon also repairs the comma splice.

## S12-02 — SHOULD-FIX — strings/ch12_02.py:51–52

Current:

    Diffusionszeit gegen Strecke, doppelt-logarithmisch: Geraden der Steigung #0; eine Synapse
    dauert unter einer Mikrosekunde, ein Zentimeter Wasser Stunden.

Replace with:

    Diffusionszeit gegen Strecke, doppelt-logarithmisch: Geraden der Steigung #0; Glutamat
    diffundiert in weniger als einer Mikrosekunde durch den synaptischen Spalt, Sauerstoff in
    mehreren Stunden durch einen Zentimeter Wasser.

Reason: A synapse does not itself last for a diffusion time, and ein Zentimeter Wasser Stunden is an overly compressed ellipsis. The replacement names the two plotted processes.

## S13-01 — ERROR — strings/ch13_04.py:19

Replace:

    beide Spalte offen

with:

    beide Spalten offen

Reason: Plural agreement.

## S13-02 — ERROR — strings/ch13_04.py:29

Replace:

    Elektronen, beide Spalte offen (berechneter Durchlauf)

with:

    Elektronen, beide Spalten offen (berechneter Durchlauf)

Reason: Same plural-agreement error as S13-01.

## S13-03 — ERROR — strings/ch13_04.py:58–64

Apply all three literal-label repairs:

| Current | Replacement |
|---|---|
| beschriftet mit einfallende Welle | mit „einfallende Welle“ beschriftet |
| beschriftet mit gebeugte Welle | mit „gebeugte Welle“ beschriftet |
| mit direkter Strahl beschriftet | mit „direkter Strahl“ beschriftet |

Reason: These are literal nominative label texts. Without quotation marks, their uninflected forms clash with dative mit. German quotation marks also follow the style guide.

## S16-01 — SHOULD-FIX — strings/ch16_01.py:34

Replace:

    beschriftet mit konstant

with:

    mit „konstant“ beschriftet

Reason: Konstant is literal figure text, not a free adverbial complement.

## S17-01 — SHOULD-FIX — strings/ch17_02.py:54–55

Current:

    in Einheiten von eins durch pi mal den Bohrschen Radius hoch drei

Replace with:

    in Einheiten von eins geteilt durch das Produkt aus pi und dem Bohrschen Radius hoch drei

Reason: The current spoken-math wording can be parsed as (1/π) × a₀³; the intended unit is 1/(πa₀³).

## S17-02 — ERROR — strings/ch17_03.py:58–59

Current:

    3p des Natriums spaltet in zwei Niveaus im Abstand von #0 reziproken Zentimetern auf

Replace with:

    Das 3p-Niveau des Natriums spaltet sich in zwei Niveaus im Abstand von #0 reziproken
    Zentimetern auf

Reason: Aufspalten is reflexive when the level is the thing that splits; the current sentence lacks sich and a natural nominal head.

## S18-01 — SHOULD-FIX — strings/ch18_03.py:65

Current:

    die senkrechte Achse zeigt die erste Ionisierungsenergie von #2 bis #3 eV, gemessen außer dem
    berechneten Wert des Wasserstoffs.

Replace with:

    die senkrechte Achse zeigt die erste Ionisierungsenergie von #2 bis #3 eV; alle Werte sind
    gemessen, mit Ausnahme des berechneten Werts für Wasserstoff.

Reason: Gemessen außer dem berechneten Wert is a dangling modifier.

## S18-02 — ERROR — strings/ch18_04.py:46

Current:

    Die Konfiguration 2s² 2p² spaltet in die Terme ³P, ¹D und ¹S auf, ³P in drei eng benachbarte
    Niveaus.

Replace with:

    Die Konfiguration 2s² 2p² spaltet sich in die Terme ³P, ¹D und ¹S auf, der Term ³P wiederum
    in drei eng benachbarte Niveaus.

Reason: Aufspalten is reflexive here. Naming der Term also removes the abrupt second ellipsis.

# VIII. Initial-pass findings summary

| Area | Errors | Should-fix | Optional |
|---|---:|---:|---:|
| Chapter TeX, 00–09 | 5 | 10 | 0 |
| Chapter TeX, 10–18 | 6 | 4 | 1 |
| Chapter TeX, 19–27 | 0 | 1 | 1 |
| Front matter | 0 | 8 | 1 |
| Backmatter/generated data | 2 | 9 | 0 |
| User-visible strings, 00–09 | 0 | 9 | 0 |
| User-visible strings, 10–18 | 7 | 6 | 0 |
| Total | 20 | 47 | 3 |

This table records the initial consolidated pass only. The validated deep-pass additions and the combined totals are in Section XII.

The late chapter string modules, common.py, the user-facing labels in opchem-de.sty, and the two infrastructure TeX files produced no additional high-confidence finding **in the initial pass**. The later whole-book deep searches did identify additional late-string and global-pattern sites, listed in the Section XII manifest.

# IX. Open editorial and tooling decisions — not defects

Do not silently implement any item in this section.

1. Whole-book B21: generated Quellen pages retain English locator/source notes beyond citation titles. The author must choose between translating those notes and adding a German notice that they remain in English.
2. Whole-book B23: Effizienz for FRET transfer efficiency and Flasche for a gas cylinder are correct in context. The forbidden-form rules in the termbase need narrower scope; the source occurrences do not need replacement.
4. Front matter: whether to add German-source paths to frontmatter_instructors.tex, and how the German title/translation line should relate to the English DOI in frontmatter_copyright.tex, were already reserved for the author.
5. Chapter 19: frontal for axial overlap is a deliberate terminology choice.
6. Chapter 20: freies Paar in compact figure labels deliberately abbreviates freies Elektronenpaar for available width.
7. Chapter 21: the compact table heading Linear, Rotationen is a layout choice; Lineare Funktionen, Rotationen is clearer only if it fits.
8. Chapter 22: Fingerprint-Bereich and bemaltes Bienenstockbrett remain weak-evidence terminology choices, not objective errors.
9. Chapter 23: radiativ beside strahlungslos and Geschwindigkeitsgleichungen rather than field-specific Ratengleichungen are recorded editorial choices.
10. Chapter 24/backmatter: Relaxationsrate is the usual NMR term but conflicts with the overbroad rule never Rate. Add a scoped termbase exception rather than rewriting the local occurrences blindly.
11. Chapter 25: Multiplikationsregel versus Chapter 4’s Abzählregel awaits a book-wide choice. Configuration tuples printed by \val still use commas; German semicolon formatting requires value-format tooling, not manual prose edits.
12. Chapter 27: aktivierter Komplex is deliberately bridged to Übergangszustand. The statistical mechanics/statistical thermodynamics naming choice also remains editorial.

# X. Explicitly accepted wording and false positives

- The locked style requires separated computed number words such as vier Mal so steil. Do not change the current vier Mal occurrences in Chapters 10, 15, or 16 to viermal.
- The predicate following the display in src/ch05_04.tex:108–113 is normal mathematical German; no edit is warranted.
- Die Rydberg-Konstante followed by its displayed definition and ist eine Wellenzahl in src/ch17_01.tex:235–240 is normal mathematical prose.
- The analogous appositional construction in src/ch26_01.tex:74–80 is defensible; it is listed only as optional polish.
- Equation punctuation and lower-case continuation after a display are acceptable when the display is grammatically integrated into the sentence.
- English inside \engl, historical quotations, work titles, software names, license names, identifiers, and source-code comments is intentional.
- No unintended informal du was found.
- No actionable residual English prose was found in the chapter TeX files.
- Proper-name compounds and the book’s locked forms, including freie Enthalpie, Reaktanten, Stoffmengenanteil, Geschwindigkeitskonstante, Realgasfaktor, and Arrhenius-Diagramm, were not normalized away.
- Hyphens in species names containing oxidation-state parentheses are intentional and are not covered by BM-08.

# XI. Initial-pass implementation note

The steps below describe the initial consolidated pass. Section XII-G supersedes them with the final combined order after the deep passes.

1. Correct the initial 20 ERROR groups.
2. Correct the initial 47 SHOULD-FIX groups, preserving macros and placeholders exactly.
3. Run the German TeX build, generated-card/backmatter build, string completeness checks, and existing accessibility checks.
4. Inspect rendered front matter, affected figure descriptions, data cards, and the two display-heavy chapter passages.
5. Present the three OPTIONAL items to the author as a separate choice.
6. Keep all OPEN DECISION items unchanged until the author decides them.

For audit traceability, the range reports used to construct this file are:

- review-workspace\german_audit_ch00_09.md
- review-workspace\german_audit_ch10_18.md
- review-workspace\german_audit_ch19_27_frontback.md
- review-workspace\german_audit_strings_ch00_09.md
- review-workspace\german_audit_strings_ch10_18.md
- review-workspace\german_audit_adversarial_QA.md

The adversarial QA report supersedes the raw range reports wherever they conflict. In particular, it removes the three vier Mal false positives, corrects three scientifically unsafe proposed rewrites, downgrades two defensible constructions, and adds the Python escaping warning.

# XII. Controlling deep-pass manifest and final totals

This section is the controlling handoff for the new-findings-only deep passes. It must be read together with Sections I–VII, which contain the 67 initial ERROR/SHOULD-FIX groups in full detail.

## XII-A. Final queue totals

| Queue | Finding groups | Concrete sites | Implementation status |
|---|---:|---:|---|
| Initial ERROR + SHOULD-FIX findings in Sections I–VII | 67 | 81 | Implement when write authorization is later granted |
| Validated deep-pass high-confidence additions | 111 | 118 | Implement when write authorization is later granted |
| **Combined high-confidence implementation queue** | **178** | **199** | Controlling required queue |
| Deep-pass medium-confidence review items | 41 | 44 | Review individually; do not apply mechanically |
| Initial OPTIONAL items | 3 | 3 | Author choice only |
| **All catalogued findings, excluding open decisions** | **222** | **246** | Includes required, review, and optional queues |

The 111 deep high-confidence groups are the result after cross-agent QA, not the much larger raw candidate counts. The QA passes deliberately removed grammatical mathematical idioms, accepted house style, duplicate locations, unsafe scientific reinterpretations, and case findings in which an external governor legitimately licensed dative.

## XII-B. Normative annexes and precedence

The deep queue is intentionally maintained as a manifest plus audited annexes so that Claude can see both the proposed edit and the adversarial decision that admitted or rejected it.

| Range/family | Raw report containing full current/replacement text | Controlling QA decision file |
|---|---|---|
| Chapters 00–09 | `review-workspace\german_deep_pass_ch00_09.md` | `review-workspace\german_deep_QA_ch00_09.md` |
| Chapters 10–18 | `review-workspace\german_deep_pass_ch10_18.md` | `review-workspace\german_deep_QA_ch10_18.md` |
| Chapters 19–27 and global patterns | `review-workspace\german_deep_pass_ch19_27_global.md` | `review-workspace\german_deep_QA_ch19_27_global.md` |
| Cross-book micro-audit | `review-workspace\german_crossbook_microaudit.md` | `review-workspace\german_crossbook_microaudit_QA.md` |

Precedence for implementation:

1. The retained-ID lists below decide whether a deep finding exists in the final queue.
2. A `MODIFY` replacement or range in a QA file overrides the raw report.
3. For a `KEEP` decision whose QA row says to retain the original proposal, take the exact current text and replacement from the paired raw report.
4. A `DROP` decision must not be implemented, even if the raw report sounds persuasive.
5. The circular-deduplication correction in XII-E overrides both affected QA files.
6. Preserve all TeX macros, placeholders, labels, Python escaping, and computed values exactly.

## XII-C. Retained deep high-confidence IDs

### Chapters 00–09 — 25 groups / 25 sites

Retain from `german_deep_QA_ch00_09.md`:

`H06`, `H07`, `H12`, `H13`, `H14`, `H17`, `H19`, `H21`, `H28`, `H36`, `H38`, `H41`, `H46`, `H48`, `H53`, `H55`, `H56`, `H57`, `H58`, `H59`, `H60`, `H61`, `H62`, `H65`, and upgraded `M07`.

Important QA modifications include safer replacements for `H14`, `H21`, `H59`, `H61`, and `M07`. Use the QA wording, not the raw proposal, for those items.

### Chapters 10–18 — 29 groups / 31 sites

Retain from `german_deep_QA_ch10_18.md`:

- Individual findings: `H02`, `H10`–`H13`, `H15`, `H17`–`H29`.
- Mathematical-product findings: `MLT02`, `MLT06`–`MLT13`.
- Upgraded former suggestion: `S07`.

`H18` and `H26` each cover two concrete occurrences. Use the corrected QA replacements for `H02`, `H15`, `H22`, and `H28`.

### Chapters 19–27 and global patterns — 48 groups / 48 sites

Retain from `german_deep_QA_ch19_27_global.md`:

- Reflexive verbs: `A01`–`A08`.
- True mathematical-product/case defects: `B01`–`B05` and `B07`–`B27`.
- Factor/denominator grouping: `C01`–`C05`.
- Other syntax: `E01`, `E02`, `E05`, `E07`.
- Locked terminology/compound spelling: `F01`–`F05`.

The QA file corrects the ranges of `B13` and `B21` and supplies safer replacements for `B27` and `E05`.

### Cross-book micro-audit — 9 groups / 14 sites after reconciliation

Retain from `german_crossbook_microaudit_QA.md`:

- Standalone fraction wording: `E01`–`E04`.
- Literal labels: `L01` and `L04`.

Also retain the three label groups restored in XII-E: `L02`, `L03`, and `L05`. Together, the nine micro-audit groups cover fourteen concrete occurrences.

## XII-D. Retained medium-confidence review IDs

These 41 groups cover 44 sites. They are not part of the automatic implementation queue.

### Chapters 00–09 — 26 groups / 29 sites

`H01`, `H02`, `H04`, `H08`, `H23`, `H24`, `H29`, `H30`, `H32`, `H33`, `H39`, `H44`, `H47`, `H50`, `H54`, `H63`, `H64`, `M02`, `M03`, `M05`, `M09`, `M10`, `M16`, `M17`, `M22`, `M24`.

`H50` covers two sites and `H64` covers three. The QA file contains the safe wording for every retained item.

### Chapters 10–18 — 13 groups / 13 sites

`H01`, `H09`, `H16`, `S01`, `S03`, `S04`, `S05`, `S08`, `S10`, `S11`, `S13`, `S15`, `S17`.

### Chapters 19–27/global — 2 groups / 2 sites

`E08` and `G01`.

The cross-book micro-audit contributes no medium-confidence item after QA.

## XII-E. Circular-deduplication correction — retain once

The global QA dropped four label sites because the raw micro-audit contained them. The micro-audit QA then dropped the same sites because the raw global report contained them. Both judgments correctly recognized duplicates, but taken together they would remove valid findings from the final queue. The following three groups, covering four sites, therefore belong canonically to the micro-audit queue and must be implemented once:

### Restored L02 — `strings/ch23_01.py:60–61`

Current:

    der Bereich ab #2 nm ist schattiert und mit sichtbar beschriftet

Replace with:

    der Bereich ab #2 nm ist schattiert und mit „sichtbar“ beschriftet

Reason: `sichtbar` is literal label text; bare `mit sichtbar` lacks a grammatical nominal complement.

### Restored L03 — `src/ch17_03.tex:102–103` — two sites

Replace both literal-label constructions:

| Current | Replacement |
|---|---|
| `Teilbild a, beschriftet mit erwartet` | `Teilbild a, mit „erwartet“ beschriftet` |
| `Teilbild b, beschriftet mit beobachtet` | `Teilbild b, mit „beobachtet“ beschriftet` |

Reason: The participles reproduce literal panel labels and need quotation marks.

### Restored L05 — `src/ch27_01.tex:85–87`

Replace:

    mit Produkte beschriftet

with:

    mit „Produkte“ beschriftet

Reason: `Produkte` is the exact printed label. Without quotation marks, `mit` would require dative plural `Produkten`.

## XII-F. Deep-pass false positives that must stay unchanged

The QA files contain the full rejection record. Especially important:

- Do not change grammatical concessive uses such as `gleich welcher`, `gleich woher`, or `gleich wie groß` merely because `unabhängig davon` is more common.
- Do not treat every dative-looking noun after `mal` as an error. First establish what governs the complete product phrase.
- Do not replace accepted mathematical constructions such as `von einer Funktion gelöst`, `schießt über`, or `liest sich als` solely for stylistic preference.
- Do not rewrite transitive `aufspalten` when an expressed agent splits an expressed object; add `sich` only to the retained intransitive sites.
- Preserve valid compounds such as `zweieinhalb`; only the retained standalone `einhalb` sites are affected.
- Keep the locked separated form `vier Mal`; all proposed changes to `viermal` were rejected.

## XII-G. Final authorized implementation order

If the user later grants write permission:

1. Implement the 67 detailed ERROR/SHOULD-FIX groups in Sections I–VII.
2. Implement the 111 deep high-confidence groups selected in XII-C and XII-E, following QA precedence.
3. Build and run the existing German language/string checks; inspect every affected generated description and display-heavy passage.
4. Review the 41 medium-confidence groups with the author before applying them.
5. Keep the three OPTIONAL items and all OPEN DECISION items separate.

This audit report is not itself write authorization.


