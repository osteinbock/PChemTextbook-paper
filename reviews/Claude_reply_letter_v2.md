Redacted copy: personal, account and planning details removed.

# Reply to the reviews of version 1

Version 2 of the open physical chemistry textbook answers every item of the two reviews: the editor-in-chief's
161 comments ([001]–[161]) and the 896 findings of the agentic GPT review (PC-001–PC-896). Each entry says
what changed, or why nothing did. Changes made for no review item are listed at the end with their reason.

## Comments of the editor-in-chief

**OS [001]** — Change. "[month year]" is gone from the title page, the citation and the preface (twice); each now
prints "November 2026" from one macro in `src/frontmatter_version.tex`, which also sets the version, so the title
page, citation and preface cannot disagree. No other placeholder date is in the book.

**OS [002]** — Change, as decided in D1. The citation names Oliver Steinbock as the author and Claude in the
citation itself: "O. Steinbock, *Physical Chemistry: A living, adaptable textbook*, version 2.0 (November 2026),
written with Claude Opus 5.5 (Anthropic), https://doi.org/…". The title page, About the authors and the preface signature
are unchanged.

**OS [003]** — [removed]

**OS [004]** — Change, as decided in D8. Section 25.1 gains an optional Derivation box, "The most probable
configuration by Lagrange multipliers," after the paragraph that names the most probable configuration and asks
for its shape. It explains why one multiplier per condition works, finds
N_i/N = e^(−α) e^(−βε_i), and identifies β = 1/k_BT from d ln W = β dE and dS = dE/T. The two sentences before
it say that the rest of the section reaches the same shape by the shorter reservoir route and does not need the
box, so a lecturer can skip it; Chapter 26 still builds on the reservoir route. C25.2 gains a part (e) that repeats
its maximization with the multipliers. The multiplier symbol α is the one entered in `notation.md` §7.

**OS [005]** — Change (D10). Figure 4.6 becomes the first page of Carnot's text in Thurston's English translation (1897),
cropped at the top as you asked; the images agent places it with the caption you approved, which explains Carnot's
"meteors". The text around it now names that page: the book "opens with heat as the cause of the great motions on Earth,
from the winds to the rivers (Figure 4.6)". The sentence that described the plate (hot body A, cold body B) keeps the
engine Carnot imagined, without the plate's letters, and adds your point in one sentence: "in a steam engine or the
gasoline engine of a car, a connecting rod and a crank turn the back-and-forth motion of such a piston into the rotation
of a shaft."

**OS [006]** — Change. Section 27.1 now introduces transition-state theory through the kinetic scheme, as two
elementary steps: A + B ⇌ AB‡ in quasi-equilibrium, then AB‡ → P, the crossing of the pass. One sentence says how
this differs from the pre-equilibrium of Section 10.5 (the complex is a configuration on its way over the top, not
an intermediate in a well, and only complexes moving toward the products count). The rate of crossing comes from
the flux argument (see PC-007), and Derivation 27.1 follows the same two steps. Figure 27.1 shows the crossing as a
forward arrow over a short stretch at the top. The Lead and the Eyring subsection say the same in one clause each.

**OS [007]** — No change. As you decided (D15), the 1927 Solvay photograph is not added: its photographer, Benjamin
Couprie, died in 1962, so the photograph is protected in Belgium until January 1, 2033, and every Commons copy is
under a deletion request. Section 14.2 keeps the conference in words.

**OS [008]** — Change, as decided in D19, but not in this chapter. The Bunsen–Kirchhoff spectroscope engraving goes
beside the opening of Section 17.3, where the sodium doublet is resolved; the images agent checks its rights on the
file page, crops the top panel and places it after the chapter merges. No Chapter 21 file changes.

**OS [009]** — Change. The photograph is cropped by 10% at the bottom, which removes the flowering plants, and is
set wider (0.61 instead of 0.55 of the column) so that it keeps its height. The long description no longer
mentions the plants, and the crop is recorded in the image registry.

**OS [010]** — Change, as decided (D9). The strontium-clock photograph goes into Section 0.1, beside the cesium
definition of the second, if its NIST page states public domain; the STM photograph is not added, since Section 15.2
already shows STM output. The images agent checks the license, records the image in `registry/images.json`, and
places it after the chapter edits are merged, so the Chapter 0 text is not changed for it yet.

**OS [011]** — No change in Chapter 5. As you decided (D12), the micrograph of the membrane-electrode assembly goes
unmodified into the fuel-cell subsection of Section 9.3, which names the membrane and electrodes it shows; the images
agent places it there with its BY-SA credit and the author's false-color note. Section 5.1 treats the fuel cell only
as a thermodynamic limit, which the layers would not help.

**OS [012]** — Change, placed in the images pass. The photograph of critical opalescence in 3-picoline–D₂O ampoules
(CC BY 4.0) and the one sentence on critical opalescence beside the cloud-point sentence of Section 7.4 are left to the
images agent, which checks the license on the article page, downloads the file with your approval, records the crop in `registry/images.json` and writes the caption. The caption must say which of the
two critical points of this closed-loop system the ampoules show.

**OS [013]** — Change. The outline files now carry the titles as the book prints them, with the serial comma:
0.1, 0.2, 2.1, Chapters 11, 12, 14 and 15, 13.1, 14.4 and 24.3. Section 15.2 is "Boxes in more dimensions and
tunneling", without the comma the outline had, because that is its title in the book. The plan-doc discussion in
the Part II outline keeps its original wording.

**D8** — Change. Decision 3 of the Part V outline ("no Lagrange multipliers anywhere in Part V") stays as written and
is now followed by a dated note that D8 (OS, 2026-11-21) reversed it: an optional Derivation box with Lagrange
multipliers in Section 25.1, with the reservoir route still the main line and a challenge part that repeats the
result with the multipliers.

**OS [014]** — Deferred to the images step. You chose two panels (10 and 120 min) of the Liu et al. micrographs
(D14), after the license is read on the article page. The images agent places the figure in the corrosion
subsection of Section 9.3 with the two sentences on chromium-depleted grain boundaries, next to the sentence on the
chromium film of stainless steel.

**OS [015]** — Change. The practice and challenge label column is now as wide as the chapter's widest possible label
plus 0.45 em, so labels never touch their text and every item of a chapter lines up.

**OS [016]** — Change, as decided in D22. Every titled box prints label, colon and title ("In practice: …",
"Example 22.1: …") in both editions, with no-break spaces so that neither the label nor the colon ends a line alone.

**OS [017]** — Change, with OS [016].

**OS [018]** — Change. Figure 13.11 stays in the head-on geometry that Davisson and Germer used, as you decided (D16):
two parallel incoming rays and two parallel outgoing rays, the extra path of the left ray drawn thick and labeled
Δs = d sin θ, with θ measured from the normal, as Eq. 13.23, Example 13.4, and the two-slit passage use it. A
redraw as Bragg's reflection by planes and a two-panel version were tried in the release-candidate round; you kept
the head-on drawing alone. Bragg's law got one sentence after the definition of electron diffraction ("Notice that
Eq. 13.23 is not Bragg's law of X-ray crystallography, nλ = 2d sin θ_B, which measures its angle θ_B from planes of
atoms inside the crystal rather than from the normal to the crystal face"), and, as you approved on November 22,
an In practice box right after it, "Bragg's law and X-ray crystallography". The box refers to the Bragg drawing, a
figure of its own placed just before it (Figure 13.12: θ_B from the planes, d sin θ_B on the way in and out, 2θ_B to
the direct beam; the later figures of the chapter are now 13.13 and 13.14). It derives nλ = 2d sin θ_B, finds the
0.282 nm spacing of the planes of sodium chloride from the Cu Kα1 wavelength and the measured 2θ_B = 31.7° of its
strongest reflection, and closes with the Braggs' Nobel Prize of 1915 and what the method later gave, Franklin's
photograph behind the double helix of DNA and Kendrew's X-ray model of myoglobin. The sentence after the box now
begins "The condition of Eq. 13.23 also tells us", so that it cannot be read as referring to Bragg's law.

**OS [019]** — Change. After Eq. 14.1 the passage now reads "This is the time-independent Schrödinger equation."
The claim that it cannot be derived is gone, and so are its two repetitions: the plausibility paragraph now says that
the equation follows from the time-dependent equation later in the section (Derivation 14.1), which is the postulate,
and the time-dependent equation is introduced with "This equation, not Eq. 14.1, is the postulate." The index keeps an
entry "Schrödinger equation" beside the new "time-independent Schrödinger equation".

**OS [020]** — Change. The label in Figure 14.3 now breaks after "area" and reads "area / between / −σ and +σ /
= 0.683"; in the redrawn figure no line of it reaches the dotted lines.

**OS [021]** — Change. The A look back box now ends "The group photograph of the participants is not free to use until
2033, but can be found online." No image is added, and the earlier request to consider the photograph is withdrawn.

**OS [022]** — Change. The title of Section 15.2 is now "Boxes in more dimensions and tunneling", and the subsection
"Two walls, and a wave that must vanish at both" of Section 15.1 loses its comma in the same way. In the book-wide
title pass the chapter title gains its serial comma, "Confinement, tunneling, and vibration" (NEW-ch15-1); the
example title "How stiff is the bond in HCl, and how far does it stretch at absolute zero?" joins two clauses and
keeps its comma.

**OS [023]** — Change. The preface sentence now reads exactly "Throughout the text, Math notes show each mathematical
step where it is needed, so that no one has to turn to an appendix in the middle of an explanation."

**OS [024]** — Change. The constants page now reads exactly "The relative uncertainty is the estimated uncertainty
divided by the value of the constant, using values recommended by CODATA." The sentence is written by the page's
generator (`compute/make_constants.py`), so it survives every rebuild.

**OS [025]** — Change. The Key idea of 0.2 now opens "Exponential decay describes a quantity that falls by equal
fractions in equal times"; the rest is as before. The chapter summary, built from the Key ideas, follows.

**OS [026]** — Change. The Trinity sentence now reads "During the first nuclear test at Trinity in 1945, Enrico Fermi
stood about ten miles (16 km) from the explosion and, from how far the blast wave shifted falling scraps of paper,
estimated its yield as 10,000 tons of TNT, 48% of the official 21 kilotons." It is the only sentence on Trinity left
after the rework of 0.3 (OS [155]).

**OS [027]** — Change, with OS [155]. The Fermi story no longer trails the subsection. It is reduced to the sentence
above, inside the new subsection "Tools for estimates", where it names the kind of problem that the paragraph
describes; the 2.5 m shift and the 2021 reassessment are gone.

**OS [028]** (Chapter 1 opener) — Change. "Why it matters" no longer claims that the ideal gas law "fails by a factor
  of two". It now gives the chapter's own case: carbon dioxide at 320 K and 125 bar occupies only 32% of the volume
  the law predicts (Section 1.3, Z = 0.316, through `\val`). The opener also gets its serial commas.

**OS [029]** — No change (decision D33). The ideal gas law is the limit p → 0 at every temperature, and the body
already calls it "a limiting law, which every gas approaches more closely the lower its pressure"; a gas at low
enough pressure is far from condensation automatically.

**OS [030]** — Change. The caption of Figure 1.1 now reads "A demonstration by Otto von Guericke, inventor of the air
pump, in an engraving from his book of 1672; …". The claim has a new registry entry, `history.guericke-air-pump`
(Harsch, Aviation, Space, and Environmental Medicine 78, 1075 (2007): the first air pump, 1650; Linda Hall Library:
he built the pump himself).

**OS [031]** — Change. "The two families in Figure 1.5" → "The two families of curves in Figure 1.5".

**OS [032]** — Change. Your sentence: "The compression factor of hydrogen (not shown) also increases from the start,
reaching 1.38 at 600 bar." The number and the spacing come from the same `\val` and `\SI` as before.

**OS [033]** — Change. The opener's "Why it matters" now begins with your sentence, "Engines, batteries, and metabolic
processes all transform energy, and thermodynamics tells us where that energy goes." The second sentence keeps the
content of the old one without the bookkeeping image: "The first law states the rule: energy moves between a system
and its surroundings as heat and as work, and none of it is created or lost." The rest of the box reads on from it.

**OS [034]** — Change. The Key idea now reads "Energy crosses the boundary of a closed system only as heat or as work;
although $q$ and $w$ individually depend on the path, their sum, $\Delta U=q+w$, depends only on the initial and final
states." Your two sentences are joined by a semicolon because a Key idea is one sentence. Your "individually" stays,
because it sets the parts against the sum; "heat and work" becomes the symbols $q$ and $w$, because the first clause
has just named heat and work and the sum in the same clause is written in symbols. The chapter summary, built from
the Key ideas, follows.

**OS [035]** — Change. The literal replacement would leave "can be warmed in For example", so the first sentence now
ends "can be warmed in more than one way" (in place of "in two quite different ways"), and the next one starts "For
example, a hot plate under the beaker …".

**OS [036]** — Change. The sentence about heat or work "stored inside" the system is gone. The lead now ends
"Thermodynamics accordingly tracks changes in a system's internal energy and the energy transferred across its
boundary as heat or work, and the first law of thermodynamics connects the two." This also replaces the next
sentence, "The rule of that account …", whose referent the new wording removed.

**OS [037]** — Change. "counted where it crosses that boundary" → "counted as it crosses that boundary".

**OS [038]** — Change. The walls paragraph now opens with your sentence, "System walls are also classified according
to whether they permit energy transfer as heat." The next sentence still defines a diathermic wall by the temperature
difference across it, so the lead into diathermic and adiabatic walls is unchanged.

**OS [039]** — Change. The sweeping "no measurement … reveals how it was warmed" is replaced by your sentence: "If
the water ends in the same equilibrium state, its internal energy is the same whether it was heated on a hot plate or
warmed by stirring." The sentence before it now says the energy is "eventually" shared among the random molecular
motions, which agrees with OS [040]. We reread the whole section for precision about heat, work, and boundaries.
Apart from your items, the only places that needed a change are the two raised by the GPT review, PC-137 and PC-138,
and the misconception opener (below); the reread found nothing else to change. The lead's "Nothing in the warmed
water records which way the energy arrived" stays: it speaks of the two samples that end at the same temperature, so
it is the same claim as your sentence.

**OS [040]** — Change. The figure discussion now says that the stirrer "first sets [the water] swirling; friction
within the liquid then turns this ordered motion into the random motion of its molecules." Caption (a) of Fig. 2.3
gains the same point in one clause, because a caption must make sense on its own. The drawing, its alt text and its
long description describe the apparatus and stay as they are.

**OS [041]** — Change. Section 6.3 now has two paragraphs on the classification of phase transitions, after the
paragraph on the sign and size of the Clapeyron slope. The first calls melting, vaporization, and sublimation
first-order transitions: the chemical potential is continuous, its first derivatives, the molar entropy and the
molar volume, jump, and the Clapeyron equation applies. The second describes second-order transitions (continuous
entropy and volume; jumps in the heat capacity, the expansion coefficient, and the isothermal compressibility),
shows in one sentence why the Clapeyron equation becomes 0/0 and how equal molar volumes give Ehrenfest's equation
dp/dT = Δα/Δκ_T, and a short third paragraph names the transitions now called continuous: the lambda transition of helium-4 at
2.18 K (BIPM, ITS-90 guide), where the heat capacity rises to a sharp, nearly logarithmic peak, the critical point,
where it grows without bound, and the Curie point of iron. No new subsection or figure.

**OS [042]** — Change. The Key idea now gives the mechanism instead of the bare entropy rule: "An engine running in
cycles between two reservoirs converts at most the fraction 1 − T_cold/T_hot of the heat it absorbs into work, because
the heat it rejects must carry off all the entropy it took in." The chapter summary follows.

**OS [043]** — Change. "The rest of the energy—more than half of the heat released by the fuel—left the plants as heat
in warm water and air." "Energy originally supplied" became "heat released by the fuel", the phrase of the preceding
sentence; the statement holds for all three fleets (32.0, 32.7 and 43.9% converted).

**OS [044]** — Change. "the gasoline engine of a car".

**OS [045]** — Change. "William Thomson, who was made Baron Kelvin in 1892 and is better known as Lord Kelvin."

**OS [046]** — Change. The paragraph now opens "The two adiabatic steps make this possible, because they change the
temperature of the gas without any heat flow", which follows on from "Every step is reversible, so the gas exchanges
heat with each reservoir only while its own temperature equals that of the reservoir." The rest of the paragraph,
which said the same thing again, is shortened to two sentences.

**OS [047]** — Change. The lead-in "Two rules for logarithms and powers carry the derivation" and the Math note are
deleted. Each rule is now named once, at the step that uses it in Derivation 4.3: ln(a/b) = −ln(b/a) after the heats,
1/x^a = (1/x)^a and (x^a)^b = x^{ab} in the volume step (rewritten with PC-464).

**OS [048]** — Change. The book did not show it; Section 4.2 checks the state-function property only on two paths of an
ideal gas. A new paragraph after the Carnot result covers any reversible cycle with a mesh of narrow Carnot cycles
between closely spaced adiabats: no heat flows on the adiabats, so the sum over the strips is the sum along their
outer zigzag, which in the limit takes up the same heats at the same temperatures as the path, and ∮đq_rev/T = 0 for
every reversible cycle. It replaces the paragraph "Seen through entropy",
which anticipated the next subsection (OS [049]). The paragraph works with the ideal gas and ends by pointing to the
Clausius statement later in the section, which extends the result to any working substance. No figure.

**OS [049]** — Change. Four repeats removed or shortened in Section 4.3, with every equation, example and number kept:
the sentence that restated the Fig. 4.5a caption; the paragraph "Seen through entropy" (now the OS [048] paragraph); the
temperature-scale paragraph (with PC-574); and the paragraph on the equivalence of the Kelvin and Clausius statements,
from eight sentences to six. With OS [046], [050] and [051], these cuts partly pay for the new OS [048] paragraph and
the piston-and-crank sentence of OS [005]; Section 4.3 is 60 words longer than in version 1 (4364 against
4304).

**OS [050]** — Change. "Such an engine would take the entropy q_hot/T_hot out of its one reservoir and pass none on,
because work carries no entropy. The total entropy would fall, which the second law forbids."

**OS [051]** — Change. The Clausius statement stays; the freezer example is now qualitative: "Heat that passed by itself from the cold inside of a freezer
to the warmer kitchen would lower the entropy of the freezer more than it would raise that of the kitchen (Eq. 4.7
with the direction of the heat reversed), and the total entropy would fall."

**OS [052]** — Change. The Clausius inequality now opens in order: "The entropy balance that limits engines holds for
any small step of any process. A closed system takes in the heat đq from surroundings that stay at the temperature
T_sur (the T of Eq. 4.4). The surroundings lose the entropy đq/T_sur, while the entropy of the system changes by dS.
The total entropy cannot fall, so …". This also gives PC-081's closed-system premise.

**OS [053]** — Change. "Some crystals retain frozen-in disorder, such as the orientations of the CO molecules in solid
carbon monoxide or the arrangement of the hydrogens in ice, and so keep a residual entropy at T = 0." The next
sentence, on glasses and mixed crystals, follows on without change. The box now opens "A common reading of the third
law is …" (no "Many students").

**OS [054]** — Change. The Math note in Section 5.2 now ends "…which makes it the test for exactness, known as
Euler's criterion (or the Euler reciprocity relation)", where "it" is now spelled out as "the equality of the mixed
derivatives", with an index entry. The note already points to Section 2.5,
where exact differentials are introduced; Chapter 0 does not treat them, so there is no Math part to cite. Section 7.1
speaks of the "equality of mixed second derivatives", which agrees.

**OS [055]** — Change. Gas-only mixtures now use $x_\mathrm{B}$ throughout Section 7.2, as `notation.md` §3 decided
on November 13: the partial pressures, Derivation 7.2, the two mixing equations (their labels and numbers are
unchanged), the Math note on $x\ln x$, Figure 7.2 with its axis, term labels and long description, the carbon dioxide
box, and P7.8, P7.9, P7.12 and C7.4 with their solutions. Three sentences that used to say "with $x$ written for $y$"
now say that the same equations hold with the mole fractions of the liquid. At its first use in Section 7.4, $y_\mathrm{A}$
is now explained in one clause: the mole fraction of A in the vapor, written with $y$ to keep it apart from the mole
fraction $x_\mathrm{A}$ of the liquid beside it. Sections 7.4 and 7.5 keep $y$ wherever a vapor stands beside its
liquid. The stale clause of Section 7.1 ("but written with $x$ for a liquid", against Chapter 1's $x_\mathrm{B}$ for
gases) is gone. Chapter 8's gas reactions are left to its own editor.

**OS [056]** — Change. The x-axis of Fig. 7.4 now reads "Mole fraction of ethanol in the liquid, $x_\mathrm{ethanol}$",
and Fig. 7.9, which has the same axis, follows. The four places in the text that name this axis, and P7.26, now write
$x_\mathrm{ethanol}$; in P7.26 the vapor's $y_\mathrm{C_2H_5OH}$ of the same sentence becomes $y_\mathrm{ethanol}$ so
that the two symbols match. The activity coefficients ($\gamma_\mathrm{C_2H_5OH}$) and the benzene labels
($x_\mathrm{C_6H_6}$ in Fig. 7.3 and the eutectic text) are unchanged; whether they should follow is on the morning
list.

**OS [057]** — Change. "At its copper" now reads "At its copper electrode, copper ions rather than hydrogen ions
took up the electrons", in the sentence after the corrected description of Daniell's cell (PC-819).

**OS [058]** — Change. The Key idea of Section 10.4 now reads "A rate constant often rises with temperature as
$k=A\exp(-E_\mathrm{a}/RT)$, …", and the first reading of the equation is limited to "For a positive activation
energy, the equation says that k is the factor A multiplied by a number between 0 and 1 …". The section's own
counterexample, $2\,\mathrm{NO}+\mathrm{O_2}$ with a negative activation energy, stays as it is. The chapter summary,
built from the Key ideas, follows.

**OS [059]** — Change. The predator–prey sentence of Section 11.3 now names the classic pair in parentheses: "a
population of prey and a population of predators that eat them (hares and lynx, for example)". Nothing else changed.

**OS [060]** — Change. "Chemical clock" is now "chemical oscillator" in the sentence you cited and at the three other
places where it named an oscillator (the section lead, the flaw of the Lotka–Volterra model, and the property a model
needs), because "clock reaction" names a different class, such as the iodine clock. The headings that use "clock" as
a metaphor ("A clock that runs downhill", "Bromide switches the clock", the title of Example 11.3) stay unless you
want them changed.

**OS [061]** — Change. The simulated OH line of Figure 24.2 now sits at 2.60 ppm, the shift of ethanol in CDCl₃ in
the SDBS spectrum you cited (SDBS No. 1300; recorded in the registry with its conditions). It is now
clearly apart from the CH₃ triplet, the right inset shows the triplet alone, and the alt text and long description
follow. The opening paragraph quotes 2.60 ppm, the figure moved to just after it (PC-057), and the caption still
says that the spectrum is computed, not recorded, and adds that the OH line moves with concentration. The exchange
paragraph now gives the concentration effect with both measured values: 1.32 ppm for a trace of ethanol in CDCl₃,
2.60 ppm in an ordinary sample, and 4.63 ppm for a trace in (CD₃)₂SO.

**OS [062]** — Change. The smelting reaction now stands in the sentence as one line, split only at the arrow, so
print shows it unbroken and the HTML edition can still wrap it on a phone.

**OS [063]** — Change (D27). The step labels of the three mechanism displays of Section 10.5 now follow the
reactions in a second aligned column, as the plain numbers the prose uses: "2NO ⇌ (NO)₂   (1, −1), fast",
"Br₂ + M → 2Br + M   (1)", "A + M ⇌ A* + M   (1, −1)". The rule is in `formatting.md` §6. The Chapman mechanism of
Section 23.3 gets the same change in its own chapter.

**OS [064]** — Change. The source of the v1 recipe was Songsaeng, Goddard and Gupta, RSC Adv. 13, 30002 (2023), a
cerium-plus-ferroin vial. The paragraph is now descriptive: bromate, a little bromide and malonic acid in sulfuric
acid, catalyst last; ferroin (red) and ferriin (blue) make the cycle visible, and the mechanism is written for
cerium, the classic catalyst, with ferroin acting in the same way. Your recipe from the Commons page (0.35 M H₂SO₄,
0.35 M NaBrO₃, 0.088 M NaBr, 0.14 M malonic acid, 1.04 mM ferroin, 4 mL in a 5 cm dish) is now a registry entry, and
every number that came from the old recipe follows it: Example 11.3 (bromate 0.35 mol/L, bromide 88 mmol/L; critical
bromide 1 → 5 µmol/L; Your turn 5×10⁻⁷ → 2×10⁻⁶ mol/L), the misconception box of 11.3 (bromate about 7×10⁴ times the
critical bromide), and the practice item with twice the bromate (critical bromide 1×10⁻⁵ mol/L, bromide must fall
9×10³-fold). The sentence on the radical step now reads "oxidizes Ce(III) to Ce(IV), or ferroin to ferriin in a
ferroin recipe". The photograph with the recipe in its caption is placed by the images agent after the merge; the
caption values already come from the compute script.

**OS [065]** — Change. The period paragraph now opens with your sentence, "Some stirred Belousov–Zhabotinsky solutions
undergo periodic color changes, with oscillation periods ranging from seconds to minutes." The measured 68.6 s and
53.6 s and the cycle-counting detail are gone; the sentences on stirring, temperature and running down stay. The same
69 s appeared in the section lead and in the chapter opener; both now say the mixture changes color "again and again
with a regular beat". The practice item that counts oscillations keeps its given periods, now for "one
Belousov–Zhabotinsky recipe".

**OS [066]** — Change (your decision D37). The In practice box "A clock in a vial" is deleted, because the recipe now
sits with the photograph. Its safety sentence moved to the end of the recipe paragraph, with sodium bromate, the
salt of the new recipe: "Sodium bromate is a strong oxidizer and the mixture releases bromine, so the reaction belongs
in a fume hood, with eye protection."

**OS [067]** — Change. The factor $N_\mathrm{A}$ of Eq. 12.12 now stays on the first line, in the numerator of the
fraction, $k_\mathrm{d}=4\pi\times2r_\mathrm{A}\times k_\mathrm{B}N_\mathrm{A}T/(3\pi\eta r_\mathrm{A})$, and the line
that held it alone is gone (written as "× $N_\mathrm{A}$" after the fraction, the line was too wide for a 320 px
screen); the two lines that follow ($8k_\mathrm{B}N_\mathrm{A}T/3\eta$ and $8RT/3\eta$) are
unchanged. The other displays of the chapter were checked for the same kind of break (book-wide pass 15); none else
strands a single factor that would fit on its line.

**OS [068]** — Change. The opener now reads "Dark lines in sunlight reveal the sodium in the Sun's atmosphere, and
electrons sent onto a crystal are diffracted, as waves are."

**OS [069]** — Change (D30). The Greek ν of the figures now comes from STIX Two Math, as in the text: the 27 TikZ
setups of Chapters 1–27 (the one TikZ figure that draws a ν, Fig. 22.1's processes, rebuilt) and six matplotlib
figures (the cosmic background spectrum of 13.2, the sodium and hydrogen levels of 17.3, the HCl band and the Raman
spectrum of 22.4, the Earth's emission and the normal modes of 22.5). Each figure was looked at; the PDF's ν
carries its Unicode value, and the SVG keeps it as text.

## Chapter edits deferred to the pass

**NEW-bm-8 (Eq. 23.9)** — Change. The quantum yield of a reaction is written Φ = n/n_ph, and "n is the amount of
reactant used or product formed" moved into the sentence after it, so the display fits a 320 px screen. The other
320 px edits the infrastructure log named (Eq. 22.3, Eq. 27.5, the two inline chains of the solutions) had already
been made by their chapter leads; Eq. 19.x waits for Chapter 19.

**OS [070]** — Change. The cavity passage now says that light entering the hole is almost all absorbed by the walls
before it finds the hole again, so the hole absorbs nearly perfectly, and that the walls also emit, so the little
radiation leaking out through the hole is a sample of the radiation in equilibrium with them.

**OS [071]** — Change. The equipartition paragraph is cut from six sentences to three. It states the rule
(½k_BT for every motion whose energy grows as the square of a speed or a displacement) and says plainly that we state
it without deriving it, keeps the gas as a one-clause example, and ends "so equipartition gives it the mean energy
k_BT, whatever its wavelength." The rule itself stays, because Section 13.3 applies it to the atoms of a crystal and
Section 25.4 cites it as stated here; the sentence on the monatomic C_V,m = 3R/2 is gone.

**OS [072]** — Change. "The reason for so simple a law lies in the exponent …" → "The law is so simple because, in
the exponent of Eq. 13.10, the wavelength and the temperature appear only as the product λT."

**OS [073]** — No change. The term is there, in quotation marks, where the Rayleigh–Jeans law runs away ("This
failure became known as the "ultraviolet catastrophe.""); it now also has an index entry (PC-749).

**OS [074]** — Change. The sentence is split: "A hotter blackbody emits more at every wavelength. At 500 nm, a
surface at the temperature of Rigel emits about 15 times as much as one at the temperature of the Sun."

**OS [075]** — Change. The elementary charge is now named where e first appears in the section ("gives up the energy
eV_s, where e is the elementary charge"), and the line you marked reads "Divided by the elementary charge e, Eq. 13.13
predicts a straight line".

**OS [076]** — Change. The opening now reads "The scattered electrons formed a strong beam that left the face at 50°
from its normal, the line along which the beam had come in, just as X-rays form sharp beams when a crystal scatters
them." It uses "back" no longer, and it keeps the normal as the reference direction, as the rest of the section does.
The next paragraph is tightened from four sentences to two: light arrives in packets and these electrons showed the reverse, particles that travel as waves
with a wavelength fixed by their momentum; this wavelength also appears in two-slit fringes, and the same relation
explains why a baseball never shows it. All values are unchanged.

**OS [077]** (book-wide pass 6) — Change. Section 13.2 now defines ħ as "the reduced Planck constant, read
"h-bar."" Its later first uses in Chapters 14–24 need no new definition. The inline h/2π beside the definition waits
for the slash-denominator pass, which writes it as h/(2π).

**OS [078]** — Change. The lead of Section 14.1 now says that most of the rest of Part III solves the equation "for a
few cases that each teach something new."

**OS [079]** — Change. The sentence now reads "Traveling quantum waves, and every wavefunction that changes in time,
are written with complex numbers, which this section introduces."

**OS [080]** — Change. Section 13.4 derives p²/2m from ½mv² with v = p/m, and Section 14.1 cites it; the reminder now
also stands at the point of use: "the kinetic energy E_k = ½mv² = p²/2m, with v = p/m".

**OS [081]** — Change. The sentence now separates the operator from the function: "The recipe that acts on ψ in
Eq. 14.1 appears so often that it has a name. The Hamiltonian Ĥ is this recipe on its own, without the function it
acts on: applied to a function, it takes −ħ²/2m times its second derivative and adds V times the function." The
display that follows shows Ĥ written out, without ψ.

**OS [082]** — Change, with OS [064]. The file page gives CC BY 4.0 and own work (checked 2026-11-21); the photograph
and its credit ("Amrutha SV and Oliver Steinbock, FSU") are recorded and placed by the images agent.

**OS [083]** — Change. The linearity display in Section 14.3 now breaks at the equals sign, Â(c_mψ_m + c_nψ_n) on the
first line and = c_mÂψ_m + c_nÂψ_n on the second, so no line starts with the plus sign. On one line it is 316 px
wide and does not fit a 320 px phone screen. The same test on the other short split displays of the chapter (Eq.
14.9, the normalization constant in Example 14.2, and one display each in the solutions of C14.4 and C14.5) showed
that none fits on one line, so they keep their breaks.

**OS [084]** — Change. Euler's formula is now derived as you suggest: f = cos θ + i sin θ has f′ = −sin θ + i cos θ =
i f and f(0) = 1, which is the decay equation of Section 0.2 with the constant i, so f = e^{iθ}. The Math note on
differentiating e^{ikx} stays.

**OS [085]** — Change in part. One clause in Section 13.1, "the angle 2πx/λ, the phase of the wave, grows by 2π",
would introduce the phase without lengthening that section; it is in the Chapter 13 files and is passed to that
group. Until it is there, Section 14.1 keeps its own one-sentence definition, now indexed as "phase (of a wave)".

**OS [086]** — Change. After Eq. 14.4, the free-particle energy, a new sentence says that the second derivative gives
a general solution with two free constants, which may be complex, A sin kx + B cos kx (the form Section 15.1 uses),
just as two integrations bring two constants of integration. The paragraph after next already says that the
situation at the edges of the region fixes the choice.

**OS [087]** — Change. "in his papers on collisions" is deleted; Born and the year stay.

**OS [088]** — Change, as decided in D39 (trim in place). The density paragraph before Figure 14.3 keeps only the point
that a density can exceed 1 and depends on the unit of length (its peak, 4.0 per nanometer, with a pointer to Example
14.2); the value in inverse meters and the 1 pm strip, which the example computes again, are gone. The four-line
exponent chain for N is two lines now (one line does not fit a phone screen). Eq. 14.9 and Example 14.2, which later sections use, are unchanged.

**OS [089]** — Change. Five prose mentions of "the Worked example" now refer by number: Example 4.4 (the
n-heptane entropy, Section 4.4), Example 5.3 in the steam-at-1000 K challenge of Section 5.3, Example 7.3 in the
desalination box of Section 7.3 (reworded to "In Example …, seawater has …", because no sentence opens with a
cross-reference), and Example 16.2 in Section 16.2. Chapter 25 had already made its eight changes. The mention in
Section 21.1 now reads "as Example 21.1 shows".

**OS [090]** — Change. The definition is narrowed by one clause: an observable is "a measurable property of the
particle's state, such as its position, momentum, or energy", and a new sentence follows: "The mass and the charge, in
contrast, are fixed parameters that appear inside the operators."

**OS [091]** — Change. "The uncertainty principle constrains momentum, …"

**OS [092]** — One display line break was avoidable and is gone: the short relation $V_{\mathrm{m,A}}^*\Pi=-RT\ln x_\mathrm{A}\approx RTx_\mathrm{B}$ in the osmotic-pressure
derivation of Section 7.3 now stands on one line. The other display breaks of the chapter split lines that would
not fit a 320 px screen or set one calculation step per line; a join of the $\ln W$ display of Section 7.2 was
tried and undone, because at 320 px the joined line was wider than its column.

**OS [093]** — Change (decision D17). The cropped photograph of the Rice University CdSe vials is placed in "Color set
by size" by the images agent after the chapter merge, with its caption, alt text, long description, and credit.

**OS [094]** — Change (decision D40). The Taylor expansion stays, because it is where $k_\mathrm{f}=V''(r_\mathrm{e})$
comes from (used in P15.14 and again in Section 22.3), and it now follows a plain lead: "Near its lowest point, every
smooth curve looks like a parabola. To see why, we expand …".

**OS [095]** — Change. The sentence now reads "We assume that the particle is held at the radius r, so that it can
move only along the circle." The constraint is what matters, and the unnamed forces are gone.

**OS [096]** — Change. The sentence after the product wavefunction in Section 17.1 now reads "It is not the gas
constant, and its subscripts are the two integers that label it." The Rydberg constant is no longer named before
Eq. 17.4 defines it; every later mention follows the definition.

**OS [097]** — Change. Example 0.3 now says "half an acre is about A_s = 2000 m², rounded because the area is a
guess", and the script rounds the area before dividing. The thickness (2.5 nm), the side of the pond (45 m) and the
ratio (1.8 × 10¹⁰) do not change. P0.13 uses the same area, so its two thicknesses become 2.46 and 2.50 nm (were 2.44
and 2.47 nm); their 1.4% difference stays.

**OS [098]** — Change. The two opening paragraphs of Section 17.1 now make one argument: Balmer's formula and its
fitted constant (Section 13.3), the Schrödinger ladder that yields the formula and explains the constant, then what
the constant contains and how closely it reproduces the red line (656.470 nm against 656.461 nm, about 1 part in
10⁵). The numbers and the Key idea are unchanged.

**OS [099]** — Change. The sentence now says what a₀ is before it is used: "The Derivation of this section finds the
natural length of the atom, the Bohr radius a₀ = 52.9 pm, roughly the radius of a hydrogen atom in its ground state;
at this distance, the potential energy of hydrogen is −27.2 eV."

**OS [100]** — Change. The reduced-mass aside is now two sentences: we hold the nucleus fixed and write the electron's
mass as μ, which for a fixed nucleus is m_e; "A nucleus free to move only replaces μ by a slightly smaller reduced
mass, 0.99946 m_e for hydrogen, and changes no equation, as the last subsection of this section shows."

**OS [101]** — Change. Eq. 17.6 is now set on one line, so it can no longer break across a column. It fits the print
column, and the HTML page passes the 320 px reflow check.

**OS [102]** — Change, as decided in D41. ∇² in spherical coordinates stays stated, and the sentence after it now
reads "Rewriting ∇² in spherical polar coordinates is a long exercise in the chain rule, and we state the result; for
a function of r alone, C17.1 carries the rewriting out." The new (Math skill) challenge C17.1 derives the radial part
from ∂r/∂x = x/r with the chain and product rules, and its solution is in the back matter. The three comparisons
with experiment in parts in 10⁵ are merged into one, after Table 17.1. The ionization energy keeps its five-figure
agreement where it is defined. Its wavenumber comparison and the remark on relativity and spin now sit with the
table, and the He⁺ paragraph no longer repeats hydrogen's excess. No value changed. The merge saved about as many
words as the clarity rewrites of this chapter added, so 17.1 is about as long as before (about 3,850 words), plus
the new challenge; the short book of Chapter 17 grows from 60 to 61 pages with the new challenge and the two conceptual items.

**OS [103]** (D23, book-wide pass 2) — Change in Chapter 19. A comma now follows 52 introductory phrases of four or
more words or ending in a symbol or a number, for example "For H₂, the measured vibrational wavenumber", "In He₂, two
electrons" and "In 1934, Mulliken proposed".

**OS [104]** — Change. The f(n) sentence in "Atoms the size of bacteria" now gives only the result: "for large n the
bracket is close to 2/n³, so the gap between neighbors shrinks as 1/n³." The exact and approximate frequencies (6.48
and 6.58 GHz) stay. The paragraph on survival now ends on the verdict you asked for: "Rydberg atoms are hence
fragile, because a single collision or even a weak electric field strips the electron away, and they survive only
where collisions are rare, in a good vacuum or in the thin gas between the stars." The four other places in Chapter
17 where the triage found math in mid-sentence are on the morning list for your yes or no, unchanged for now.

**OS [105]** — Change. "A small magnet, such as a wire loop carrying a current, has a magnetic moment," and "A moment
tied to an angular momentum, like an atom's, keeps its component μ_z in the field." The force now has a sentence of
its own (PC-495).

**OS [106]** — Change. "Otto Stern and Walther Gerlach built such a sorter in Frankfurt and ran it in 1921 and 1922."
The years come from the registry's history entries (the early runs of late 1921 and the decisive run of February
1922), through the section script.

**OS [107]** — No change. Checked against the registry's source (Friedrich and Herschbach, *Daedalus* 1998, pp.
178–179, notes 11 and 15). The box gets each detail right: at first nothing could be seen on the plate, the trace
appeared as Stern bent over it, his cheap cigars were rich in sulfur, the episode belongs to the early runs, and the
plates were developed from then on. As the note asks, the box tells the story as Stern's later recollection, not as a
quotation.

**OS [108]** — No change, as decided in D42. Section 17.3 needs a label for each j level (Table 17.4, Fig. 17.8, the
D-line and selection-rule paragraphs, four practice items), and Section 18.4 builds the many-electron term symbols on
this one-electron introduction.

**OS [109]** — Change, as you decided (D43, option 1). The order of the chapter stays. "Repulsion as a perturbation"
in Section 18.2 now opens with the two main results of Section 18.1 on which the rest of 18.2 rests, restated "for a
reader who has postponed it": in first order, a small added term shifts a nondegenerate level by the average of that term over
the unperturbed wavefunction, and the energy of any trial function lies at or above the true ground-state energy. The
next sentence no longer repeats the first of them. The "Before you start" field of the chapter opener ends: "Section
18.1 can also be read last, because Section 18.2 restates its main results." Three side remarks of 18.2 still point
to 18.1 (the second-order error of the energy, the sign of the second-order correction, the Math note on minima); they
are not needed to follow the argument. Sections 18.3 and 18.4 do not use 18.1.

**OS [110]** — No change. Section 18.4 keeps the term symbols where they are, and the one-electron labels stay in
17.3 (D42).

**OS [111]** — Change. Hund's rules are now a numbered list, one rule per item, with the sentences kept (without
"First, … Second, … Third,"); the remark that general chemistry's rule is the first rule applied to arrows in boxes
follows the list. The later references to "the first rule", "the second rule" and "the third rule" read against the
numbers.

**OS [112]** — Change, as you decided (D44). At the term: "three empirical rules, Hund's rules (the German name Hund is
pronounced roughly "hoont"), predict which lies lowest". The first name is not given, so no new registry entry was
needed.

**OS [113]** — Change. The sentence now reads "Mixing s and p orbitals into hybrids that point along the bonds carries
the electron-pair picture over to the bonds and angles of methane, ethene, and acetylene."

**OS [114]** — Change. The C20.6 solution now writes its two inline derivatives with a slash, dζ^{1/2}/dζ and dE/dζ,
as Chapter 19 did.

**OS [115]** — Change. In Figure 19.5 the levels of the N₂ diagram are now garnet and those of the O₂ diagram steel
blue, the book's first two series colors, and every electron arrow is slate (near black). Layout, labels, and caption
are unchanged; the panels keep their N₂ and O₂ labels, so the color is never the only cue.

**OS [116]** — Change. The green-light photon and its wavelength are gone from the opening paragraph of 20.1, which
now gives the 2.2 eV difference in eV and kJ/mol only. The claim holds: Liu, Frankcombe, and Schmidt find two
equivalent lone pairs in the antisymmetrized wavefunction of water and explain the two photoelectron bands by what
happens on ionization, which is the section's "both pictures are right". Following
PC-041, the paragraph now also says that the spectrum measures the energies of the ion's states, each with its hole
in one delocalized orbital in the orbital picture.

**OS [117]** — Change. The opener of 20.3 now says what the field is and adds exchange in one clause: "That loop is
the Hartree–Fock method, in which each electron moves in the average field of the others instead of feeling their
instantaneous repulsion, and the orbitals form an antisymmetric Slater determinant, which brings in exchange
(Section 18.3)." The fuller account of exchange in the mean field follows in the first subsection, as before.

**OS [118]** — Change. The installation steps of 20.4 now say at the start that a free AI chat assistant can help
when a step stops with an error message, and point to the In practice box at the end of the subsection, which says
how to use one. Because the steps now say that they are complete in themselves, the box no longer repeats it and
opens "A first installation can still stop with a message…".

**OS [119]** — Change. The unit is spelled out where the value first appears: "a dipole moment of 1.633 debye" in the
first sentence of Section 21.1 and in the chapter opener. The debye was defined in Section 19.4, so the later dipoles
of the chapter keep the symbol D.

**OS [120]** — Change. The caption of Figure 21.2 now says where to start and gives the reading rule in one sentence:
"A short series of yes-or-no questions names the point group of any molecule in this book. Reading starts at the top
left, and each question on the left either passes the molecule down to the next question or sends it into the row on
its right, where "yes" leads down to a group and "no" to the next box." The sentence on the groups left out stays.
The figure is now set with the wide-figure command, so the HTML edition shows it at full page width.

**OS [121]** — Change. "…20 hexagons, following the pattern of a soccer ball."

**OS [122]** — Change, as decided in D45: the box stays, with an opener that claims no frequency: "It is easy to
assume that a vibration missing from the infrared spectrum does not happen at all." Its content, that the mode still
holds zero-point energy and takes up energy when the gas is heated, is unchanged.

**OS [123]** — Change. Table 22.2 and Figure 22.3 no longer split Example 22.2: their sources now stand where the
floats settle outside the example (checked on the rebuilt pages).

**OS [124]** — Change. The misconception box in Section 22.2 now ends "where the falling Boltzmann factor overtakes
the growing number of states".

**OS [125]** — Change. The paragraph on Earth's emission now states the peak per unit wavenumber first, in words and
one number (near 565 cm⁻¹, 17.7 µm), gives the per-wavenumber form of Planck's law as one display, and says that its maximum lies at
hcν̃ = 2.821 k_BT, as the maximum per unit frequency lies at hν = 2.821 k_BT. The aside on cavity and surface and the
dν̃ step are gone, and the paragraph on Wien's law is two sentences, with the Wien peak in three figures (10.1 µm).
Every value used later stays.

**OS [126]** — No change in Chapter 22. Yes, both figures plot the same measured β-carotene trace: Figure 22.2 as
absorbance scaled to the solution of Example 22.1, Figure 23.1 as ε. As you decided (D20), both stay; the
back-reference ("the band of Figure 22.2, now on the ε scale") goes into the caption of Figure 23.1 with the Chapter 23
edit.

**OS [127]** — Change. The formula now appears where Section 23.3 introduces ruby as a laser: "Its flash
lamp lifts the chromium ions of Al₂O₃:Cr³⁺, aluminum oxide doped with chromium(III), from the ground level into the
broad absorption bands …"

**OS [128]** — Change. Four back-references in "What makes laser light special" are gone: to the interfering waves
of Section 13.1, to the line widths of Section 22.1 (now "an ordinary spectral line"), and to Sections 10.1 and 0.1
after flash photolysis and femtosecond pulses. The pointers that a step uses stay: the standing waves of Eq. 13.x,
the Doppler formula and the lifetimes of Section 23.2. Under D52, 23.1 lost 20 pointers of the same kind and 23.2
two.

**OS [129]** — Change. The sentence now reads "Breaking the bond of a hydrogen molecule takes 432.1 kJ/mol, so the
gap is less than a millionth of a bond energy." The ratio and the reference to the chapter opening are gone.

**OS [130]** — Change. "…and their rare ¹³C, which accounts for only 1.06% of natural carbon. Nuclei with even
numbers of both protons and neutrons, such as ¹²C and ¹⁶O, are found to have I = 0 in their ground states,
suggesting that proton spins pair with proton spins, and neutron spins with neutron spins, much as two electrons do
in one orbital." Naming ¹²C and ¹⁶O also removes the unclear "these two".

**OS [131]** — Change. Pointers to earlier sections and equations that carry no step were cut: 17 in Section 24.1
(for example the two sections cited for the Boltzmann ratio, the section cited for the cones of a spin, and the
equation cited for ω = 2πν), 7 in Section 24.2, and 8 in Section 24.3. References that a step uses (the electron spin and the ring of
charge of Section 17.3, the cross product, the stationary-state phase, the Eyring equation, the Euler formula) stay,
and the opener's "Before you start" still lists every prerequisite. As you decided in D52, the same thinning is
applied to Chapters 21–23 by their own leads.

**OS [132]** — Change. The Table 24.2 caption now reads "Electronegative neighbors shift a proton's resonance
downfield from TMS", and the text says that "the resonances of the remaining protons shift downfield", that the
oxygen atom of methanol "shifts the methyl resonance" by 3.27 ppm, and that the chlorine atoms of dichloromethane
"shift the resonance of its two remaining protons". The values are unchanged.

**OS [133]** — Change. The second half of the subsection is lighter: the restated γ and γ/2π of the proton are
gone (Section 24.1 gives them), "the magnetization" is written in words where its direction does not matter
(turning it, turning it upside down, the time it takes to return), and the arithmetic of the 90° pulse is one
display, t_p = (π/2)/(γB₁) = 1.5708/(1.338 × 10⁵ rad s⁻¹) = 11.7 µs, instead of three inline pieces. No number
changed.

**OS [134]** — Change. The cosine stays, because a single real signal is all that Eq. 24.11 needs, and the complex
form is named a few lines later. One sentence now says why a spectrometer needs more than the cosine: it is the same
for a line above the reference as for one equally far below, so the receiver also records a second channel in which
the signal oscillates as a sine, which changes sign with the offset; combining the two tells on which side of the
reference each line lies.

**OS [135]** — Change. The caption of Figure 24.6 now says that the marks give the relative intensity, the area
under each absorption line, and that for lines of equal width the derivative swings scale in the same ratio. The
long description says the same.

**OS [136]** — Change. The opener now says what it means: the molar heat capacity of nitrogen at constant volume
is about 5/2 R near room temperature, against 3/2 R for helium.

**OS [137]** — Change. The clause "which is like keeping only the throws with one given sum" is gone; the fixed
total energy is now "a condition that the dice did not have."

**OS [138]** — Change. At the first N! the text now says "where N!, read 'N factorial,' is the product
1 × 2 × ⋯ × N."

**OS [139]** — Change. The "N = 7" label of Figure 25.2 sits next to its line, and the caption's last sentence on
Figure 4.2 is deleted.

**OS [140]** — Change. The sentence before the ln W display now ends right at the display, and the explanation
of its five lines follows it, so no fragment of text stands alone above the display after a page or column break.

**OS [141]** — Change. The opening of Section 25.3 says where the 10^29 comes from: the states of a particle in a
three-dimensional box of one liter (Section 15.1).

**OS [142]** — Change. The sentence is split: the substitution gives a short display of q_x, then one sentence
for the step ½ × 8^(1/2) = 2^(1/2), then the definition of the thermal wavelength.

**OS [143]** — Change. Both the caption of Figure 25.8 and the In practice box now say that hydrogen is converted
to para-hydrogen over a catalyst during liquefaction, because the heat its slow conversion would release in the
tank exceeds the heat needed to boil the liquid (the box gives the 17% excess).

**OS [144]** — Change. The overshoot is correct for the rigid-rotor sum without nuclear-spin weights, in the
temperature range where the gas is hypothetical. The caption now gives it in numbers: the rotational share
reaches 1.1R near 2.3 K before it settles at R.

**OS [145]** — Change. The variance derivation in Section 26.1 no longer runs as a chain of inline steps. The two results
follow in plain sentences: expanding the square gives the variance as ⟨E²⟩ − U², and the derivative of U with
respect to β gives the same combination with the opposite sign (−⟨E²⟩ from the sum, U² from the factor 1/Q). The two
results then stand side by side as a two-line display. Eq. 26.3 and the Math note after it are unchanged.

**OS [146]** — Change. The existing A look back box on Sackur and Tetrode (Section 26.2) gains a closing paragraph:
"Sackur, a physical chemist, did not live to see that explanation. He was killed at 34 in December 1914 by an explosion in his
laboratory at Fritz Haber's institute in Berlin, where he was studying high explosives for the war. Tetrode, a
prodigy, had published the equation in his first paper, at 17, and later lived in seclusion." The facts are recorded in
a new registry history entry, from Grimus's centenary article (arXiv:1112.3748), the Neue Deutsche Biographie entry on
Sackur (dates, explosives, General Staff assignments) and the Fritz Haber Institute's history page; the ages reach the
text through the section script. The housekeeper story is left out, because the only account found is hearsay
("it is said") in Wikipedia, and so is "Dutch", which none of the sources read states.

**OS [147]**, **PC-031** (D24, book-wide pass 8) — Change at the five Chapter 19 sites, last digits only, each now
computed with guard digits and rounded once. Example 19.2, Your turn: V₋ − E₁ₛ = 3.60 eV (was 3.61). P19.8(a) and (b): the
overlap is carried at full precision and shown as 0.7527 and 0.3896, with enough digits in its steps to reproduce
it, since 1 − S is a small difference, and the factor (1 + S)/(1 − S) is 7.09 (was 7.10). P19.9: the coefficients of the quadratic are shown to five decimals, so the quadratic formula and Eq. 19.11
now give the same roots, −0.9649 and −0.6906 E_h (the bonding root was −0.9648), and the bonding level lies 0.0743 E_h
below α (was 0.0742). C19.2: the curvature is converted before rounding, 0.002684 eV pm⁻² and a force constant of
430 N m⁻¹ (was 429); the comparison, 25% below the measured value, is unchanged. P19.25: the root is kept as
8.948 eV in (a), and δ = 0.609 in (c) (was 0.608). In the prose, "298.15 K" became "room temperature (298 K)" in two places where
the standard temperature is not meant (the depth of the H₂ well against N_A k_B T, and the C₂ triplet against k_B T);
the comparison of D₀ with the bond enthalpy at 298.15 K keeps the standard temperature.

**OS [148]** — Change in part (the rest is in the front- and back-matter letter). Data cards now stand 10 pt apart
instead of 6 pt. The space lost above the first heading after a starred chapter opener (Preface, Changing this
book, Data) is still set by hand.

## Cross-chapter items

**OS [149]** — Change. Table D.5 now has a column "Term symbol of the ground level", taken from the registry's NIST
ASD records and written as Section 18.4 writes term symbols (²P₁/₂). ASD's odd-parity mark is left out, because the
book never writes parity in an atomic term symbol and reserves the degree sign for standard states. It fits the registry
idea: the values were already in the registry with their source.

**OS [150]** — Change in part. The first source now has a small space above it. URLs that are not DOIs may break;
where a DOI or a dataset page exists, the Sources now link it (PC-660, PC-866–PC-868). A scripted check of all links
at the release, with one sentence "All links were checked on …" in the Sources lead, is left for the release step,
because the date must be the date of the check.

**OS [151]** (D47) — Change. Chapter 19 has two conceptual items, each first in its section's list and answered in
words: in 19.1, how the spins of two electrons decide whether two hydrogen atoms bind although the forces are
electrical; in 19.3, how a molecule with an even number of electrons, O₂, can still have two unpaired electrons.

**OS [152]** — Change. "Nothing behind" was too strong, since the extract is left behind. The box now says that
supercritical carbon dioxide "leaves no trace of itself in the product", and its last sentence is reworded under
PC-662.

**OS [153]** — As decided in D48: a sampled originality check of 60 prompts, web-searched for their setup. It runs as
a separate step after the chapter edits; its result will be reported as measured.

**OS [154]** — Change. The note under Table 0.1 now adds "between milli and kilo lie centi (c, 10⁻²), deci (d,
10⁻¹), deca (da, 10¹), and hecto (h, 10²), as in cm, dL, and hPa", with the exponents from the script. Deca and
hecto are named too, because a list of only centi and deci would read as complete and the chapter itself uses hPa.

**OS [155]** — Change, as decided (D32, option 1). Section 0.3 keeps "Approximations made on purpose", the pond example
with its A look back box, "Straight lines near a point", and its Key idea. The Fermi paragraph between them becomes a
subsection, "Tools for estimates", of four short paragraphs, each with one case: bounding an answer (Section 0.2's
two rectangles around the work integral) and the geometric against the arithmetic mean for the 10–100 fs period of a
molecular vibration (32 fs lies a factor of 3.2 from each bound, 55 fs a factor of 5.5 from the lower one); Fermi
problems and why their errors partly cancel, with Trinity in one sentence (OS [026]); the dominant terms of a sum,
the molar mass of dry air from nitrogen and oxygen alone (1.3% short) and with argon (within 0.05%), tied to the
short-lived intermediate of the first subsection; and scaling laws, area as L² and volume as L³, so that a 1 mm drop
split into 10 µm droplets gains 100 times the surface. All numbers come from `ch00_03.py`. The opener's list of
tools now names "bounds and dominant terms in estimates". The section grows by about 350 words. P0.15 changes with it
(PC-217), and the new conceptual item of 0.3 practices the geometric mean.

**OS [156]** — Change. Section 0.1, "Converting units by multiplying by one", gains a short paragraph: a density and
a molar mass also change the quantity, and at 298 K one liter of water, 997 g, divided by 18.02 g mol⁻¹, gives
55.3 mol, so pure water is about 55 mol L⁻¹. The value comes from the registry's water density at 298.15 K and 1 bar,
and the script checks that, unrounded, it equals the 55.34 mol L⁻¹ that Section 7.2 prints.

**OS [157]** — Change. "…so that fixing any three of them determines the fourth."

**OS [158]** (triaged with Chapter 2; decision D35) — Change, in Section 1.4. Two sentences after the critical
  conditions: because (∂p/∂V_m)_T = 0 at the critical point, the density fluctuates widely; regions about as large as
  the wavelength of light scatter it, and the fluid turns milky, "an effect called critical opalescence".

**OS [159]** — Change. Section 3.1 now adds, after the description of the plimsoll, "Its name and shape recall the
load-line mark on the hulls of ships, which the British member of Parliament Samuel Plimsoll campaigned for and the
Merchant Shipping Act of 1876 made compulsory." The facts and the year are recorded in the registry's history section
(Royal Museums Greenwich), and the year reaches the text through the section script.

**OS [160]** — Change. The second half of the paragraph on mean bond enthalpies (p. 58) now separates the C–H and C–C
bonds in three plain steps, "First, …", "Next, …" and "Finally, …": the CH₂ increment is two C–H bonds and one C–C
bond; ethane minus the increment leaves four C–H bonds; the C–C bond is the increment minus two C–H bonds. The inline
bond count "(6 C–H + C–C) − (2 C–H + C–C) = 4 C–H" is gone. All numbers are unchanged.

**OS [161]** — Change (D13: add the micrographs unmodified), placed in the images pass. The images agent places the
CC BY-SA 3.0 phase-contrast micrographs of red blood cells beside the red-blood-cell paragraph of Section 7.3, after a
look at one-column width, with alt text, a long description and its `images.json` entry. The paragraph needs no
change for it.

## Findings of the GPT review

**PC-001** — Change, with OS [001] and OS [003]. Date, version, web address and code license are filled
consistently from one place. The DOIs are printed as marked placeholders.

**PC-002** — Change. The contents and the PDF outline now list About the authors, Preface, Changing this book,
Physical constants, Data, Solutions, Image credits and Index; Contents has a bookmark; each semester is the parent of
its parts and chapters in the outline; and semester and part titles are tagged as headings one level above the
chapters (H1), as `formatting.md` §1 asks.

**PC-003** — Change. The PDF document title, and the HTML title, are now "Physical Chemistry: A living, adaptable
textbook".

**PC-004** — Change. Section 26.1 now says that as T → 0 every copy sits in one of the states of lowest energy and
that, with energies counted from the lowest state, Q shrinks to their number, 1 for a single lowest state, as Sections
26.2 and 26.3 already put it.

**PC-005** — Change, in the form of decision D34. The book keeps "measured" for evaluated reference data, with one
sentence in the front matter's statement on data sources (front-matter owner), and Chapter 1 changes the places
where a comparison is circular or the label misleads: P1.16(b) (now P1.18(b)) gives "the amount density that the
reference equation of state gives at these conditions", and its solution adds that, because B was obtained from the
same reference isotherm, the agreement checks the truncation of the series, not B against an independent
measurement; C1.6(c) gives "the amount density from the reference equation of state", and its solution says that
the comparison tests the truncation; the note to Table 1.4 says that the hydrogen row is normal hydrogen (R09). The
§1.3 100-bar paragraph, Example 1.3, the storage paragraph and C1.9 are not circular comparisons and keep their
wording under the front-matter sentence. The instances in other chapters are answered in those chapters' letters.

**PC-006** (error) — Change. The equilibrium partition function in Section 25.4 is now q_para + q_ortho, with the
spin weight 3 inside q_ortho as Section 25.3 defines it. In C25.8 the four expressions labeled 3q_ortho are
relabeled q_ortho; their values already carried the weight. The script and Figure 25.10 were right.

**PC-007** (should-fix) — Change. The loose-vibration route is gone from the text: the motion over the pass is
now a free translation over a short stretch δ at the top, whose partition function, (2πmk_BT)^½δ/h, times the
forward rate, [k_BT/(2πm)]^½/δ, gives k_BT/h, with δ and m canceling (new Eq. 27.2). A Math note derives the one-way
average speed, with backward movers counted as zero. The sentences in which the complex "swings across the top"
are deleted, and the motion over the pass is no longer called a vibration (also in the two-atom subsection). The
oscillator route moved to Challenge C27.1, whose part (c) asks why it gives the right factor but must not be read
as a picture of the motion; P27.4's solution points there. The misconception box speaks of δ and m instead of ν‡.
Equation 27.3, the quasi-equilibrium premise, and the transverse vibrations are unchanged.

**PC-008** (error) — Change. In Section 27.2 the barrier Δ‡E₀ is molar, as in 27.1: the Boltzmann factor is
exp[−Δ‡E₀/(RT)], "Δ‡H close to Δ‡E₀" replaces "close to N_AΔ‡E₀", and the factor in the entropy bracket is
exp[Δ‡E₀/(RT)]. The barrier difference of the isotopes is now stated per molecule, ½hc[ν̃(C–H) − ν̃(C–D)], which
matches the molecular form of Eq. 27.9.

**PC-009** (should-fix) — Change. Eq. 5.12 is now said to hold "for any infinitesimal change, reversible or not,
between neighboring equilibrium states", and the four fundamental equations "relate neighboring equilibrium states of a
closed system of fixed composition that does expansion work only". P5.7(b) asks for the integrals "along a reversible
isotherm joining these states". The free-expansion paragraph already separated the real q and w from the two terms.

**PC-010** — Change. The relation $pV^\gamma=$ constant rests on a constant heat capacity, which Derivation 2.3 assumes,
so the three places that state it now say so: the Key idea of Section 2.4 ("on a reversible path an ideal gas with
constant heat capacity keeps $pV^\gamma$ constant"), the lead of the section, and the sentence before Eq. 2.18. The
misconception box ended by calling constant temperature the mark of an isothermal process "not of an adiabatic one";
an ideal gas that expands freely into a vacuum is adiabatic and keeps its temperature, so the sentence now ends "not
of an adiabatic one that involves work". The chapter summary follows the Key idea.

**PC-011** (should-fix) — Change, with OS [058]: "often rises" in the Key idea and "For a positive activation
energy" before the 0–1 reading. "Measures the barrier" stays in the Key idea, because the end of the section says
when the slope cannot be read as a barrier (see PC-656).

**PC-012** — Change. P6.13 and its solution now say "melting point" for "melting temperature". Chapter 8 has no
gas-only y_B or K_y left (PC-069, NEW-ch08-2, done by the Chapter 8 lead; checked in the text, the scripts and the
generated files).

**PC-013** (suggestion) — Change. The Key idea of Section 10.1 now opens "At constant volume, a reaction has one
rate, …", the condition stated beside Eq. 10.1, so it also reaches the chapter summary.

**PC-014** — Change. The alt text of Fig. 6.1 now names the critical point: "Phase diagram of water on a logarithmic
pressure axis: three lines meet at the triple point, and the vapor-pressure curve ends at the critical point." The
alt text of Fig. 6.2 states the message of its own caption (the triple point lies above 1 atm, so the solid
sublimes) and stays.

**PC-015** — Change. The sentence now says that the share of the most populated level shrinks, in proportion to
T^(−1/2), as the molecules spread over more levels.

**PC-016** — Change. The opener now begins "Among atoms and ions, the Schrödinger equation can be solved exactly only
for those with a single electron, hydrogen first among them."

**PC-017** — No change. Every hydrogen atom does appear in the spectrum, since each contributes to a signal whose
area counts it; at the level of a chapter hook, "maps every hydrogen atom" is accurate.

**PC-018** — Change. The calorimetric route in "Two routes to the same entropy" now integrates C_p/T "over the gas up
to the temperature of the comparison" as well as over the crystal and the liquid, before the enthalpies of transition
and the standard-state correction.

**PC-019** (should-fix) — Change. The equal-degeneracy condition is already stated where the gain argument starts,
so the Key idea and the chapter summary stay. For ruby, whose real threshold is about 48 percent, "more than half"
becomes "about half" in the lead, at "Inversion begins only when …", and in the P23.17(b) solution. C23.7 now states
that levels 0 and 1 have equal degeneracy before it asks for the more-than-half result.

**PC-020** — No change. Eq. 24.10 introduces T₂ as "a time constant that the next subsection explains", and that
subsection treats field inhomogeneity and the spin echo; P24.15 states its assumption explicitly.

**PC-021** — Change. The alt text of Figure 19.1 now states its message: "Graph of hydrogen's potential energy against
internuclear distance: the dissociation energy from the zero-point level is smaller than the well depth."

**PC-022** (should-fix) — Change. Section 8.3 now says that the IUBMB–IUPAC tables list for each reactant one
transformed Gibbs energy of formation, "a single value that accounts for all of its species", and that pMg is
−log₁₀ of the free Mg²⁺ concentration in mol L⁻¹ at the stated ionic strength, with pH defined in the same way in
these tables. The activity-based derivation before it, the ATP box, the Key idea, and the C8.6(c) solution are
correct as written and stay.

**PC-023** — Change. The note to Table 25.2 now says that the spin-weighted sum is divided by the four
nuclear-spin states to give 1.92.

**PC-024** — Change. The Key idea of Section 26.1 (and with it the chapter summary) now reads "for independent
identical molecules in a dilute gas, Q = q^N/N!". In Derivation 26.1 the miscounted terms are no longer "a negligible
part of the sum"; under the dilute-gas assumption "the miscount changes ln Q per molecule only negligibly". The
condition q_T/N ≫ 1 is stated after Eq. 26.5 and tested in P26.3, as before.

**PC-025** — Change. Section 26.3 now says that the Helmholtz energy is measured from the zero of energy of the
partition function, which at a fixed volume may be put at the sample's lowest state, and, before the pressure
derivative, that this zero must stay fixed while the volume changes: for the translational states it is the bottom of
the box (Section 25.3), which does not move with the walls.

**PC-026** (should-fix) — Change. Section 27.1 now defines κ as a correction factor to the rate that the count at
the top predicts, and calls it the fraction of complexes that go on to products only when recrossing alone matters;
tunneling raises it above 1. The Math note of 27.2 treats ln κ as constant only "for a κ that does not change with
temperature". The added derivative term for a temperature-dependent κ was not written out.

**PC-027** (should-fix) — Change. Example 27.2: the large effect "supports cleavage of the bond to hydrogen in the
rate-determining step" instead of "shows". The Key idea of 27.2 (and with it the chapter summary) says zero-point
energies "can make" bonds to hydrogen break several times faster. The entropy loss of OH + CH₄ is called the loss
inferred from the measured A with κ = 1, not measured. In the C27.4(c) solution, tunneling favors hydrogen and would
raise the ratio, while the secondary effects of the three remaining deuterium atoms can move it either way; the
data "support" C–H cleavage. The misconception box was left as it is.

**PC-028** — Change. The chapter opener now says that the entropy of a gas can be computed from a molecule's mass, bond
length, and vibrational frequency, "and the equilibrium constant of a gas reaction from the same data and the energy
change between the lowest levels of products and reactants."

**PC-029** — Change. Section 26.2 now says that a crystal of carbon monoxide keeps a residual entropy because its
molecules freeze in their orientations, and "If every molecule froze at random, the crystal would keep S = Nk_B ln 2";
the measured 4.6 J K⁻¹ mol⁻¹ and its discussion follow later in the section as before. The opener now speaks of
molecules "frozen in disordered orientations".

**PC-030** — Change, made book-wide. The label column of the practice and challenge lists was widened in the print
style for all chapters (the same request as OS [015]): it is now as wide as the chapter's widest label plus 0.45 em,
so no label touches its text.

**PC-031** (P9.15) — Change (D24, OS 2026-11-22). In the solution, the heat step now multiplies 298.15 K by the
entropy with guard digits from the script, −95.424 J K⁻¹ mol⁻¹, so the shown product, 28.451 kJ mol⁻¹, visibly
rounds to the printed 28.5. The entropy itself is still given as −95.4 J K⁻¹ mol⁻¹.

## The HTML edition (`postprocess_html.py`, `opchem.css`)

**PC-032** — Change. The standard state of a gas in the cell now reads "each gas is an ideal gas at 1 bar", the
definition of Section 3.1. A fugacity treatment is not needed at this point.

**PC-033** — Change. The Key idea of Section 2.3 now opens "With expansion work only, heat supplied at constant volume
equals the change in internal energy and at constant pressure the change in enthalpy …". The body already stated the
condition; the Key idea, which also feeds the chapter summary, now carries it.

**PC-034** (should-fix) — Change. The misconception box in 0.2 now says "Multiplying the magnitude of the slope by
2.303 gives k".

**PC-035** — Change. Section 14.3 now adds after the statement on repeated measurement: "When several eigenfunctions
share the eigenvalue a_n, the measurement keeps the part of ψ that belongs to a_n, the sum of their terms in
Eq. 14.13, and leaves the system in that part, normalized again." The state-preparation paragraph says that the
systems kept have "the sharp value a_n and, when no other eigenfunction shares the eigenvalue, … the known
wavefunction ψ_n". In Table 14.1, rule 3 adds "summed over the eigenfunctions that share a_n" (the prose already
said so), and rule 4 adds the part of ψ that belongs to a shared eigenvalue, normalized again. Example 14.3 and the practice items with sharp outcomes are nondegenerate and unchanged.

**PC-036** — Change. "Inside a wall" now says that the growing exponential is excluded only in a wall without end, and
at the end of the paragraph two sentences add that inside a wall of finite width both exponentials appear, their
amounts fixed by matching the waves at both faces, and that in a wide wall the growing one matters only near the far
face. "Through a thin wall" now speaks of the
wavefunction inside the wall, with both exponentials, joined at the far face to the transmitted wave. C15.4(b) asks
why a wall without end keeps only the decaying solution while a barrier of finite width keeps both, and its answer
says so. Eq. 15.6, Figure 15.4 (computed by matching at both faces) and P15.12 are unchanged.

**PC-037** — Change. The paragraph on the traveling stationary state now says that its crests move "at the speed ω/k.
That speed, like the rate of turning, depends on the zero of energy, and it is not the particle's speed ħk/m of the
misconception box below." "A visible result" is now "a result we can picture". No group-velocity treatment is added.

**PC-038** — Change. "Spread of speed" and "speed spread" are now "velocity spread" throughout Section 14.4, Example
14.4 and its Your turn, P14.24, C14.11, and their solutions; Δv = Δp/m is introduced as the spread of the velocity
along x. The energies were already stated as lower bounds ("at least"). The P14.24 solution now ends on the lower
bound, which "lies far below the thermal speed", instead of "barely affects the motion". Answers and the
example title are unchanged.

**PC-039** (should-fix) — Change. The Key idea of Section 18.1 now says that a small added term "shifts each
nondegenerate level, in first order, by its average over that level's wavefunction", which matches the restriction
the text already states before Eq. 18.5. The chapter summary, built from the Key idea, follows. No degenerate theory
was added.

**PC-040** (should-fix) — No change. Section 18.2 already says that the motion of the nucleus changes the measured
energy by about 0.01%, against a 1.9% gap between the variational and measured energies, so the comparison with
experiment is sound at this scale. The strict statement against the exact fixed-nucleus energy is made in Sections
19.1 and 19.2.

**PC-041** — Change. The Key idea of 20.1 now reads "Delocalized orbitals and localized bonds with lone pairs
describe the same electrons; the photoelectron bands are assigned to the delocalized orbitals, and the bond angle
can be interpreted in either description," and the chapter summary follows. In the lead, "The delocalized orbitals
carry the energies that the spectrum measures" became "The spectrum measures the energies needed to remove an electron
and leave the ion in each of its states, and in the orbital picture each of these states has its hole in one
delocalized orbital." The
misconception box already said that an energy belongs to a delocalized orbital only in the orbital picture and is
unchanged. The parallel wording in Section 19.3 (Fig. 19.6 and the P19.19(b) solution) belongs to the Chapter 19
edit.

**PC-042** — Change. The text before Table 20.4 now says that each energy behind the correlation estimates is taken
at the structure optimized with its own method and basis, as the table caption already did. We keep "at least" and
the frozen-core sentence: with a finite basis and an uncorrelated oxygen core, the estimate for water is smaller in
size than the full correlation energy, and the text says why.

**PC-043** — Change, as decided in D25 (four-digit numbers ungrouped, a comma from 10,000; `formatting.md` §7). The
script now prints "1000 metric tons" in Example 3.2 and the chapter opener. The other four-digit commas in the book
are in other chapters and go to their editors under the same decision.

**PC-044** — Change. The Key idea now reads "Atoms emit and absorb sharp lines, each a jump between two bound energy
levels; …", and the absorption paragraph adds that beyond the series limit a photon can remove the electron
altogether, the excess leaving as kinetic energy, so absorption there is continuous; the sharp lines belong to jumps
between bound levels. The P13.17(b) key now says an atom emits or absorbs a sharp line only for photons matching the
gap between two bound levels. The chapter summary follows the Key idea.

**PC-045** — Change. The misconception box of Section 21.3 now gives the symmetric stretch of methane "its zero-point
energy, with a stationary spread of bond lengths", says that it lacks "not the vibration but rather a changing
dipole", and describes the mode as "a displacement along this mode lengthens or shortens all four C–H bonds
together". The zero-dipole conclusion stays.

**PC-046** — No change. Both statements concern energies, and both are correct: the 0 → ±2 excitation lies at 159 nm,
beyond the range of Table 16.1 whatever its intensity, and electron repulsion and the hexagonal potential do split the
one ring-model transition into the three bands. The intensity of the weakest band is explained in Section 23.1, which
links back to this section.

**PC-047** — Change. Section 24.1 now says "in the vector model" at its two spin-cone statements, the stationary
state on its cone and the α spin at 54.7° in the misconception box, as Section 16.2 does for orbital angular
momentum. Table 24.1 was not touched.

**PC-048** — Change. For a compression it is the pressure inequality that reverses, not the inequality of the work.
The paragraph now reads "When the gas is compressed instead, the pressure inequality reverses, … with
$p_\mathrm{ex}\ge p$ at every stage. Because $\mathrm{d}V$ is negative, the work done on the gas is then at least
$w_\mathrm{rev}$ …". The subsection title and Example 2.2 stay.

**PC-049** (should-fix) — Change. The Key idea of Section 10.2 now ends "…and the plot that stays straight over
several half-lives identifies the order", and the test in "Telling the order from a straight line" reads "for data
that run over several half-lives, the plot that is straight identifies the order". The short-run warning at the end
of that subsection stays where it is, and a new conceptual practice item asks exactly this question.

**PC-050** — Change. The Key idea and the opening of Section 22.3 now say that the main band gives a first estimate of
the bond's stiffness and that the overtones refine it, and the misconception box says that the stiffness is read from
the harmonic wavenumber, which the fundamental gives roughly and the overtones correct, in line with Example 22.3.

**PC-051** — Change. The Math note speaks of a state, not a level, 10 k_BT up, and the misconception box now says
that the partition function weights every state by its Boltzmann factor, so states far above k_BT add almost
nothing.

**PC-052** — Change. The paragraph now ends "and only the coupling β − αS, which needs the overlap of the two orbitals,
splits them into two levels", so the splitting is no longer attributed to S alone.

**PC-053** — Change. The cyclobutadiene paragraph now says that the Hückel model fixes the occupancy of the
nonbonding pair but not the spins, because its π energy is the same for every arrangement of the two electrons;
Figure 20.4 draws them one in each orbital with parallel spins, as Hund's rule would suggest, and its caption, alt
text, and long description now say so. "Antiaromatic" is defined without "an open shell", and the paragraph ends on
real cyclobutadiene: a rectangle with alternating short and long bonds and all its electrons paired, which only a
calculation with changing bond lengths can describe. The ring of eight no longer calls its last two electrons
"unpaired".

**PC-054** — Change. The Key idea of 20.3 now ends "as the basis nears completeness, the Hartree–Fock energy nears a
limit above the true one", which no longer ties the lowering to the size of a basis alone; the text after Table 20.3 already
says that the rows are not nested and that the fall is observed. The chapter summary follows.

**PC-055** — No change. The paragraph gives the standard qualitative picture, and the paragraph before it already says
that a real exponential replaces the sine where V > E. A semiclassical condition here would be a qualification the
student cannot use yet.

**PC-056** — Change. The misconception box of Section 26.1 now says that without the N! "the entropy and the free
energies, built from ln Q itself rather than from its derivatives at fixed N," would depend on the imagined wall,
instead of every property built from ln Q. In Section 26.2 the joining of two samples of one gas now reads "Joining
them doubles both V and N, so q_T/N does not change, and, because of the N!, it is q_T/N, not q_T itself, that sets the
molar entropy."

**PC-057** — Change. Figure 24.2 is now placed in the source just after the opening paragraph that first asks the
reader to look at it.

**PC-058** — No change. Both constants are already in the text where they are used: b two paragraphs above the Quick
example, and a inside it with the reference to Table 1.4.

**PC-059** (should-fix) — Change. After the definition of simultaneous equilibria, Section 8.4 now says that one
extent per reaction holds for independent reactions only, and that the net reforming CH₄ + 2 H₂O ⇌ CO₂ + 4 H₂ is
the sum of reactions 1 and 2, with the constant K₁K₂ (Section 8.1), and so adds no further condition.

**PC-060** — Change. Section 11.3 now shows the substitution behind the scaled Brusselator: each concentration is
written as the concentration unit (k₄/k₂)^{1/2} times its scaled value, both rate equations are divided by k₄ and by the unit, and
the coefficient of the autocatalytic term becomes k₂(k₄/k₂)^{3/2}/[k₄(k₄/k₂)^{1/2}] = 1. The step is written with the
existing symbols, without a new one for the unit.

**PC-061** — Change. The Method of Example 12.2 now reads "We estimate the time at which the root-mean-square
displacement along the axis across the cleft equals the cleft height. By Eq. 12.9, with $x$ equal to the height, this
time is $t=x^2/2D$; an exact arrival time would also depend on whether the membranes take up the molecules or turn
them back." P12.10(b)
no longer asks how long a molecule takes "on average" to wander 1 mm, but after what time the root-mean-square
displacement along one direction reaches 1 mm. The numbers (0.61 µs; 217 s) are unchanged. The misconception box,
Fig. 12.4, and C12.5(c) already define their times as $t=x^2/2D$ or as root-mean-square distances and stay as they
are. P12.11(a), "How long does it take to diffuse 0.20 mm along one direction?", keeps its prompt, as the triage
decided; its solution computes the time as $t=x^2/2D$. The chapter opener now says that glutamate molecules "spread across" the cleft in about 0.61 µs, in
place of "A glutamate molecule diffuses across", so that it no longer reads as the arrival time of one molecule. The
proposed replacement of P12.11 (sealed and held tube ends) and the radial-time comparison are not adopted, because
they add new scope.

**PC-062** — Change. After the sentence that compares the helium step with the Hückel model, 20.3 adds: "Because
these Gaussians overlap, the problem keeps the overlap integrals of Eqs. 19.9, which the Hückel model set to zero."

**PC-063** — Change. The misconception box on MRI brightness ends with "The same holds for the areas of an NMR
spectrum, which count protons only when the pulses are spaced far enough apart for every kind to recover fully."

**PC-064** (error) — Change. "Started anywhere else" now reads "anywhere else with both concentrations positive"; the
Brusselator's "any start" in the text and both halves of the Figure 11.6 caption now exclude the steady state, and so does the sentence on the flaw of the Lotka–Volterra model ("every starting point other than the steady state lies on a cycle of its own");
the Math note says that a spiral approaches "a steady state or … a closed cycle"; and the key of the threshold item
says that the steady state is unstable and that a mixture displaced from it oscillates on a limit cycle. The Math note
now says "a curve that spirals" rather than "spirals inward", because the Brusselator trajectory started inside its
cycle spirals outward onto it. The alt text already spoke of two starts and needed no change.

**PC-065** — Change. Section 20.2 now states the electron count of its neutral chain: "has one π electron per carbon,
so its N electrons fill its levels up to n = N/2".

**PC-066** — Change, within the OS [098] rewrite. The list of constants in the opening now ends "and, through a small
correction, the mass of the proton," so it describes R_H, which gives the 656.470 nm line. The full list for R∞
itself stays beside Eq. 17.4. The air–vacuum point is already handled in 17.1 and 13.3, where every compared
wavelength is a vacuum wavelength.

**PC-067** — Change. Section 22.5 now says "is allowed" or "can appear" for what symmetry permits, in the rule
statements, the exclusion rule, the Key idea, the caption of Figure 22.8, the note under Table 22.5, C22.13, and the keys of P22.27 and C22.13; "appears" stays for observed spectra (CO₂, N₂O, ethylene). Section 21.3 already used this
wording. The isotope-mass and OCS extensions are not added: the CO₂ assignments refer to the common isotopic form,
and the OCS key already gives the right result.

**PC-068** (should-fix) — Change. In 27.2 the Boltzmann factor of Δ‡E₀ now carries "the barrier between lowest
levels" (and K‡ separates into "the barrier and the count of states"); "height of the pass" is kept only for
the potential-energy surface, as in the caption of Figure 27.1.

**PC-069** (book) — Change in Chapter 8. Gas-only mole fractions are now x_B throughout Sections 8.1, 8.2, and 8.4,
with their practice items, solutions, table headers and the Figure 8.5 axis label and CSV (K_y becomes K_x).

**PC-070** (should-fix) — No change in the text (D31). `spec/notation.md` §3 now records that in gas kinetics [B] may
be a number concentration in molecule cm⁻³, with the unit always stated, which is the usage of Section 10.1 (which
introduces these units), Section 10.5, P10.6, P10.35 and the evaluations the data come from.

**PC-071** — Change. The heat-capacity ratio is written C_p,m/C_V,m, not γ, in the Your turn of Example 25.4 and in
P25.24 and its solution; the reference to Eq. 2.17 and all values stay.

**PC-072** — No change to the text, as decided in D31. `notation.md` §6 and §8 now record g_e from Section 17.3 (the
electron g-factor, signed), g in Part IV, and the degeneracy g only in Part V. The usage in 17.3 and the
cross-references in 24.1 and 24.3 are therefore consistent with the rule.

**PC-073** — No change. Chapter 0 may be skimmed, as its own opener says, so the one repeat of "the number of moles"
at the first equation of Part I helps the student who starts there.

**PC-074** — Change. Figure 1.9 is now placed at the bottom of a column (`[!b]`), so the photograph no longer sits
between the substitution step of Derivation 1.3 and its continuation; checked in the rebuilt PDF.

**PC-075** — Change. The In practice box "When the calculation will not run" now ends "A number that fails such a
check is a reason to inspect the input, method, basis, and convergence, whatever an assistant says." The shorter
sentence also removes the orphaned last word; the page break will be checked in the final layout pass.

**PC-076** — Change. A page that holds only comparison tables now starts them at the top instead of centering them
vertically, so D.4 no longer floats between two blank areas.

**PC-077** — Change. Table D.5's caption now opens with the finding: "Ionization energy generally rises across a
period and drops at the first atom of the next, but boron falls below beryllium and oxygen below nitrogen, and
aluminum, sulfur, and gallium repeat the pattern in the next periods (Section 18.3). The table lists the first
ionization energies of the atoms from hydrogen to rubidium and of five heavier atoms, in order of atomic number."
The range and the count come from the registry rows, not typed, and the generator stops if one of the named dips
does not hold for the registry values.

**PC-078** — Change. The cover and its back have the page labels "Cover" and "Cover verso", so no page shares a label
or a link destination with the Semester 1 divider.

**PC-079** — No change. The bound holds for the whole plant: an exergy balance (fuel exergy close to the heat released,
lost work leaving at ambient temperature) gives about 2 kJ/K per megajoule, well above 765 J/K, and Example 4.3 already
names the flue-gas loss.

**PC-080** — No change. The comparison is framed by "If the heat is delivered … from outdoor air at 0 °C" and rounded
to "about 35%"; it shows the order of magnitude, which is its purpose.

**PC-081** — Change. Section 4.1 now says "The system is closed, exchanging energy but no matter with its
surroundings, and whatever it does, the surroundings receive the heat q_sur = −q." In 4.3, "while the surroundings, a bath or the atmosphere, always do" became "while each reservoir that
supplies heat is taken to have one", and the Clausius inequality starts from "A closed system" (OS [052]).

**PC-082** — Change. "A phase transition at the temperature where the two phases coexist can accordingly be carried
out reversibly."

**PC-083** — Change. "A reaction that consumes gas nearly always has a negative standard reaction entropy"; the text
already calls the rule a rule of thumb and shows its limit with glucose.

**PC-084** (should-fix) — Change. The ozone work limit now refers to oxygen and ozone "both … pure and in their
standard states"; Example 5.1 and the caption of Figure 5.1 end with the condition that the crossover holds "for pure
calcite and lime with the carbon dioxide at 1 bar"; the Your turn of Example 5.1 and P5.2(b) ask for the temperature above which ΔrG° is
negative, and the P5.2 solution answers in the same words. The paragraph before Example 5.1 already explains real
mixtures, so no forward discussion of the kiln's partial pressure was added. All numbers are unchanged.

**PC-085** (should-fix) — Change. "For a liquid well below its critical temperature, Tα lies far below 1, and the same
equation predicts warming." This also answers the Section 5.2 half of PC-391.

**PC-086** (suggestion) — Change. "Water compressed reversibly and adiabatically by 1.00 × 10³ bar accordingly warms
by about 1.8 K, if this slope is taken as constant."

**PC-087** (suggestion) — Change. The lead of Section 5.4 now says that carbon dioxide at 50.0 bar behaves like an
ideal gas at 38.1 bar "whenever it meets a liquid or a solution"; "or other gases" is gone, because the value is for
the pure gas.

**PC-088** — Change. The dew-point paragraph now says that the air "cools at constant pressure", and the cylinder
paragraph that "as long as the cylinder stays at room temperature, the gauge therefore reads the same". No number
changes.

**PC-089** — Change. After Eq. 6.1, two phases now "coexist in equilibrium" (in place of "share a vessel") at the
points that satisfy it, and these points form the lines of the phase diagram "where no third phase has a lower
chemical potential". The triple point sentence uses the same words. Section 1.4 and C1.8 label the stable roots
adequately and are not changed.

**PC-090** — No change. At low pressure the heat-capacity argument is the right explanation of the fall of the
enthalpy of vaporization, and the text already says that the enthalpy falls faster near the critical point. A further
qualification would not help the student.

**PC-091** — Change. The sentence now says that the line becomes vertical as ΔtrsV → 0 provided that ΔtrsS stays
nonzero, and that at the critical point both ΔvapS and ΔvapV vanish, so the Clapeyron equation reads 0/0; the slope
there is the finite limit of the slope of the vapor-pressure curve from below. The "so" of version 1 is gone.

**PC-092** — No change. The box models the product's water as pure ice, as an In practice box should, and its two
sublimation pressures are the thresholds that set the flow. Solute effects lie outside the section.

**PC-093** — Change. The text now gives the radius of the meniscus sphere as r/|cos θ|, which is r/cos θ for water,
and says after Eq. 6.9 that h is measured upward from the level outside the tube, so the mercury is depressed by the
depth −h. Panel (b) of Fig. 6.8 is labeled −h, and its caption and long description say why.

**PC-094** — Change. The nucleation argument now states its premise: "In a vapor large enough that one drop leaves its
pressure unchanged, this difference stays the same as the drop fills". The sentence on heterogeneous nucleation
and the existing caution about small clusters stay.

**PC-095** — No change. The sentence is the standard first model of dialysis. The Donnan redistribution of permeant
ions changes the result by a few percent in your own example and belongs with the electrochemistry of Section 9.3;
a pointer two chapters ahead is what the book's voice rules discourage.

**PC-096** (error) — Change. "Each temperature hence has exactly one tie line" now reads "one tie line in each
two-phase region", which holds just above a eutectic, where a horizontal line crosses two two-phase regions. The
$F=0$ sentence now says that neither the temperature nor the composition of any phase can change, and the clause
after it moves "along a tie line" (formerly "along it"). The P7.23 solution was already consistent.

**PC-097** — Change. The Key idea of Section 7.4 now reads "The vapor over an ideal liquid mixture is richer in the
more volatile component; …", and the chapter summary follows. The hydrogen chloride paragraph now opens "A large
enough negative deviation produces the mirror image", matching "a large enough positive deviation" in Section 7.2.

**PC-098** — Change. The fractional-distillation subsection now starts from the right vapor: "Condensing the first
bubble of vapor in the Your turn of Example 7.4, with $y_\mathrm{A}=0.622$, and boiling it again …". The caption of
Fig. 7.6(b) already agreed.

**PC-099** — Change. Two sentences now close the gap in the partially-miscible argument: of all straight lines that
join two points of the $\Delta_\mathrm{mix}G$ curve, the lowest touches the curve at two points as a common tangent,
and its points of contact give the compositions of the two layers. By the tangent construction of Section 7.1, applied
to the Gibbs energy of mixing per mole of mixture, the intercepts of this tangent give the chemical potentials of the
two components (measured from the pure liquids), and each component accordingly has the same chemical potential in
both layers.

**PC-100** — No change. Section 7.2 states exactly this approximation where the equation is derived: $\mu_\mathrm{A}^*$
is strictly that of the pure liquid at $p_\mathrm{A}^*$, and the small difference from the pressure over the solution
changes it negligibly. Section 7.5 builds on that equation, and the Key idea's "pure substance" is read at the same
temperature and pressure.

**PC-101** (should-fix) — Change. After Eq. 8.5 the reaction now runs "until Q has risen to K or until a reactant
present as a pure solid or liquid is used up, as limestone heated in air can be". In the P8.24(b) solution, hydrogen
"adds no further restriction" and "runs out only at the corner ξ₁ = ξ₂ = 1 mol". The Key ideas of 8.1, 8.2, and 8.4
stay; they describe the gas mixtures that the sections treat.

**PC-102** (should-fix) — No change. Temperature acts through K: in Example 8.2, K grows about 850-fold between ice
water and boiling water, while the quotient of a frozen composition in the sealed tube rises only by 373/273. The
doubling every 9.0 K is stated for 298.15 K. The Key idea is reworded under PC-433.

**PC-103** (should-fix) — Change. The misconception box now reads "For a small addition, the dividing line lies at
a nitrogen mole fraction of one half (C8.3)". For the 1.0% addition of the box the exact line is 1/(2 + f) = 0.4975,
and C8.3 derives the infinitesimal limit.

**PC-104** (suggestion) — Change. "Within these approximations, activities change not the pH of a weak acid but
rather how much of it is ionized."

**PC-105** (error) — Change, as the editor-in-chief decided (D36, option 1). Example 8.3 now asks for the molality of
free Ag⁺ over solid AgCl, neglecting complex formation, and part (c) calls its result the free Ag⁺ molality. One
sentence adds that chloride also binds silver in AgCl(aq) and AgCl₂⁻, which the calculation neglects; with their
formation constants (log β₁ = 3.27, log β₂ = 5.27 from the USGS WATEQ4F database, now in the registry), the total
dissolved silver in 0.0100 mol/kg NaCl is about 30 times the free ion, so the solubility itself falls only about
20-fold. Figure 8.4's caption, ordinate ("Free Ag⁺ molality"), alt text, long description, and CSV headers say free
Ag⁺ with chloride complexes neglected; P8.17 says "neglecting complex formation", and its solution names the
free-ion molality. The Your turn adds no chloride and keeps "solubility". The common-ion lesson and all numbers
stay.

**PC-106** (should-fix) — Change. After Eq. 8.17: "Pressure enters the reforming quotient explicitly, because the
reforming makes two extra moles of gas, while the shift makes none and its quotient has no pressure factor. The
shift equilibrium still moves with the pressure, indirectly, because the two reactions share carbon monoxide,
water, and hydrogen." C8.8(a) now asks why the pressure does not matter "when the gases are treated as ideal". The
misconception box stays.

**PC-107** — No change. Section 9.1 derives the reversible state from an opposing voltage that moves the reaction
either way, and it treats the liquid-junction potential where the salt bridge is introduced. Mixed potentials and
loaded terminals lie outside the section's scope.

**PC-108** — No change. "In principle" already marks the idealization, and the next paragraph gives the operational
pH scale, the chloride convention and the standard buffers. The 0.002 pH is stated as the resolution that a 0.1 mV
reading allows, which it is.

**PC-109** — Change. Derivation 9.2 now uses the chemical potential of each species in the mixture,
(∂μ_B/∂T)_p = −S_B at fixed composition, with S_B its partial molar entropy (S_m for a pure species), before summing
over the reaction. The result, Eq. 9.7, is unchanged.

**PC-110** — Change. The sentence now reads "At the same composition, every cell built on the same reaction
accordingly shows the same cell potential at zero current". In P9.16(b), its solution and the C9.9(b) solution, the
energy is that delivered "at its nominal voltage", the phrase the misconception box already uses. The Key idea stays.

**PC-111** — Change. The sentence now says that the drop of water on iron "works in a related way, because the oxygen
couple lies higher at the oxygen-rich rim than under the center", instead of calling it a concentration cell of the same kind.

**PC-112** — No change. "How readily the membrane passes it" is the plain-language conductance, and the paragraph
already says that sodium leak holds the resting potential above the potassium value. A current-balance treatment is
beyond the section.

**PC-113** — Change. The resting potential and the peak of the action potential are now called typical, not
measured, in the text, the caption of Fig. 9.3, the figure labels, its CSV and long description, and Example 9.3.
All numbers are unchanged.

**PC-114** (suggestion) — Change. "The half order of hydrogen and bromine comes from the steps …" → "The half order in
bromine comes from the steps that make up the reaction, which Section 10.5 works out."

**PC-115** (should-fix) — Change. The ethanol box now says that each later half-life takes half as long as the one
before "as long as elimination stays zero order", which is why no half-life is quoted for ethanol.

**PC-116** (suggestion) — Change. Eq. 10.15 is now followed by "for k₁ ≠ k₂ (C10.8 treats k₁ = k₂)"; Eq. 10.16
follows from it, and C10.8 already derives the equal-rate limits.

**PC-117** — Change. The caption of Figure 6.7 now gives its axis as "against 1000 K/T", as the plot and its CSV
show, with the 1000 from a new key in the Section 6.3 script. Figure 27.3 had already been fixed by the Chapter 27
lead.

**PC-118** (should-fix) — No change. The sentence states the usual sufficient condition for the steady state, a
short-lived and scarce intermediate after the induction period, which also covers Michaelis–Menten kinetics, and the
paragraph before it already gives the rate-balance definition. C10.14(d) argues from the same picture after the
induction period that parts (b) and (c) establish.

**PC-119, PC-120, PC-688** — No change in this pass. The Chapter 27 lead already made the three Chapter 11 fixes in
Sections 27.1 and 27.2: "P, from A/A_coll" in Table 27.1, "a standard concentration would cancel in the same way",
and "E_a and A here are taken at the temperature of the measurements".

**PC-120** — Change. "No standard concentration enters" is now "the standard concentration cancels, so we write Δ‡G
without the standard-state mark", and k_BT/h is "the rate constant of a pass with no Gibbs energy cost" instead of "the
fastest that a first-order step could run". The same wording in Section 27.1 is listed for Chapter 27.

**PC-121** — Change. The Key idea of Section 10.3 now opens "A first-order reaction that runs both ways …", the limit
that the Chapter 11 fix placed on the sum k_f + k_r. The chapter summary, built from the Key ideas, follows.

**PC-122** — Change. (k_cat/K_M)/k_non is now named the catalytic proficiency of the enzyme. The thermodynamic cycle
stays as the general interpretation, but for invertase the reciprocal, about 1×10⁻¹⁶ mol/L, is called only a formal
concentration scale, not a dissociation constant, because the catalyzed and the uncatalyzed hydrolysis of sucrose run
by different mechanisms (Wolfenden and Yuan say so themselves). The closing comparison with invertase's K_M is
removed, since K_M is a half-saturation concentration, not a binding constant. The rate enhancement k_cat/k_non and
the 82 kJ/mol lowering stay as the standard comparison.

**PC-123** — Change. The paragraph after the misconception box now opens "The prediction that the viscosity does not
depend on pressure breaks down at the two extremes of density", so the near-vacuum case reads as a breakdown of the
model's description, not as a viscosity that itself depends on pressure. The solution of C12.3(b) now ends "so the
viscosity it gives predicts the drag only where $\lambda$ is much shorter than the gap." The misconception box and the
caption of Fig. 12.1 ("flows almost as easily") stay: for laminar flow at a given pressure drop, the flow depends on
$\eta$ alone, and the box speaks of the drag between layers.

**PC-124** — Change. The Math note on partial differential equations now says that the solution is "fixed by the
profile at the start and by what happens at the ends of the column or tube that holds the liquid." Eq. 12.8 is
introduced for a thin layer placed at $t=0$ in "a column of still liquid long enough that its ends play no part." No
new exercise was added; C12.4's thin-layer profile already belongs to this long-column case.

**PC-125** (should-fix) — Change. Example 0.1 now asks for "the wavelength whose photons carry, per mole, an energy
equal to the bond enthalpy", as its Your turn already does, and the Answer says "The wavelength whose photons carry
exactly the bond enthalpy is 274 nm". The Method's "For the longest wavelength" became "For that wavelength". The
example stays at the level of a bond enthalpy and adds no dissociation energy D₀.

**PC-126** (should-fix) — Change. The Key idea of 0.1 now says that comparing an energy with RT "shows whether thermal
motion can readily supply it", the same words go into the lead of "Energy on the scale of RT", and the paragraph on
covalent bonds ends "the ratio already sorts the energies that thermal motion supplies readily from those it rarely
gathers". The text adds no Boltzmann factors.

**PC-127** (should-fix) — Change, in part. The direction is fixed: "by the rule aˣ/aʸ = aˣ⁻ʸ, a change of ΔpH multiplies the
hydrogen-ion concentration by 10^(−ΔpH)". The definition through the concentration stays, because the sentence already gives it as
general chemistry's definition and says that the precise one uses an activity.

**PC-128** — No change in this pass. The Chapter 1 lead already rewrote the Math note of Section 1.4 in step with
Chapter 0: "because a negative value marks a maximum and a positive value a minimum".

**PC-129** (should-fix) — Change. The line "nRT (ln 2V − ln V)" is gone; the integral goes from nRT∫dV′/V′ straight to
nRT ln(2V/V) by Eq. 0.5, "with the volumes measured in any common unit, which cancels in the ratio". The chapter thus
never takes the logarithm of a volume, as its own misconception box asks.

**PC-130** (should-fix) — Change. The sentence now reads "For the air pressure, that term grows with the square of the
step", so it no longer follows the sine, whose first dropped term is cubic. The convergence remark is not added.

**PC-131** (suggestion) — Change. The opener now calls the 2.5 nm "an estimate of the length of a molecule"; the
example keeps its careful statement of what is a bound and what is a guess.

**PC-132** — No change. The sentence points to Graham's law of general chemistry, and even for openings that are not
small compared with the mean free path the leak rate at fixed pressure and temperature scales as 1/M^½, so the
conclusion the text draws holds.

**PC-133** — No change. The text first states the Maxwell–Boltzmann average, v_rel = √2 v_mean, and only then calls the
right-angle case a plausibility check, which it is: the root-mean-square relative speed of two molecules of equal
speed is exactly √2 v.

**PC-134** — Change. "The compression factor then departs from 1 at low pressure mainly through the term C′p²" (v1:
"only through"). The paragraph's next sentences already show the higher terms taking over at high pressure.

**PC-135** — Change. The note to Table 1.3 now says how B was obtained: "…the intercept of (Z − 1)V_m plotted against
1/V_m at low density, from a straight-line or quadratic fit" (a parabola through 1, 25 and 50 bar for helium,
hydrogen, methane and carbon dioxide; a line through 2–10 bar for nitrogen and argon). The 100-bar paragraph stays:
it is meant as a check of the truncation at a known density, and the text does not present it as a prediction.

**PC-136** — Change. "The constant b comes out close to the molar volume of the liquid, in which the molecules
almost touch. For carbon dioxide, b = 0.0428 L mol⁻¹, and the liquid at 220 K occupies 0.0377 L mol⁻¹." The packing
interpretation is gone; the text defines b as the excluded volume per mole after Eq. 1.24 and here compares it with
the liquid.

**PC-137** (error) — Change. The first law is now stated for "a closed system at rest as a whole" before Eq. 2.1 and
for "every process in a closed system at rest" after it. The Internal energy subsection a few paragraphs earlier
already says that $U$ excludes the kinetic energy of the system as a whole and its potential energy in the Earth's
field, so the qualifier now matches that definition; "as a whole" says which rest is meant, because the section also
speaks of "a system at rest in a given state", one in which nothing happens. The Key idea and the chapter summary are
not extended: they state the heat–work distinction, and the scope belongs where $U$ is defined and the law is stated.

**PC-138** — Change. "its internal energy depends only on its temperature" → "the internal energy of a fixed amount
of the gas depends only on its temperature". "The gas" is the one ideal gas of the sentence, so a fixed amount of it
also has a fixed composition; reacting mixtures, whose composition changes, are treated from Chapter 3 on. The later
uses in Sections 2.2 and 2.4 and in the solution of the Section 2.1 practice item all concern a fixed amount of one
gas and stay as they are. The argon example of the next paragraph speaks of one sample, so its amount is fixed, at a
given temperature and pressure. The pointer to Section 3.1 is left out, because the book keeps forward pointers to
the few a student can use at once (`voice_textbook.md` §6.4).

**PC-139** — Change. The caption of Figure 0.3 now reads "while its volume doubles slowly at constant temperature",
as the Chapter 2 triage asked, so that the area under the curve is the work of a reversible expansion.

**PC-140** — Change. "Because $q$ depends on the path, so does $C$" → "Because $q$ depends on the path, so does the heat
taken up per kelvin, and we must state the conditions …". $C_V$ and $C_p$ themselves are slopes of state functions,
as the Key idea says.

**PC-141** — Change. Example 2.3 now begins "A sample of carbon dioxide is heated …", in place of "A stream", so that
the prompt matches the closed system that the Method treats. C2.5 (the heat exchanger) and P2.13(b) (the open pan)
stay: for a fixed parcel of gas followed through them, $q=\Delta H$ and $w=-nR\Delta T$ hold as written.

**PC-142** — No change. "Close to reversible because the piston moves slowly" gives the physical reason the
reversible model applies to the diesel stroke; Section 2.2 names friction as the other condition, and the text after
Example 2.4 states the loss of heat to the walls.

**PC-143** — Change. A compression factor below 1 at one temperature does not fix the sign of $\pi_T$, so the sentence
that offered it as evidence is gone. Section 2.5 now says that $\pi_T$ "is zero for an ideal gas and in general nonzero
for a real one", and for nitrogen and carbon dioxide that "moving the molecules apart at constant temperature raises
the potential energy of their attractions, so $U$ grows with $V$ and $\pi_T>0$." The conclusion for these gases is
unchanged; the pointer to Section 1.3 went with the removed clause.

**PC-144** — No change. The Key idea's causal statement (a throttled real gas changes its temperature because its
enthalpy depends on pressure) is right, and the section itself teaches inversion. The text and the note to Table 2.4
already give the inversion temperatures "at 1 bar".

**PC-145** — Change. After Eq. 3.2 the sentence now reads "all three enthalpies in Eq. 3.2 must refer to one
temperature and one pressure, as at the triple point." P3.4, which uses the triple-point values as an estimate,
stays.

**PC-146** — No change. Every reaction enthalpy in Chapter 3 is for pure species in the phases the equation states,
which the text says at Eq. 3.3 ("in the physical state that the equation gives"). Partial molar quantities are
defined in Section 7.1, and a pointer four chapters ahead would not help a student here.

**PC-147** — No change. The Method of Example 3.2 states the 298.15 K standard-state basis, and the Answer ends by
noting that the reactor runs well above this temperature and pointing to Kirchhoff's law in Section 3.3. The opener
gives a round hook for the chapter and needs no process-engineering qualification.

**PC-148** — Change. After the kilocalorie values, Section 3.2 now says "These are heats of combustion, not the
factors that food labels use, which allow for the part of a food that the body does not absorb." The sentence does
not say that label factors are lower, because the usual factor for carbohydrate exceeds the 3.72 kcal/g of glucose.

**PC-149** — No change. The paragraph opens "The same bookkeeping extends to multiple bonds", so the sentence about
the weak second bond already sits inside the mean-bond-enthalpy accounting, as the review itself grants.

**PC-150** — Change. The script now constructs P3.17 (P3.19 in version 2, after the new conceptual items) from the
height of the peak above the dashed baseline that follows the fraction of unfolded protein, the same part of the
curve whose width at half height is 7.1 K. The prompt names that baseline and Figure 3.5, the reading is 28.5 μW,
part (a) now asks for the height of the peak above the dashed curve, 57.0 kJ K⁻¹ mol⁻¹ (the text keeps "excess heat
capacity" for the curve measured from the native baseline, which peaks at 62), and the triangle gives about
400 kJ/mol. The solution now says the estimate
lies below the 460 kJ/mol of the text "because the wings of the peak lie outside the triangle", in place of "within
4%". In the text the 7.1 K is now the width "at half its height above the dashed baseline", and the long description
of Figure 3.5 gives both heights, 62 kJ K⁻¹ mol⁻¹ above the native baseline and 57 above the dashed curve, with the
7.1 K width at the second.

**PC-151** — Change. Example 3.3 now ends "…= −1367.9 kJ/mol, which recovers, within the rounding of the readings,
the tabulated Δ_cH° = −1367.6 kJ/mol from which they were built." C3.5, whose reading is built the same way, has the
same wording in its solution. Under PC-031 and D24 the script now adds the gas correction to the unrounded Δ_cU, and
Δ_cU and Δ_cH print to 0.1 kJ/mol, as the book prints reaction enthalpies, so the printed line adds up:
−1365.4 − 2.48 = −1367.9 kJ/mol (v1: −1365 − 2.48 = −1367).

**PC-152** — Change. Section 0.2 ("The integral as an area", with Fig. 0.3) already finds the work of an expanding gas
as an area, so both pointers now go there. The opener's "Before you start" reads "reading an integral as an area
(Section 0.2)", and the Math note in Section 2.2 opens "In Section 0.2, we found the work of an expanding gas as the
area under its pressure curve. Here the curve is the external pressure …".

**PC-153** — Change. The Math note now says that, at equilibrium, e^(−Θ_E/T) is the probability that a vibration holds
at least one step hν, as Section 13.2 found for the standing waves of a cavity, and the graphite comparison reads
"Only about 2% of graphite's vibrations hold even one step at equilibrium."

**PC-154** — Change. The text and the caption of Figure 13.13 now say that the bright fringes are "close to" λ/d apart,
and the long description says the same; the misconception box says the pattern's shape is set by λ, d, and the slit
width; C13.12(a) asks for the fringes at the positions of Eq. 13.23; and the C13.12(b) key adds the condition λ < w,
so that the first zero of the envelope lies at a real angle. The values are those of the published slit geometry
(PC-882): 184 µrad and nine fringes.

**PC-155** — Change. The Answer of Example 14.1 now ends: "Part of the wave is also reflected at the edge of the
region; Section 15.2 shows how waves are matched at such an edge." The misconception box speaks of "a free electron with
the energy of Example 14.1, in the state e^{ikx}", so the 593 km/s belongs to a plane wave, not to the whole outer
state of the example.

**PC-156** — Change. The misconception box now uses squared moduli: |ψ₁ + ψ₂|² = 4|ψ₁|², |ψ₁ + ψ₂|² = 0 and
|ψ₁|² + |ψ₂|² = 2|ψ₁|², with the contributions adding "before the squared modulus is taken" and "the relative sign or
phase of two contributions" as the source of interference. The Einstein analogy says "the squared modulus of ψ".
P14.11 now speaks of a point "near the center of the screen", where the two amplitudes can be taken as fixed, and
its solution of "the squared modulus of the sum"; its numbers (2.25, 0.25, 9) stay.

**PC-157** — Change. C25.5(a) and its solution now speak of "the root-mean-square momentum nh/(2L)" of a box state,
as Section 15.1 does. Example 14.3 needs no change: the Chapter 14 triage found that its plane waves over whole
wavelengths do have sharp momenta.

**PC-158** — Change. The crude-model paragraph of "Color set by size" now says that the vacancy left behind, a
positively charged hole, is confined too and adds a box energy of its own, while the attraction between electron and
hole lowers the excitation energy. The Quick example already says "Suppose" and "roughly".

**PC-159** — No change. The sentence already says that the ripples have "exactly this shape" of the standing waves
just described and calls the crossings "these nodes", the standing-wave nodes; the caption states that the probability
density of the running wave is the same at every angle.

**PC-160** — Change. The caption of Figure 15.7 now reads "Probability density per unit of the scaled displacement y,
against y: (a) the ground state …", because ψ₀ is normalized per unit of x and the plot shows the density per unit
of y.

**PC-161** — No change (same issue as PC-046). The answer to C16.3 is right as it stands and needs no selection rule,
which the book introduces only in Chapter 21.

**PC-162** — Change. "For any other negative energy, the solution … grows without limit far from the nucleus." The
positive energies, where any value is allowed, are stated a few lines later.

**PC-163** — Change. The sentence now reads "Collisions at room temperature practically never lift an atom out of its
ground state, because the first step, 10.2 eV, is about 400 times the thermal energy k_BT."

**PC-164** (should-fix) — No change. Continuity, the boundary conditions and normalizability are the standard
conditions, and no trial function a student meets in the book fails to give a finite energy under them; the
counterexample is pathological.

**PC-165** (should-fix) — Change. The derivation now reads "For H₁₂ ≠ 0, the first equation gives c₂/c₁ = …", and
Eq. 18.4 is now "a quadratic in E often called the secular equation, which holds for H₁₂ = 0 as well (the first of
the two limits below)"; that limit, with the roots H₁₁ and H₂₂, was already stated a few lines later.

**PC-166** (should-fix) — No change. The sentence is an exact identity (34.0 eV − 29.8 eV is the first-order
error), and "avoid part of the repulsion" is a fair summary of what the difference means at this level.

**PC-167** (suggestion) — Change. "yet only 2s visits the core" is now "yet 2s visits the core about 10 times as
often", which agrees with the 3.4% and 0.35% given just before.

**PC-168** (should-fix) — Change. The step now begins: "Because the two labelings describe the same state, the
functions can differ only by a constant factor of modulus 1." The rest of the argument and the sentence that the
antisymmetry condition is a postulate are unchanged.

**PC-169** (should-fix) — Change. Chromium's 3d⁵4s¹ "has 6 unpaired electrons with parallel spins and 3d⁴4s² only
4", so the count is of unpaired electrons.

**PC-170** (should-fix) — Change. In Section 18.4 the one-electron sentence is replaced by "the two levels must
differ in parity (Section 17.3), the product of the parities of the occupied orbitals; when each level belongs to one configuration, the electron that changes its orbital
changes l by ±1." The lead of the section no longer counts "three" selection rules. In the P18.24(b) solution, parity
is the decisive reason: both 2p² levels have the same parity (both even, since two odd p orbitals give an even product), and spin–orbit coupling mixes only levels of
the same parity, so no mixing makes the line allowed. The P18.23(e) solution now also names the equal parity.

**PC-171** — No change. The sentence describes the computed curve of the two-1s model the paragraph has just set up,
and the figure says so. A dispersion well a few wavenumbers deep does not change "form no molecule" at the level of
this chapter.

**PC-172** — Change. The text now says that the two p orbitals of ethene "overlap most while they are parallel, and
their overlap falls to zero when one CH₂ group is twisted by a right angle about the C=C axis, which breaks the π
bond."

**PC-173** — No change. The book uses real π orbitals throughout, and the nodal-plane definition is right for every
orbital it draws.

**PC-174** — No change. "Drawn into a magnetic field" is the standard definition of paramagnetism, and the
liquid-oxygen demonstration has the field gradient that pulls; the more precise statement adds nothing a student
needs here.

**PC-175** — Change. The Math note now says that with S kept, the normalization also contains the cross term
2c_A c_B S, "which belongs to both atoms", and the usual bookkeeping splits it equally, a convention rather than a
result; it no longer calls the term density between the nuclei. In the P19.24(c) key, splitting the cross term
"assigns B … less of the electron" instead of "moves … from B back to A".

**PC-176** — Change. The Key idea and the lead of 20.1 now say that the bond angle can be "interpreted", not
"read", in either description, and the Walsh subsection opens with "The delocalized picture interprets the bond
angle through orbital energies". The closing paragraph, which compares the two readings, is kept; the text already
says that the hybrids take the measured angle as input and that the Walsh diagram cannot give the angle.

**PC-177** — Change. "Ethene, butadiene, benzene, and the other conjugated hydrocarbons are planar" is now
"Ethene, butadiene, and benzene are planar, as the Hückel model assumes for every molecule it treats."

**PC-178** — Change. The determinant touches zero without changing sign "at a doubly degenerate level, such as
benzene's pairs".

**PC-179** — Change. Section 20.3 now says that the change drops below a tolerance of 10⁻⁶ E_h in round 6, "where a
program with this tolerance would stop; the later rounds in Figure 20.5 show the iteration converging further." The
caption, the axis label, the long description, and the CSV header of Figure 20.5 now speak of the size of the
change, and the long description no longer says that the iteration stops at round 6. The factor −0.27 is now named
as the factor by which each round multiplies the error of the orbital, "measured by the mean square distance of the
electron from the nucleus", and "The iteration finds the best orbital" became "The iteration finds an orbital that
agrees with its own field, which for helium is also the best orbital that a given set of functions can form." The
Math note is kept.

**PC-180** — No change. The account of two errors of opposite sign, relaxation lowering the ionization energy and
the neutral molecule's larger correlation energy raising it, is the standard explanation of Koopmans' estimates,
and the text applies it to water, where the observed signs bear it out. A hedge would not help students here.

**PC-181** — Change. The last sentence of the Math note in 20.4 now says that a larger molecule also brings more
electrons, so that the slope measured for one molecule in ever larger bases understates how fast the cost of a
correlated method grows with molecular size. Example 20.4 states its assumption in the Method ("We assume that this
slope, measured by enlarging the basis of methanol, also holds for the larger molecule; for CCSD(T) the assumption
gives a low estimate…"), and the Your turn asks for the factor "if the slope of Figure 20.7 also holds for it". The
caption of Figure 20.7 now opens "CCSD(T), the most accurate of the four methods drawn, grows most steeply in cost
between the two largest bases" (CCSD, which is not drawn, is steeper still, as the text says), and the alt text
says the same. The answers are unchanged.

**PC-182** — Change. Output check 2 now says that the pre-proj lines are diagnostics computed before the program
removes the translations and rotations, that one of them lists all nine motions with the vibrations, that the
entries marked (TR) are the translations and rotations, and that only the Freq line counts. We checked this in the
book's archived Psi4 output.

**PC-183** — Change. The definition of a symmetry operation now requires "an identical atom, of the same element and
isotope", and the condition for a center of inversion "a twin of the same element and isotope". By the definition, HDO
is then no longer C₂ᵥ. No discussion of HDO or of the fixed-nuclei electronic problem was added.

**PC-184** — Change. Section 21.2 now states the scope before the row rules: "The character tables in this book have
real entries, and their rows obey rules that serve as a check on each table." Eq. 21.3 follows within that scope. In
the direct-product Math note of Section 21.3, the scalar argument is marked "as it does for one-dimensional species",
the squares read "each C₂ᵥ species times itself", and the degenerate case adds that the characters of the product are
still the products χ₁(R)χ₂(R), "because the matrix that acts on all products of the two sets of functions has the
product of the two traces as its trace". No equation changed.

**PC-185** — Change. The Key idea and the opening of Section 22.2 now say that a polar molecule absorbs in a series of
lines, that a linear molecule gives the even comb spaced by twice its rotational constant, and that for a diatomic
molecule the spacing gives the bond length. The chapter summary follows the Key idea.

**PC-186** — No change. The text defines r₀ as the length computed from B̃₀ and gives the right qualitative reason why
B̃₀ is smaller than B̃ₑ; the average of r⁻² behind it is a refinement beyond this course.

**PC-187** — Change. The anti-Stokes sentence now says that each state of the upper level holds fewer molecules than a
state of the lower one; the Boltzmann factors that follow are per state.

**PC-188** — Change. Section 22.5 now says that none of the main gases of dry air has a vibration that absorbs
infrared light. Table 22.3, the opening of Section 22.3, and P22.13 speak of vibrations or of isolated molecules and
stay.

**PC-189** (should-fix) — Change. The progression sentence now reads "so, for wells of similar shape, a measured
progression reveals how much the bond changes in the excited state". In the P23.3 solution: "Using the softer
B-state frequency for both wells spreads both wavefunctions and raises the overlap." The Key idea stays, since how
much the bond changes includes its stiffness.

**PC-190** (suggestion) — Change. The mirror paragraph ends with "Lasing starts once the gain on a round trip exceeds
the losses at the mirrors and in the medium." This states when lasing starts, as distinct from the onset of
inversion that the C23.7 solution now names (see PC-376).

**PC-191** — Change. The generic statements now hold for either sign of γ: radio waves lift a nucleus "from the
lower level to the upper (α to β for the proton)"; before Eq. 24.5, "For positive γ, as for the proton, α is the
lower level, and the fraction of nuclei in excess in it is then …"; and "the largest component" of the moment is
now "the component of its moment at m_I = I". The signed level energies, the Boltzmann algebra and C24.1–C24.2 are
unchanged.

**PC-192** — Change, through OS [134]: the new sentence on the second, sine channel explains how lines on both sides
of the reference are told apart.

**PC-193** — Change. "Gradients along the other two directions, applied with different strengths in repeated
experiments, encode the other two coordinates and extend the map to an image." The one-axis derivation is unchanged.

**PC-194** — Change. The text now compares two configurations whose fractions give different values of the sum.

**PC-195** — Change. "molecular vibrations, which take up energy only once the temperature is high enough" implied a
threshold; nitrogen's vibration already contributes at 1000 K, far below its characteristic temperature. The sentence
now reads "molecular vibrations, which take up more energy per kelvin as the temperature rises." Section 25.4 quotes the old
sentence; the Chapter 25 edit (PC-403) changes the quotation to match.

**PC-196** — Change. The pair potential of Eq. 26.6 is now "measured from that of the separated pair (zero at infinite
separation, Figure 1.6)".

**PC-197** — Change. "The real vapor is denser than an ideal gas" is now "the real vapor is not an ideal gas"; the
conclusion that both corrections lower the entropy, so that the Sackur–Tetrode value is an upper estimate, stays.

**PC-198** — Change. The caption of Figure 26.4 now says the tabulated values come "from twice the logarithm of the
formation constant of I(g) minus that of I₂(g)". The script already computed it this way; the plot is unchanged.

**PC-199** (should-fix) — Change. Both places in 27.2 now say the bimolecular entropy of activation is "usually
negative".

**PC-200** (should-fix) — Change. The pressure standard state now enters "with the ideal-gas concentration p°/(RT)
in place of c°". The E_a result is unchanged.

**PC-201** (should-fix) — Change. The paragraph now says that simple tunneling corrections bend the line upward,
and that the lipoxygenase effect is instead nearly independent of temperature, so its two activation energies are
nearly equal; the large effect then sits in the ratio of pre-exponential factors, which transition-state theory
assigns to κ(H)/κ(D).

**PC-202** — Change. P19.14 now begins "In a homonuclear diatomic molecule, inversion through the center …".

**PC-203** — No change. The prompt of C19.6(c) asks the question "at the level of orbital energies", and the answer
stays at that level.

**PC-204** — Change. The card title is "C carbon", the graphite rows read S°m(s, graphite) and Vm(s, graphite), and
Table D.1 lists C(s, graphite) beside C(s, diamond). The two diamond entropies (USGS and WebBook) stay, told apart by
their source column.

**PC-205** — Change. The cards print the temperature that each entry's conditions state (298.15 K in 30 of 31 cases)
instead of the 298 K of the registry key, and Table D.2's caption now says that its values are rounded and that the
cards give the registry values.

**PC-206** — Change. The three rows now read "Henry's law solubility, H^cp = c/p (water, 298.15 K)", with "dissolved
CO₂ molecules" on the carbon dioxide row. The conversion to the K_H of Table 7.1 stays in Section 7.2.

**PC-207** — Change. Table D.3's note names the compilation, Bratsch (1989), Table 1, at 298.15 K with a 1 atm
standard state for gases, and Bratsch 1989 is now in the Sources list. The note on the fourth decimal place stays.

**PC-208** — Change. Table D.4 heads the column B̃e, marks the rows that give B̃0, and prints each molecule as the
isotopologue the source measured (H³⁵Cl, H⁸¹Br, ¹²C¹⁶O …). The cards name B̃e and B̃0 apart, and a bond length is
called r_e only where the registry records an equilibrium structure.

**PC-209** — Change. The registry now records α's relative standard uncertainty as 1.6 × 10⁻¹⁰ (CODATA 2022), and
the regenerated constants page prints it. The generator's rounding check was adjusted so that only α's row changed.

**NEW-fm-1** (D6) — Change. The copyright page's statement now says that Oliver Steinbock reviewed samples of the
work as it was written (instead of "reviewed in part"), and adds: "Version 2 was revised in response to his reading
of the whole of version 1 and to an independent review by ChatGPT (OpenAI); a reply letter in the repository
answers every point." The preface says the same in one sentence. The reviewing model is named as "ChatGPT (OpenAI)";
a more exact model name can replace it.

**NEW-fm-2** (D7) — Change. "The checkers caught most of them" becomes "their checkers caught many of them", and a
new sentence states the measured result: "Oliver Steinbock then read all of version 1, and an independent review by
ChatGPT (OpenAI) found [N] errors and [M] smaller problems in its 630 pages; version 2 answers both reviews." N and M are placeholders until the finished reply letter gives the confirmed counts. The
nitrogen dioxide example stays. "As they do in every first edition" now reads "as they do in every textbook".

**D34** (requested by the Chapter 1 lead) — New sentence in the preface's statement on data: "Values that the book
calls measured include evaluated reference data, such as the fluid properties that the NIST Chemistry WebBook
computes from reference equations fitted to many experiments." The Data opening carries the same sentence. The
chapters fixed locally only the comparisons that were circular.

## Back matter

**PC-210** — Change. The two 300 K series now have distinct labels: "Isotherm at 300 K: pressure, amount density and
phase" and "Isotherm at 300 K: amount density, molar enthalpy and molar entropy".

**PC-211** — Change. Every credit now names its section and figure through cross-references found in the section
files, so Figures 25.3 and 25.8 carry their numbers, and a figure added or renumbered in version 2 can never leave a
stale number. The credits follow the order of the book.

**PC-212** (should-fix) — Deferred. The decision (D49) is a one-chapter trial with Chapter 0 first, and that trial
belongs to the book-wide MathML pass, which a separate agent runs on the style files and a probe of the luamml output.
Chapter 0's sites are listed for it; no Chapter 0 source has changed for this item yet.

**PC-213** (should-fix) — Change, smaller than proposed. P10.13 no longer points to P10.10, which gave the rate
constant and so the order: its data are now "concentrations of a reactant A … computed from a simple rate law for
one run", and the solution writes $c_\mathrm{A}$. The numbers and the three-plot task are unchanged, so the order is
now found only from the plots.

**PC-214** — Change. P6.16(c) now gives both calorimetric enthalpies of vaporization of benzene: 30.75 kJ/mol at the
boiling point and, for the saturated liquid, 33.86 kJ/mol at 298.15 K, so the student can diagnose the approximation
from the prompt; the question now asks which approximation is to blame "for the error in (b)", since "the
difference" could be read as the gap between the two enthalpies. The solution is unchanged.

**PC-215** — No change. P7.21 practices the lever rule on a given tie line; turning it into three cases (inside and
outside the two-phase region) would redesign the item rather than fix it.

**PC-216** (suggestion) — No change. Example 5.4 and C5.8 already train the trapezoid route, and replacing P5.25
would remove a working problem–solution pair without adding coverage.

**PC-217** (suggestion) — Change. P0.15 no longer converts Fermi's yield to joules. It asks for the volume of air a
resting adult breathes in one hour, with the student choosing and stating a breath volume and a breathing rate, and
for what doubling either input does. The solution shows one choice (500 mL, 15 per minute, 450 L) and notes that
doubling both inputs multiplies the result by four, which prepares C0.6.

**PC-218** — Change. P13.12 keeps (a) and (b) and adds (c), a near-infrared diode laser at 750 nm (a chosen value).
Its 1.65 eV photons lie below the 1.82 eV threshold, beyond the threshold wavelength of 683 nm from Example 13.2, so
the key says that no electrons leave at ordinary intensities and there is no stopping potential to report.

**PC-219** — Change. C14.5 now prepares the electron "in an equal superposition of the two", and the solution says
that the probability "sloshes back and forth across the defect" instead of "the electron moves back and forth". No
part on mixtures is added.

**PC-220** (suggestion) — No change. The proposed trial function would be a new problem rather than a correction.
C18.2 and the worked parabola already train the variational quotient, and P18.2 tests a different point, how the gap
scales with the box length.

**PC-221** — Change. P22.18(b) now reads "Bound levels exist only up to this maximum, for v + ½ < 1/2xₑ."

**PC-222** — No change. The solution of P26.9(b) supplies the argument that makes "must" hold: the liquid's entropy
cannot be negative, and rotation is nearly unchanged on boiling, so translation alone sets the ceiling.

**PC-223** (suggestion) — No change. A forward exercise needs a barrier for F + H₂ that the book has no data for,
and an illustrative barrier would make the comparison with the measured rate constant circular. The Worked example
and Table 27.1 already build steric factors forward from partition functions.

**PC-224** — Change. A table whose first column names its rows says so with `\tablerowheaders` (no-op in the HTML,
which already marks row headers): Tables 10.2, 21.1, 21.3 and 24.1 and every data card. In the tagged PDF their first
cells are now row headers.

**PC-225** — Change. In print, each practice and challenge label links to its solution; in the HTML, each item number
links forward to its solution. The backlinks from the solutions stay. The answers-only edition is deferred (D29).

**PC-226** (should-fix) — Change. The C0.6 solution now says that another choice "changes the result in proportion to
the square of the amount of air in a breath, because that amount enters both Caesar's breath and yours". The answer,
about one molecule, is unchanged.

**PC-227** — Change. C1.6(d) solution: "The higher terms, which describe encounters among three or more molecules at
once, add about …", in line with Section 1.3 (C describes encounters among three).

**PC-228** — Change. The solution of C3.2(b) now ends "so w = −27.5 kJ for the system of broth and released gas",
which puts the work where the gas does it.

**PC-229** — Change. C4.2(d) now reads "the probability is so small that the event is never observed". The contrast with
the pore, where a lopsided arrangement "turns up regularly", stays, since it rests on the rapidly changing microstates the
sentence names.

**PC-230** (error) — Change. In C5.2(c) and its solution, −ΔcA° is now "the limit on the total work at constant
temperature between these standard states", not a constant-volume limit. The values (812.8 and 817.8 kJ/mol) and the
explanation through the 4.96 kJ/mol of atmospheric work are unchanged.

**PC-231** (suggestion) — Change. The C5.6(c) solution no longer says that the second digit is secure; it now reads
"…uncertain by about 0.042 GPa, a few units in its third digit, and 1.5 GPa states the result to the figures the data
support."

**PC-232** — Change. C6.5(c) now gives the slope of the melting line of carbon dioxide at its triple point,
46.8 bar/K, and asks where the solid and liquid lines cross at 1 atm. The solution places the crossing 0.089 K below
216.59 K and shows that over so small a step no chemical potential changes by more than about 19 J/mol, while the
vapor lies 2.94 kJ/mol below; the vapor therefore stays lowest at the crossing, and the entropy-order argument
follows as before. We used the slope rather than the entropy of fusion because the NIST WebBook lists no enthalpy of
fusion for carbon dioxide and the secondary values disagree; the slope is the book's checked Span–Wagner value,
which Section 6.3 also prints.

**PC-233** — No change. Both solutions give the standard mechanism correctly: droplets hold the vapor near the vapor
pressure of the liquid, so ice crystals grow at their expense, and in a mist the large drops grow at the expense of
the small ones, as Section 6.4 states.

**PC-234** — No change. The inference in the C7.10(c) solution, that a positive deviation from Raoult's law raises
each liquidus above the ideal curve, is the thermodynamics the challenge teaches, and Section 7.4 shows it with data
for the benzene branch.

**PC-235** (should-fix) — Change. C8.1(c) ends "so that pure A is not the equilibrium composition".

**PC-236** (error) — Change. The C8.9(c) solution now says that the mole-fraction quotient times the pressure factor
(p°/p)² equals K/K_φ = 1.9 × 10⁻⁴, so the mole-fraction quotient itself is (K/K_φ)(p/p°)² = 17, given to the two
figures of K/K_φ. The values of s, x, and the ammonia mole fraction were already right and stay.

**PC-237** — Change. The C9.7(b) solution now says that the net charge that enters, carried mostly by sodium ions,
corresponds to about 8 × 10⁶ singly charged ions. The numbers are unchanged.

**PC-238** (should-fix) — Change for Chapter 8. The C8.3 solution now takes the logarithms "with each amount in
moles, so that every logarithm takes a pure number". The C9.8(d) half is passed to the Chapter 9 editor.

**PC-239** (error) — Change. The solution of C10.14(c) now integrates the product rate $k_2[\mathrm{A}^*]$ with
$[\mathrm{A}^*]$ from part (a), which gives the fraction $k[t-(1-\mathrm{e}^{-st})/s]$: "At the end of the induction period, 4.19 ms, 0.030% of A has
become product and 0.090% is in A*, so [A] has fallen by only 0.12%". The script checks these three numbers against
the exact solution of the coupled A, A* equations. The 4.19 ms and 11.0 s are unchanged.

**PC-240** (suggestion) — No change. The prompt allows oxygen to change by 1%, and the solution says that the rate
law in $[\mathrm{NO}]$ alone holds throughout the run under that premise; the scope is declared.

**PC-241** (should-fix) — Change. The solution of C10.9(c) now ends "The estimate halves each time n doubles, and the
true errors approach this behavior as n grows." The prompt speaks of the leading term and stays.

**PC-242** — Change. The key of C11.9(c) now says that Euler steps would show "an outward spiral that drifts ever
farther from the exact closed cycle".

**PC-243** — Change. The text and C13.9 now state the shared-level condition: the text takes two lines that end on
the same level, and C13.9 says that for such lines the difference of their wavenumbers is the gap between their upper
levels. The Balmer calculation and the infrared
prediction are unchanged.

**PC-244** — Change. C13.2 now says "Assume waves of equal amplitude, as in Figure 13.2", and P13.7 says "Assume the
two beams have equal amplitudes and arrive in step when their paths are equally long." The answers are unchanged.

**PC-245** — Change. The C13.11(b) key now says that the scaling check uses the de Broglie wavelength at 54 V,
0.167 nm, not the 0.165 nm the crystal reported.

**PC-246** — No change. Within the model the solution states, the weighted centroid of the 2p pair is the right
reference. The solution measures 2s from the measured centroid, gets the right number and names the cause. Adding
the other shifts would add no physics for students at this point.

**PC-247** (suggestion) — Change. The C18.3(c) solution now calls the second-order estimate "a truncated expansion,
not the energy of a trial function, so no bound applies to it."

**PC-248** — Change. In the C19.7(b) key, "from minimum to minimum" is replaced by "as if A and B had the
zero-point energy of X", which is what adding the term energies to the measured threshold to X assumes; the values
stay. The prompt already says "as if each state sat at its minimum".

**PC-249** — Change. In the C20.8 solution, the slope at the fixed point is now −K_a/(2x) = −4.0. Prompt (b) now
asks the student to "show that its slope at the fixed point is below 1 in size for any concentration", which is what
the solution shows.

**PC-250** — Change. The solution of C21.6(b) now says that the per-class lists "are orthogonal when each class is
counted as often as it has operations", and that the dimension argument holds "with that weighted sum". The
conclusion is unchanged.

**PC-251** — No change. C22.12 sets up exactly this comparison at two wavenumbers, and its conclusion, that the bend
carries the effect of CO₂ on the outgoing infrared, is the established one.

**PC-252** (should-fix) — No change. The C23.1 solution follows the bookkeeping of Section 18.4, which says that only
counts are sorted and that where a cell holds several microstates, the term states are combinations of them.

**PC-253** — Change. The C24.6(b) prompt adds "Take this time as the shortest record that resolves them.", and the
solution calls 1/Δν "the usual estimate of the resolution of a Fourier transform". The numbers are unchanged.

**PC-254** — Change. C21.4(a) now asks for "the four characters".

**PC-255** (suggestion) — Change. In the C23.8 solution, "the first-order rate constant k" is now "the rate constant
k", since dx/dt = −k(1 − 10^(−A₀x)) is not first order; its units, s⁻¹, are unchanged.

**PC-256** — No change. C26.2(b) asks for the result with Stirling's approximation, and the leftover ½ ln(πN) is
negligible beside 2N ln 2 for any macroscopic N.

**PC-257** — Change. The constant-$\kappa_T$ result is a first-order estimate, so P2.26 now asks to "estimate the
change in its volume", and the solution says "with $\kappa_T$ constant and $V$ nearly unchanged,
$\Delta V\approx-\kappa_T V\Delta p$". The answer, −4.52 mL, stays as that estimate; the exact constant-$\kappa_T$ value,
−4.51 mL, differs in the last digit.

**PC-258** — Change. The solution of P2.24 compared fractional expansions but read as if it compared volumes. It now
says "so the fractional expansion of the gas per kelvin is about 11.1 times that of water."

**PC-259** — Change. The solution of P3.12 (P3.13 in version 2) now reads "Divided equally among the three N–H bonds,
it gives the mean N–H bond enthalpy, 390.9 kJ/mol; the successive dissociation steps differ, as for water."

**PC-260** — Change. P6.2(b) now asks about "pure, air-free" ice, liquid water, and water vapor, since with air
present the three phases do coexist at 1 atm total pressure. The P6.3 solution now says "at or above the triple
point".

**PC-261** — No change. A saturated vapor has Z < 1 and the liquid volume is positive, so ΔvapV < RT/p and the
estimate from an ideal vapor comes out high below the critical point; the solution and the text (with its 0.4%)
state the sign correctly.

**PC-262** — Change. P7.6(b) now asks "by about how much does the Gibbs energy change", and the solution says that so
small a transfer leaves the difference of the two chemical potentials practically unchanged; treating it as constant
gives $\Delta G\approx[\mu_\mathrm{A}(1)-\mu_\mathrm{A}(2)]\,\Delta n_\mathrm{A}$. The answer, −1.5 J, is unchanged.

**PC-263** — Change. P7.16(b) now says that the salt curve lies below the line $2K_\mathrm{f}b$ "at every molality
shown"; beyond the plotted range it does not.

**PC-264** (error) — Change. P8.6(b) now asks why a pure solid can be left out of the reaction quotient, and the
solution says that setting the activity to 1 leaves K unchanged and changes the reaction quotient by the factor 1.021
when graphite appears once in the equation, and by a^|ν_C| in general. The main-text sentences on condensed phases
are standard and stay.

**PC-265** — Change. In the P9.6 solution the reaction Gibbs energy is "that many times RT below zero". In P9.13 and
in the In practice box on the pH meter, numerator and denominator of the slope are now taken in the same direction,
so the slopes read −60.94 and −57.96 mV per pH unit, and their sizes are compared with the Nernst slope.

**PC-266** — Change. P9.11 now says "Take the activity to fall in proportion to the concentration." The answer is
unchanged.

**PC-267** — No change. The large-cathode, small-anode effect at a scratch in tin plate is the standard reason for
the faster attack, and the solution gives it as the reason.

**PC-268** — Change. P9.22 now asks why the change moves the resting potential of heart and nerve cells toward the
firing threshold, and the solution no longer says that less stimulus is needed to fire.

**PC-269** — Change. The key of P11.10(a) now writes "θ = bp/(1 + bp), with bp = b × (1 bar)". The values are
unchanged.

**PC-270** (suggestion) — No change. The prompt and the text compare reactions with the same first half-life, and the
sentence counts half-lives, so "slower" has a single meaning there.

**PC-271** — Change. P12.4(b) now asks "What does Eq. 12.5 predict for the ratio of its viscosities at 50 bar and
1 bar, and hence for its viscosity at 50 bar?" The solution says that the model predicts a ratio of 1 and, with the
viscosity at 1 bar, 22.62 µPa s also at 50 bar. The numbers and the percent comparison in (c) are unchanged.

**PC-272** — Change. The P13.9(b) key no longer says the Rayleigh–Jeans law fails only near the peak; it now says that
the Rayleigh–Jeans value exceeds Planck's by an amount that grows with hν/k_BT and reaches 10% near 11 GHz (computed by
the section's script).

**PC-273** — Change. P14.2(c) and its solution now speak of "the difference of the two angles, measured from z to w".
The printed 3.86 rad stays: it is the difference of the printed angles 2.68 and −1.18 rad, and the full-precision
3.854 rad agrees within their rounding.

**PC-274** — No change. Sections 14.2 and 14.4 already present the plane wave as the idealized limit of a wave packet,
so "a plane wave obeys it with Δp = 0 and an infinite Δx" reads in that sense.

**PC-275** — Change. P15.15(c) now reads "Replacing both atoms of H₂ by D lowers its frequency by nearly $2^{1/2}$.
Explain why replacing H by D in HCl lowers its frequency by less." The solution is unchanged.

**PC-276** — No change. The model well is "infinitely deep, infinitely narrow", and saying that the equation can
balance a kink only where V is infinite is correct at this level; the strength of a delta-function well is beyond the
chapter.

**PC-277** — Change. The P15.7(c) solution now says that a measurement with light averages over many humps and finds
the atom evenly spread, as for a classical atom, matching the resolution argument of the main text.

**PC-278** — Change. The P13.20(c) key now compares model and measurement at 400 K directly: the model's C_V,m/3R is
0.513, just past one half, and the measured C_p,m/3R is 0.474, still below it, about 8% apart, within the departures
the section reports for graphite. The model reaches one half at 392 K, somewhat earlier than the measurement.

**PC-279** (should-fix) — No change. No calculation is wrong, and "heavier in effect" is the standard chemists'
account of the contraction of s orbitals, already hedged in Section 18.3; the outline allows only a qualitative
sentence on relativistic effects.

**PC-280** — No change. The nuclear moment is about a thousand times smaller than the electron's and outside the
scope of the item; "within the electron-spin model" would be a defensive qualifier.

**PC-281** — No change. The text of 16.2 already says that such polynomials are not acceptable wavefunctions until
multiplied by a function of the distance from the origin, and P16.15 uses the same phrase as the text it practices.

**PC-282** (suggestion) — Change. P18.4 now describes the wide exponential as "a function with a cusp like the true
one but twice its width".

**PC-283** — Change. The P19.27(b) key now writes the Coulomb energy of the ion pair as negative,
−(1.440 eV nm)/(0.1564 nm) = −9.207 eV; part (c) keeps the magnitude, as before.

**PC-284** — Change. Both the text after Example 20.3 and the P20.20 solution (P20.18 in version 1) now name 3-21G,
12.99 eV, as the set whose HOMO estimate comes close to the measured 12.6 eV by a cancellation of errors. The
STO-3G values and their error directions are unchanged.

**PC-285** — Change. The solution of P21.3 (now P21.4) now reads "it only asks whether the operations together leave
some direction unchanged." The solution of P21.1 (now P21.2) was correct as written and is unchanged.

**PC-286** — Change. The solution of P21.13 (now P21.15) now reads "and each product matches a row of the table, as
the cases below show." The listed products are unchanged.

**PC-287** — Change. The key of P22.9(b) now says that the most populated level is one of the two integers on either
side of J_max, the one that holds more molecules, and checks the cloud with the populations of part (c). The answers,
J = 1 and J = 16, are unchanged.

**PC-288** — Change. P22.23 and its key now say that the anti-Stokes line gains relative to the Stokes line.

**PC-289** (should-fix) — No change. In solution, the GFP triplet emits essentially nothing and photobleaching yields
are tiny, so the energy not emitted does end as heat, and the solution already names both contributions to it.

**PC-290** — Change. The P24.9(b) solution now says "Within each methyl group, rotation about its single bond makes
the three protons equivalent", which agrees with the three signals.

**PC-291** — Change for P24.13. The solution adds that the deuterium can still couple to the CH₂ protons, but the
same fast exchange that put it there averages this coupling away, so the CH₂ signal stays a quartet. P24.12 already
argues from couplings too small to resolve and is unchanged.

**PC-292** — Change. The P25.14 solution now says that the electron's wave behavior matters wherever it is
confined on atomic scales, instead of calling its motion thoroughly quantum mechanical.

**PC-293** — Change. The P25.19 prompt now states that the gas enters the stage as normal hydrogen, with the ortho
mole fraction 0.749 that it had at room temperature.

**PC-294** — Change. The solution of P26.15(b) now ends "Nearly half of the Cl₂ molecules are dissociated.", which
matches the question. The extent x itself is unchanged (0.48).

**PC-295** (should-fix) — Change. P27.7(a) now reads "Forming the activated complex from one molecule has
Δν_g = 0". The numbers are unchanged.

**PC-296** — Change. "A steady inversion exists only while pumping …"

**PC-297** — Change. P25.12 and its solution no longer call 1333 cm⁻¹ a measured fundamental: the symmetric stretch is
"the value deduced for it alone from two Raman bands", the wording of Section 22.5. The numbers are unchanged.

**PC-298** — Change. The factor e^{−iωt} now "turns Ψ clockwise in the complex plane when E is positive
(counterclockwise when it is negative) and completes one turn in the time 2π/|ω| = h/|E|". The Key idea is unchanged;
the body already notes that the zero of energy is ours to choose.

**PC-299** — Change. Orthogonal states now "have a zero overlap integral. That holds even though both functions are
nonzero over the same region, as the sines of Figure 14.5 show." This replaces "do not overlap at all".

**PC-300** — Change. Derivation 19.1 now sets the derivative of E to zero as "a condition that holds at the minimum
of the energy and equally at its maximum", so using both roots afterward is consistent.

**PC-301** — Change. Derivation 22.1 now ends "For spacings on a straight line, as for Morse levels, the area is
exact; for real levels, the error lies in the line itself." Its two displays now write D₀/hc = rather than ≈,
because the derivation assumes spacings on a straight line.

**PC-302** — Change. The Derivation now says that in a large sample the fraction N_i/N is at any instant close
to the probability, as the narrowing in Figure 25.2 shows.

**PC-303** — Change. After Derivation 3.1 the sentence now reads "When the amount of gas does not change, Δν_g = 0
and Δ_rH = Δ_rU to this approximation." The glucose example that follows, six moles of oxygen consumed and six of
carbon dioxide formed, now illustrates the sentence instead of contradicting it.

**PC-304** — Change. Derivation 3.2 now says "since O₂(g) is oxygen in its reference state" in place of "since
oxygen is already an element".

**PC-305** — Change. "In 1936, Giauque and Stout measured the heat capacity of ice from low temperature to its melting
point. Comparing the calorimetric entropy of the vapor with the value from molecular properties, they found a residual
entropy of …". The registry's history entry says the same.

**PC-306** (suggestion) — Change. The glucose passage now names the source of the extra work: "the entropy term adds
78.2 kJ/mol, heat that a reversible conversion draws from the surroundings".

**PC-307** (should-fix) — Change. Section 5.3 now reads "At constant temperature and pressure, with expansion work as
the only work, −ΔrG/T is the total entropy change …". The chapter opener said that the Gibbs energy "decides the
direction of any change at constant temperature and pressure", which has the same gap; it now says that the Gibbs
energy "decides which changes can run by themselves", the wording of the Key idea of 5.1.

**PC-308** — Change. "A measurement of one chemical potential across the composition range therefore fixes the other"
now continues "once its value at one composition is known", as the volume example a few paragraphs on already does.

**PC-309** — Change. Derivation 9.1 now advances the reaction by an infinitesimal dξ, with đw_nonexp and dG, so the
composition stays fixed by construction. Eq. 9.1 is unchanged.

**PC-310** (suggestion) — No change. "M is in such excess that [M] stays constant" already says that M is nearly all
of the gas, so $p_\mathrm{M}\approx p$; the proposed sentence would restate it.

**PC-311** — Change. In Derivation 12.1, $Q=mv_x$ is now "the mean $x$-momentum of a molecule of mass $m$ in a layer
flowing at $v_x$", so $v_x$ cannot be read as the molecule's own thermal velocity.

**PC-312** — No change. The derivation already says that, in the limit, "the concentration in the slab becomes the
concentration at $x$", so $c_\mathrm{B}$ in the slab balance is the slab's concentration; a separate symbol for the
slab average would add notation without adding clarity.

**PC-313** — Change. The long description of Figure 13.8 now adds that at the scale of the plate the D pair is drawn
as one line.

**PC-314** — Change. The alt text of Figure 13.10 now says "lead is near 1 from 100 K", and the long description calls
the points the measured constant-pressure molar heat capacity divided by 3R and says that the two curves are computed
from Einstein's model.

**PC-315** — Change, in Figure 13.13 only. Its long description now says "Each dot is one computed arrival, drawn at
random from the ideal two-slit pattern." The figures of Chapters 19 and 22 are unchanged, because their captions,
which screen readers also read, already separate model and measurement.

**PC-316** — Change. The long description of Figure 14.4 now says "inside the Gaussian envelope exp(−x²/4σ²), with
σ = 0.10 nanometers", so it no longer calls σ the width of the envelope.

**PC-317** — Change. The long description of Figure 15.6 now says "Each curve's height is drawn to an arbitrary
scale, separate from the energy axis." Figure 15.1 had the same gap and gets the same sentence.

**PC-318** — No change. The caption of Fig. 17.8, which both editions show with the figure, says "vacuum
wavelengths". The long description supplements the caption. The same holds for Fig. 18.6.

**PC-319** — Change. The alt text of Figure 19.8 now runs "from 2 percent of the limit for CO to 84 percent for
LiF", and the script checks that CO has the lowest share.

**PC-320** — Change. The alt text of Figure 21.2 now matches the caption's scope: "Flow chart of yes-or-no questions
about rotation axes, mirror planes, and inversion that assigns the point groups used in this book." The chart and its
long description are unchanged.

**PC-321** (should-fix) — Change. The long description of Figure 23.4 now says that the ratio rises linearly from 1
and that its excess over 1 is proportional to the quencher concentration. Text and caption were already correct.

**PC-322** (should-fix) — Change. The text now says that the lower level never holds more than k₂₁/k₁₀ = 0.010 of
the upper level's population, the ratio it approaches as the levels fill. The caption of Figure 23.7 says that the
lower level approaches a population 100 times smaller, and the long description says the same. The script now
checks at every time step that the ratio stays at or below 0.010.

**PC-323** — Change. The long description of Figure 24.5 now opens "Two computed panels, at 3.00 T in a frame turning
at the δ = 0 frequency."

**PC-324** — No change. The caption, which is read with the figure, states that the rotational sum carries no
nuclear-spin weights; the alt text stays one short sentence, as the accessibility rules ask.

**PC-325** — Change. "What percentage of the entropy calculated in this example comes from melting?" The answer stays
23.5%.

**PC-326** (should-fix) — No change. Example 23.2 and its Your turn already state openly that yield and lifetime
come from different laboratories, and the next subsection explains why dissolved oxygen matters. A matched pair from
one study would need new source checks and would change P23.10's answers without a better lesson.

**PC-327** — Change. The label of the dashed segment in Fig. 4.8(a) is now "Debye extrapolation", in slate (10.5:1 on the
gold fill; the blue label had 4.02:1), and the long description says that C_p/T rises there as T squared, from the
Debye T³ law. The dashed blue curve stays.

**PC-328** — Change. The long description of Fig. 7.10 now names the CaCl₂ point as "0.05 mol/kg of CaCl₂ (ionic
strength 0.15 mol/kg)" and the last squares as "at 0.1 mol/kg (ionic strength 0.3 mol/kg)", so nobody reads the
molality as an ionic strength on an axis of $\sqrt{I}$. To stay within 150 words, the description now writes "mol/kg"
for "mol per kilogram" and drops three small words.

**PC-329** (should-fix) — Change. The two sentences that sent readers to "the data table in the details" are gone
from the long descriptions of Figures 10.7 and 10.9, which also reach the PDF; the HTML disclosure announces the
table itself.

**PC-330** — Change. The long description of Figure 11.5 now ends "The two fitted lines cross near the points close to the origin and
diverge toward the point at the lowest concentration." (shorter as well, so the description stays within 150 words).

**PC-331** — No change. The molar mass of helium is general-chemistry knowledge that every chapter's problems assume;
the item gives what is not standard, the diameter.

**PC-332** — Change. The P25.21 solution now says that the remaining 0.4% for carbon dioxide can come both from
comparing an ideal gas with the real gas and from the harmonic model of its vibrations.

**PC-333** — No change. The solution of C26.3(b) already says that the shortfall is a weakness of the simple model, not
of the statistical route, and its comparison uses the measured residual entropy and its uncertainty, which is the
distinction the challenge asks for.

**PC-334** — Change, but not in a chapter file. Keeping the "Answer:" line with the line before it is a rule for the
style file and the final layout check, which are handled for the whole book.

**PC-335** — Change (pass 10). Every isotope in the chapters is now one `\isotope{A}{X}`: 260 sites in Chapters 10,
12, 15, 16 and 22–27 (the scan finds none elsewhere), among them H³⁵Cl, ¹²C¹⁶O and the nuclide column of Table 24.1.
The print looks as before; in both editions the mass number is now a prescript of its own atom in the MathML, so a
screen reader no longer hears "H to the 35, Cl". The 217 term symbols of Chapters 17 and 18 are left alone.

**PC-336** — No change. The Your turn mirrors the worked example, which cools ice and water below the melting point,
and asks only how the two chemical-potential lines move; the section treats continued lines and metastable phases
explicitly.

**PC-337** — Change. The Your turn of Example 24.1 now asks for the frequency "in the 1.41 T benchtop magnet".

**PC-338** — Change. The Your turn now reads "Add translation, rotation, and the 0.068R of the two stretches," so
the number belongs to the stretches alone.

**PC-339** — Change. "A household refrigerator runs not a Carnot cycle but a vapor-compression cycle, in which a
refrigerant circulates in a closed loop; the reversed Carnot cycle sets the limit on its performance." The COP limits
are unchanged.

**PC-340** — Change. "A gas far from its critical point gains density only in proportion to its pressure" →
"the density of an ideal gas rises only in proportion to its pressure".

**PC-341** (should-fix) — No change. The paragraph estimates an order of magnitude, a factor of 1.08 against the
4 × 10⁴ of the ammonia synthesis, and the condition is implicit in a dilute solution; spelling it out would add a
hedge without changing the comparison.

**PC-342** — Change. The electrolyzer now needs at least E° = 1.229 V per cell "with every species in its standard
state at 298.15 K", in a sentence of its own.

**PC-343** — No change. The text compares each radius with the molecular size and says why the stick form, which
assumes a sphere much larger than its neighbors, suits water poorly; reading the slip radius as the better fit for a
solute of solvent size is the standard one. Both radii stay, as the Section 12.2 editor chose in version 1.

**PC-344** — No change. The section itself says, a few lines later, that percent ionic character is a convenient
measure rather than a physical fraction; the opening sentence leads into that.

**PC-345** — Change. Δν is now "the separation Δν of the two lines without exchange, in hertz", so it is read off the
resolved lines and not off lines that have already moved together.

**PC-346** — Change, in the three places named. The section opening now describes the isotope exchange as one "in
which the bonds broken and the bonds formed share one potential-energy curve"; the subsection says "one H–H and one D–D
bond give way to two H–D bonds" while all three molecules have the same potential-energy curve, "so the bonds broken
and the bonds formed are alike and their electronic energies cancel"; and the misconception's wrong idea is now that K
must be 1 "because the bonds it breaks and the bonds it forms are alike". The zero-point, mass and symmetry analysis is
unchanged.

**PC-347** (should-fix) — Change. The fsolve sentence now says that such routines "can converge outside the allowed
region even from a starting guess inside it, so their result counts only if every amount is nonnegative". The nested
bisection stays.

**PC-348** — No change. The paragraph already treats each gas J with its own volume and its own q_T/N, which is the
count with one q^N/N! per species, and C26.2 writes the two factorials out.

**PC-349** — Change. The caption of Fig. 7.3 now opens with what the data show: "The measured total vapor pressures of
benzene–toluene solutions lie within 3% of Raoult's law." The rest of the caption (computed partial pressures,
measured totals as circles) is unchanged. The alt text, which said the measured totals "lie on" the line, now says
they "lie close to the sum".

**PC-350** — Change. The alt text and long description of Figure 22.2 now call the band the measured band shape,
scaled to this solution. The caption already said so. The Figure 23.1 part goes to the Chapter 23 edit.

**PC-351** (should-fix) — Change. The opener now reads "glows green, on average 2.9 ns later", as the lead of 23.2
does. Section 23.2 already identifies the delay with the lifetime τ, which is correct for an exponential decay.

**PC-352** — Change. The Key idea of Section 7.3 now reads "In a dilute solution, a solute lowers the solvent's
chemical potential in proportion to the mole fraction of dissolved particles; the freezing point falls, the boiling
point rises, and an osmotic pressure appears." The mole fraction carries both of your points, particles counted
relative to the solvent, in 33 words. The chapter summary follows.

**PC-353** — Change. The sentence on collisions now says that they cut the wave train short by interrupting its phase
or by ending the life of the level early.

**PC-354** — Change. The misconception box now reads "Equivalent nuclei that also couple equally to every other
nucleus, such as the three protons of a methyl group, do not show their coupling to one another"; the box precedes
the definition of magnetic equivalence, and 1,1-difluoroethene is the counterexample treated there.

**PC-355** — No change. The 90° pulse of the text lasts 11.7 µs and so excites a band tens of kilohertz wide, far
wider than a proton spectrum (a few kilohertz at 400 MHz); "every proton" is right for the pulses the book
describes.

**PC-356** — Change. The glucose and sucrose rows read "Osmotic virial coefficient B (molality basis, fit up to
b = … mol/kg)" and print B with its unit.

**PC-357** — Change. The rows read "Debye–Hückel slope for log₁₀ γ± (molality scale, water, 25 °C)" with its unit
(kg mol⁻¹)^1/2, and "Osmotic Debye–Hückel slope A_φ by temperature (liquid water, …)".

**PC-358** — No change in this pass: Section 8.3 already says "The IAPWS correlation gives pK_w = …" (Chapter 8 lead).

**PC-359** — Change. The row reads "Liquid-water amount density (310.15 K, 1 bar)" and prints the amount density; no
mass density is added, since the registry holds none.

**PC-360** — Change. Water's two rows read "Computed harmonic wavenumbers (unscaled, by method)" and "Measured
fundamental and harmonic wavenumbers (gas)"; the other cards' measured series say "wavenumbers" too.

**PC-361** — Change. The ozone rows read "Absorption cross section at the 253.7 nm mercury line (298 and 220 K)"
and "Primary quantum yield of O(¹D) by wavelength range". Example 23.3's wording stays: the IUPAC value is an
evaluation of measurements.

**PC-362** — Change. The data file of Figure 26.5 now holds the measured point it plots: a row at 298.55 K with the
mean ln K of the three measurements and the lowest and highest of them, next to the computed terms.

**PC-363** — No change in this pass: `\tagpdfsetup{float/here}` is already in `opchem-print.sty` (infrastructure).

**PC-364** (suggestion) — Change. The end of the C10.13(c) solution now gives the numbers: the largest disagreement,
8.4%, is 0.035 in log₁₀ K_c, "well within the reliability that the evaluations state for the four limits at 298 K,
±0.1 to ±0.3 in log₁₀ k". The script reads the four reliabilities from the registry entries of the IUPAC limits.

**PC-365** — Change. P14.10 now begins "Decide whether each of the following functions can be the wavefunction of an
electron on the whole line −∞ < x < ∞"; the beam and the solution's "which describes the beam better" are gone.
The answers stay.

**PC-366** — Change. The answer to P16.16(a) now writes l²/[l(l + 1)], so the denominator cannot be read as
(l²/l)(l + 1).

**PC-367** (suggestion) — No change. The P18.9(b) solution already says that the quantum defect of 3d is "nearly
zero", and the effective charge of lithium's 3d electron is 1.00.

**PC-368** — Change. The interpretation is now hedged: the sugars depress the freezing point more than the
dilute-solution result "probably because each sugar molecule binds several water molecules", and in the misconception
box the small excess of sucrose "is usually attributed to the water binding described above".

**PC-369** (should-fix) — Change. The mercury paragraph now says that "nearly every atom that reaches it in the
discharge eventually emits a photon at this wavelength, and the smaller rate only delays it", and "slow per excited
atom" is gone (PC-612).

**PC-370** (suggestion) — Change, with PC-322. The ratio is now described as a limit, and the caption of Figure
23.7 no longer repeats which curve is which: the symbols N₂/N and N₁/N moved into the first statement of the key.

**PC-371** — No change. The solution states the standard Fenske result: total reflux gives the minimum number of
plates, and a column that draws off product needs more. The case in which the whole-stage count happens to stay at
eight is too fine for this challenge.

**PC-372** (should-fix) — Change. The C8.2(a) solution starts from f_B/(1.01325 bar), "or p_B/(1.01325 bar) for an
ideal gas"; the algebra is unchanged.

**PC-373** — Change. Panel (a) of Figure 11.2 now has ticks from 1.0 to 3.0 B–C bond lengths on both axes, and the
axis labels name that unit, so P11.5(b) can be answered from the figure (the activated complex at 1.3 bond lengths,
the 5% stretch). Panel (b) stays without ticks. The long description gives the axis ranges.

**PC-374** (should-fix) — Change. P10.5 now starts "A rigid vessel held at 298 K is filled …", the conditions under
which $\mathrm{d}p/\mathrm{d}t=-RTv$ holds, as the text states them.

**PC-375** (suggestion) — Change. The P18.15 solution now displays the Slater determinant, with rows 1sα(1),
2sα(1) and 1sα(2), 2sα(2), before expanding it.

**PC-376** (should-fix) — Change. The C23.7(d) solution defines N = N₀ + N₁ as the number of ions per unit volume,
and the pump rate k₁₀N/2 is now said to reach "the onset of inversion" rather than "the threshold"; when lasing
starts, gain exceeding losses, is now stated in the text (PC-190).

**PC-377, PC-707** — Change (pass 11, D26). Inline fractions whose denominator has more than one factor are grouped,
E_a/(RT), h/(2π), γB₀/(2π), 1/(πT₂): 802 sites from the scan, 62 more inside exponents such as e^(−E/(RT)), which the
scan does not enter, and the 40 sites it marks for a decision, all of them quotients by their context (1/(2πτ),
1/(2x_e), 3/(4π), (2/(5N))^½). No factor moved across a fraction bar; 23 sites whose denominator is one factor
(1/ν̃, 1/√2, a/|z|) are unchanged.

**PC-378** — No change. The temperature-independent rotational factor of P26.17(a) is the high-temperature ratio of
B̃ values that the item tells students to use; the difference from the full sums is below the printed precision.

**PC-379** — Change. The 11.3 Key idea now reads "Intermediate concentrations can oscillate while the overall
reaction runs downhill in Gibbs energy, when an autocatalytic step and a delayed negative feedback act far from
equilibrium." It no longer speaks of a falling Gibbs energy of the mixture, which the open flow reactor of the same
section does not have. The chapter summary follows.

**PC-380** — Change. The caveat in the C4.6 solution is replaced by the reporting basis, which the Form EIA-923
instructions state (p. 11: fuel heat as the gross or higher heating value): "The comparison is consistent, because the
fleet's fuel heat is the higher heating value, which includes the condensation of the water formed, as ΔcH° with liquid
water does." The basis and its source are in the registry; the book itself cites nothing.

**PC-381** — Change. C13.10(b) now asks which of the three wavelengths exceeds the C–C bond length, and why; the key
ends on that: only cold helium does, because λ ∝ (MT)^(−1/2).

**PC-382** — Change. The wavenumber axis of Figure 22.9 now runs to 3000 cm⁻¹, so the HCl band of P22.30 lies on the
graph; the CSV and the long description follow. The absorption-strength objection: no change, because the argument
is that little radiation is available at these wavenumbers.

**PC-383** — No change. The value the item asks for is printed in the caption of Fig. 6.3 ("a strip below
10 MPa") and in the text, so the student finds it from the item's own pointer.

**PC-384** — No change. The solution computes the slope and intercept of the line, which is what the drawing yields;
a plot in the solutions would add length for little gain.

**PC-385** — Change. The solution of C3.4(c) now ends "the hydrogenation route avoids that error because it uses
tabulated enthalpies only." The numerical comparison is unchanged.

**PC-386** (should-fix) — Change. The C5.1(b) solution now reads "Both reactions have positive ΔrH°, from the
formation enthalpies of the oxides, and positive ΔrS°, because three moles of gas form". The closing judgment stays:
at 1500 K the aluminum reduction is still 472.0 kJ/mol short, a margin no plausible heat-capacity or melting
correction closes.

**PC-387** — Change. The solution of C12.1(c) now includes helium: the measured $\rho D/\eta$ is 1.31 for argon and
1.36 for nitrogen, and "the 1.48 of helium is for the lighter ³He diffusing in ⁴He, which raises it." The
conclusion is unchanged.

**PC-388** — Change. C14.7(a) and its solution now say "every nonzero combination".

**PC-389** — Change. Section 25.2 now calls the Boltzmann ratio "the population ratio in Eq. 22.3", because line
strengths also depend on the transition strength.

**PC-390** — Change. The C25.3(b) solution says that 1.62% is the first-order estimate and adds the direct value,
1.64%, which the script computes.

**PC-391** — Change. A nonzero temperature change shows that a throttled gas is not ideal but does not measure how far
it departs, and the change vanishes at the inversion temperature. The sentence now reads "Accordingly, any temperature
change of a throttled gas is a sign of its departure from ideal behavior." The clause in Section 5.2 that the item also
names is handled in the Chapter 5 edit.

**PC-392** — Change. "Any engine working between a hot and a cold reservoir"; C4.7 treats the finite bodies.

**PC-393** — Change. The Key idea of 17.2 and the sentence after Eq. 17.12 now say that the size grows "roughly as
n²". The chapter summary, generated from the Key idea, follows. The next sentences of the text give the l
dependence.

**PC-394** (suggestion) — No change. A ratio of intensities measured on the same sample with the same lamp and
instrument is implied in any such measurement, and C23.4 shows explicitly that the absorption rate cancels.

**PC-395** (suggestion) — Change. The P5.22 solution keeps the sign argument and replaces the inference from the sizes
of B with the number the book has: 300 K lies below the Boyle temperatures of nitrogen and carbon dioxide, "for
nitrogen only slightly, since its Boyle temperature is 326 K (Section 1.3)". The claim about carbon dioxide is gone.

**PC-396** (should-fix) — Change. The P5.23 solution now ends "…differs from its standard state in chemical potential
by only 0.45 J/mol, negligible at the precision of most calculations; the standard state remains the hypothetical
ideal gas."

**PC-397** (should-fix) — Change. P8.21(b) starts "from 1 mol of pure water vapor, with the total pressure held at
1 bar", which is what the solution assumes. With K given to three figures (PC-031), its small-x answer is now
9.6 × 10⁻⁵.

**PC-398** — Change. P9.9 now names the copper ion: "as the ion listed in the table (for copper, Cu²⁺)".

**PC-399** — Change. The Your turn answer of Example 13.3 now gives the comparison it asks for: 16.3 J K⁻¹ mol⁻¹, about
2% above the measured value.

**PC-400** — Change. The answer to the Your turn of Example 21.3 now shows the subtraction: after the reduction of
Γ₃N, "removing the translations (A₁ + E) and the rotations (A₂ + E) leaves 2A₁ + 2E". The species come from the
section's script, as before.

**PC-401** — Change. The answer of the HF Your turn now includes q_T = 8.7 × 10^28 for one liter.

**PC-402** — Change. The In practice box now says that the tunneling current depends on how many surface electrons
are found under the tip, so the image shows ripples that follow the shape of the fence. The column break is a matter
of float placement in the final layout, not of the text.

**PC-403, PC-195** — Change. The Chapter 25 lead had already brought the quotation in Section 25.4 in line with the
new sentence of Section 2.3. The two paraphrases of the old sentence in Sections 13.2 and 13.3 now read "take up more
energy per kelvin as the temperature rises", the Section 2.3 wording.

**PC-404** (suggestion) — No change. For two atoms with no other modes, the pair separates after about one
vibrational period; that is the standard picture, and it matches the text of Section 10.5.

**PC-405** — No change. The section states the $1/p$ scaling as the model's result, and the table note uses it; for
argon at 10 bar the compression factor is about 0.994, so the scaling is well within the purpose of the problem.

**PC-406** — Change. The where-clause of Eq. 13.17 now says that λ is the wavelength in vacuum, and the P13.2(b) key
adds that the sodium wavelength is measured in air and that the difference of about 0.03% does not show at three
figures. The P13.12 and P13.17(b) answers are unchanged, because the air–vacuum difference does not show at their precision.

**PC-407** — Change. P14.21 now asks about "every real, acceptable wavefunction", the book's term, whose four
conditions (Section 14.2) exclude the pathological cases.

**PC-408** — Change. The P15.13(c) solution now ends "… because its activation energy is small; together with the
large isotope effect of Section 15.2, this is read as a sign of tunneling." The factors 1.12 and 1.89 are unchanged.

**PC-409** — No change. The answer to P16.11 already restricts the argument to vectors that are not zero, and the text
states that parallel vectors give the zero vector.

**PC-410** — No change. The answer says "about" for a rough comparison of sizes, and no error is involved.

**PC-411** — Change. The P19.2 key now ends "An energy of this size is thermal energy, and both numbers describe the
same bond." The overgeneralization about other bonds is gone.

**PC-412** — Change. hc is now written as hc = 1.2398 × 10⁻⁴ eV cm and hc = 1239.8 eV nm in the C19.7 prompt and in
the P19.17 and C19.7 keys ("hc/e" had the unit V cm); the keys and results are unchanged.

**PC-413** — Change. The P20.18 solution (P20.16 in version 1) now says that such energies are useful only as
differences between energies computed with the same method and basis, for different molecules or structures.

**PC-414** — Change. The P20.23(b) solution (P20.21(b) in version 1) now says that the bond-length errors shrink as
the basis grows, that the B3LYP angle error does too, and that the MP2 angle error grows.

**PC-415** — No change. The explanation in the text and the solution is hedged ("probably", "likely") and rests on
numbers the section gives: MP2 lies 14.5 kJ/mol above CCSD(T) in the same basis, and CCSD(T)/cc-pVTZ falls short of
experiment.

**PC-416** — No change. The drawing is the student's work; the solution walks through each operation in words, which
also serves readers who use a screen reader, and a solution figure would add an image to describe for little gain.

**PC-417** — Change. P22.3(c) now asks which population ratio increases by the larger factor; the key and its answer
line follow.

**PC-418** — Change. The key of P22.7 now says that SO₂ and formaldehyde have three unequal moments of inertia, and
therefore are asymmetric rotors.

**PC-419** — No change. The key's physics (one potential, B̃ differs through the mass) is right, the note under Table
22.4 says that the H³⁷Cl lines are scaled, and isotope-dependent averaging lies below the printed figures.

**PC-420** — Change. Section 22.2 and the note under Table 22.2 now say that N₂ has no pure rotational absorption
(microwave) spectrum and that its constant comes from its rotational Raman spectrum (Section 22.4); the key of P22.24
now says that Raman scattering gives the pure rotational spectrum of H₂, CO₂, and N₂. The gross selection rule of Section 22.2 now names the pure rotational absorption spectrum.

**PC-421** — Change. P22.25 and its key now say "about twice as many lines".

**PC-422** (should-fix) — No change. "Stronger" is the expected answer for comparable bands. For a complex with a
center of inversion, only vibronic coupling lends intensity; a static distortion that removes the center makes the
complex no longer octahedral.

**PC-423** (suggestion) — No change. The P23.8 solution applies the section's own reading of the Stokes shift, as
vibrational energy handed to the solvent, and the comparison of the two shifts is what the item asks.

**PC-424** (should-fix) — Change. The Answer line of P23.12 now repeats the body's hedge: "which suggests that most
of the tryptophans are shielded from the solvent".

**PC-425** — Change. The solution of P26.11(a) now adds "A number of arrangements that is not a whole number is an
effective one: the molecules did not freeze independently into equally likely orientations.", and the answer reads "1.7 effective arrangements per
molecule". Parts (b) and (c) are unchanged.

**PC-426** (should-fix) — Change. P27.11(b) now says "the square root of the reduced-mass ratio, 1.362".

**PC-427** — No change. The question compares the spread of frequencies across the head (about 600 ppm) with the
water–fat separation (3.4 ppm), and for that comparison "position dominates" is right; the 1 mm water–fat
displacement is a refinement of MRI beyond the section's scope.

**PC-428** — Change, in the final layout check after the rebuild: a box tail of one line at the top of a column or
page is reworded only where it persists, since every rebuild moves the breaks.

**PC-429** — Change. The chapter opener now says that quantum mechanics "accounts for the energies of the photons that
atoms emit, such as" the two sodium lines, without the claim "to as many digits as they can be measured". The half of
the item on Section 13.3 is the Chapter 13 group's.

**PC-430** — Change. The opener now closes "All three follow from how walls, barriers, and restoring forces shape a
wavefunction."

**PC-431** — Change, as for OS [136].

**PC-432** — Change. The link target of a numbered box now sits at its title, so links land on the title line.

**PC-433** (should-fix) — Change. The Key idea of 8.2 and its lead now say that a change of amounts or of pressure
"can move" Q away from K; the chapter summary follows.

**PC-434** (should-fix) — Change. The Key idea of Section 10.3 now ends "in a chain of first-order steps, a much
slower step sets the pace", the limit the body and C10.8 establish.

**PC-435** — Change. P7.12 now states the model its answer uses: each small amount of oxygen is taken from a large
amount of air into pure oxygen at the same temperature and pressure. The answer is unchanged.

**PC-436** — Change, combined with PC-635. The 11.1 Key idea now reads "In collision theory a bimolecular gas
reaction needs an energetic, well-oriented collision; in transition-state theory the Gibbs energy of activation fixes
the rate constant." It is scoped to the reactions the section treats, so unimolecular steps and reactions in solution
are not covered by a claim that does not fit them. The chapter summary follows.

**PC-437** — No change. The sentence states the smallest energy the π electrons can absorb, which is correct, and in
the box model this transition is allowed. A pointer to Chapter 22 is the distant forward reference the book avoids.

**PC-438** — Change. P21.16 (now P21.18) now asks "which component of the light's electric field does" drive each
allowed excitation. The solution's "allowed with the field along x" remains true as a statement of that component.

**PC-439** (should-fix) — No change. The text says that the share of a line is set by its Franck–Condon factor,
the standard statement of the principle. The wavenumber factor varies by under 20 percent across the iodine band and
changes no statement or answer in 23.1.

**PC-440** — Change. The Key idea of 25.2 and its restatement in the introduction now add "with energies measured
from the lowest level." The chapter summary follows from the Key idea.

**PC-441** — Change. The caption of Fig. 7.7 now says that the diamond marks the azeotrope "interpolated between the
bracketing measured points"; the data file already marked it so.

**PC-442** — Change. "Compiled independently" is gone; the sentence keeps "the spread between two compilations".

**PC-443** — No change. The FIRAS monopole spectrum is the published measured spectrum, reported as a reference
curve plus the measured residuals, and the departures the text quotes are those residuals, so "measured by FIRAS" is
accurate at the level of the text.

**PC-444** — No change. One fitted Θ_E that reproduces ten rows over a 3.5-fold rise in heat capacity is a test of the
model's form, and Example 13.3 already states that the room-temperature row was used in the fit. The book calls
evaluated tabulations "measured" throughout (D34).

**PC-445** — No change in this pass. The Chapter 22 lead already wrote "Starting from the equilibrium bond length of
carbon monoxide" at the opening of Section 22.2.

**PC-446** — No change. The next sentence already says that the principle bounds the Born–Oppenheimer energy and that
the measured value stands in for it only within a few meV.

**PC-447** — No change. The comparison is still between two routes to D₀, extrapolating the low levels against the
evaluated limit, which is the lesson; where the tabulated value came from does not change it.

**PC-448** — No change. The caption of Fig. 2.7 already says "computed from polynomials fitted to tabulated data",
which is accurate; the sentence linking the shared source to Part V belongs to the caption of Fig. 25.9 (Chapter 25).

**PC-449** (suggestion) — Change. "Before you start" now ends its sentence at "provides for each a physical case" and
lists the tools in the next one: "The tools are powers of ten and unit checks, …".

**PC-450** (suggestion) — No change. The sentence listing the base units reads clearly, and long sentences are allowed
by the style guide.

**PC-451** (suggestion) — No change. The conversion inside the sentence on the kilogram and the Planck constant is
clear as written.

**PC-452** (suggestion) — No change. The sentence in the 0.3 misconception box about 0.02% and the height over which
air pressure falls by that much reads clearly.

**PC-453** (suggestion) — No change. "Read backward" and "sits on" are defined by the sentences before them and used
the same way throughout the paragraph.

**PC-454** — No change. The two laws are stated in parallel and read clearly in one sentence.

**PC-455** — Change. Figure 1.2 caption: "Points are molar volumes of nitrogen at …".

**PC-456** — No change. The sentence is clear as it stands.

**PC-457** — No change. The assumption sentence of Derivation 2.3 parses as written ("We assume a system … and a molar
heat capacity …"), and its length serves the list of assumptions it carries.

**PC-458** — No change. Both uses of "it" in the caption of Fig. 2.9(b) have one antecedent, the fixed amount of gas
introduced in (a).

**PC-459** — No change. The Math note on the cyclic rule reads clearly, and the nonzero-denominator conditions are edge
cases a short note need not carry; at the inversion temperature the form used in the text still has the finite
denominator $1/C_p$.

**PC-460** — Change. The sentence is split in two, one per end state: "…the enthalpy change is 43.99 kJ/mol. When it
evaporates at the same temperature into the hypothetical ideal gas at 1 bar, the enthalpy change is the standard
enthalpy of vaporization, Δ_vapH° = 44.00 kJ/mol." Both values stay.

**PC-461** — No change. The "because" clause gives the reason the transition enthalpy enters, namely that the route
from T₁ to T₂ passes through the transition, which is what a student needs to know to apply the rule.

**PC-462** — No change. `formatting.md` §3 asks for the prerequisites as a list of section references, which this is;
three prose sentences would add words without making it easier to scan.

**PC-463** — No change. The semicolons separate the three columns, and "summed exactly from Eq. 4.1" closes the clause
about the last column, which it describes.

**PC-464** — Change. The step is now three sentences, each naming its rule: taking the reciprocal of each side, with
1/x^a = (1/x)^a; the two expressions for T_cold/T_hot are equal; raising both sides to the power C_V,m/R by the
rule (x^a)^b = x^{ab}.

**PC-465** (suggestion) — Change. The 60-word sentence on the pressure slopes is split: "…so G_m rises at 2.48 kJ/mol
per bar. This rate holds only for a rise small compared with 1 bar, because the gas volume, and with it the slope,
falls as the pressure grows."

**PC-466** (suggestion) — Change. The product-rule sentence in the misconception box of 5.3 is now two sentences: the
rule itself, then "Warming by one kelvin adds S_m through the first factor and T(∂S_m/∂T)_p = C_p,m through the
second (Section 4.2); together they add 222.4 J/mol."

**PC-467** — Change. "Measured from liquid water at …" is now "with liquid water at … as the zero" in the captions
of Figs. 6.4–6.6 and in their three long descriptions.

**PC-468** — Change. The Math note now defines the crossing point (x₀, y₀), writes the two line equations in their
own sentence, and continues "Subtracting the second from the first gives …".

**PC-469** — Change. The dangling participle is gone: "Dividing the first by the second cancels dr, 4π, and one r,
so dA_s/dV = 2/r. Hence dA_s = (2/r) dV, …".

**PC-470** — Change. The Math note on $\ln(1-x)$ is split where you proposed: the chain-rule sentence ends after its
parenthesis, and a new sentence says "At $x=0$, this slope is $-1$, so the tangent is the line $y=-x$".

**PC-471** — Change. The lever-rule Math note no longer writes the same expression twice in one sentence: "Expanding
the left side as … turns the balance into … . Subtracting … from both sides, then factoring out each amount, gives"
the lever rule.

**PC-472** (suggestion) — No change. The vaporization sentence is long but reads clearly.

**PC-473** (suggestion) — No change. The Figure 8.2 caption is complete and correct; splitting it is a matter of
taste.

**PC-474** (suggestion) — No change. The sentence naming the two reforming reactions reads correctly.

**PC-475** — Change. The reference-electrode sentence is split in two, with the temperature first.

**PC-476** — Change. The sentence is split into three, as the review proposed: the exponential rule with its consequence,
the factor 49 for z = 1, and the 4% per millivolt. The values are unchanged.

**PC-477** — Change. The Method of Example 9.2 now says that the left half-reaction is "run backward as the
oxidation Cu⁺(aq) → Cu²⁺(aq) + e⁻, so that z = 1".

**PC-478** (suggestion) — Change. The Math note sentence is split into three: the integral of 1/x, then "Here x
stands for [A], so the left side gives ln[A] − ln[A]₀", then "A difference of logarithms is the logarithm of a
quotient, so this is ln([A]/[A]₀)".

**PC-479** (suggestion) — Change, with PC-852. The radioactive-decay sentence is split: "The number of nuclei that
decay per second, −dN/dt, is the activity of the sample. Because every nucleus has the same chance to decay, the
activity is proportional to the number N present, −dN/dt = kN. The same integration gives N = N₀e^−kt, with N₀ the number at t = 0 and the half-life ln 2/k."

**PC-480** (suggestion) — Change. The caption of Figure 10.4 now reads "…computed from the measured rate constant with
Eq. 10.9; circles every 30 s for 300 s. Over this time the ozone falls about 6.2-fold, which is about 2.6
successive half-lives, each twice as long as the one before."

**PC-481** — No change. The gloss "N_F/V fluorine atoms in each unit of volume" deliberately restates in plain words
the number density defined one line earlier; it is clear as written.

**PC-482** — Change. The 50-word sentence of the 11.3 misconception box is now three sentences: the ratio Q/K equals
v_r/v_f; inserted into Δ_rG = RT ln(Q/K), it gives Δ_rG = RT ln(v_r/v_f); a step with more species on either side gives
the same result.

**PC-483** — No change. The second sentence of the Figure 11.7 caption lists the model, the parameter, the step and
the start, which is the job of a caption's detail sentence, and it reads cleanly at about 30 words.

**PC-484** — No change. The sentence is correct, and the parenthesis carries the distinction between the momentum flux
and the force that a reader needs at that point. The text defines the drag per unit area as the momentum flux, so the
Key idea is consistent with it.

**PC-485** — No change. Read in place, the subject of "without changing" is the profile, and the meaning (the
concentration stays the same) is clear; the next sentence and P12.9 restate it.

**PC-486** — Change. The sentence is split as proposed: tables list the constant-pressure molar heat capacity
C_p,m, while a model of vibrating atoms gives the constant-volume value C_V,m; for a solid, the two differ by a few
percent near room temperature and by more near the melting point, and we set that difference aside.

**PC-487** — Change. The chain-rule sentence of Derivation 13.1 is split into three, as proposed.

**PC-488** — Change. The sentence is split in two: 1.82 eV is the threshold that Millikan obtained for his own sodium surface
in 1916, after correcting for the contact potential; it is not a tabulated work function, which depends on how the
surface is prepared. "Freshly cut" stays; the hours after shaving add nothing for students.

**PC-489** — Change. The sentence now reads "multiplying two complex numbers multiplies their moduli, as the Quick
example showed, and adds their angles; dividing divides the moduli and subtracts the angles."

**PC-490** — Change. The sentence on everyday springs is now three: "Like the nitrogen molecule in a flask of Section
15.1, an everyday spring has steps far too small to notice. For a block of 100 g on a spring with
$k_\mathrm{f}=10.0\ \mathrm{N\,m^{-1}}$, one step is $h\nu=1.05\times10^{-33}$ J. Only the light atoms and stiff bonds of
a molecule make the steps matter."

**PC-491** — Change. P16.10 now reads "In a set of axes tilted relative to the molecule"; the rest of the sentence
stays.

**PC-492** — Change. The long sentence before Eq. 16.3 is split after the reference to Section 14.2: "An acceptable
wavefunction is continuous, with a continuous slope (Section 14.2). On the ring this is a condition on ψ itself, …".
Nothing is added.

**PC-493** — Change, through the OS [104] rewrite: the linear-approximation chain is gone.

**PC-494** — Change. "… is a constant times z e^(−Zr/2a₀). Chemists call this orbital 2p_z; its two lobes lie along
the z axis."

**PC-495** — Change, with OS [105]: the orientation and motion are one sentence, and the force,
−dE/dz = μ_z dB/dz, another.

**PC-496** (suggestion) — Change. The sentence is now two: "For two p electrons, the vector model alone gives six
terms, ¹S, ³S, ¹P, ³P, ¹D, and ³D, with 36 states in all. That is as many states as there would be ways to place two
electrons if they could be told apart and could share a spin–orbital."

**PC-497** — Change. The Math note now states the determinant condition in one sentence and the check, "If c = ka
and d = kb, for example, then ad − bc = akb − bka = 0", in the next.

**PC-498** — Change. The second sentence of the Figure 20.7 caption is split into three: the measurement, the four
curves with their line styles, and the note on CCSD.

**PC-499, OS [126], PC-350** — No change in this pass. The Chapter 20 lead rewrote the β-carotene sentence, the
Chapter 22 lead fixed the alt text of Figure 22.2, and the Chapter 23 lead gave Figure 23.1 its back-reference to
Figure 22.2, dropped "at room temperature", and set the ε scale at the maximum, 451.0 nm, through `\val`.

**PC-500** — Change. "A dihedral plane, σd, also contains the principal axis and bisects the angle between two of the
twofold axes perpendicular to it, as the planes of the two CH₂ groups of allene do (Example 21.1)." One sentence, as
before, without "runs between".

**PC-501** — No change. The sentence follows the point through the two steps in order, as a process is told in this
book; split into three, it becomes a chain of short sentences.

**PC-502** — Change. The four rules are now two sentences: "A rotation Cₙ with n ≥ 2 turns every vector except those
along its axis, and a reflection reverses the part of a vector perpendicular to the plane. An inversion reverses every
vector, and an improper rotation Sₙ with n ≥ 3 reverses the part along its axis and turns the rest." This also
removes the misreadable "except one along its axis".

**PC-503** — Change. The unit-circle check now completes the step: "Since (x, y) is x(1, 0) + y(0, 1), it moves to x
times the first image plus y times the second."

**PC-504** — Change. The Math note on odd and even products is now three sentences, as proposed.

**PC-505** — Change. The lifetime sentence is now two sentences: τ is the time for the population; the amplitude falls
to 1/e in twice that time, so a width written with the amplitude's decay time has π in place of 2π.

**PC-506** — Change. The dipole sentence is now three: the rise (by 5.4%, from 1.1085 D to 1.1685 D), the comparison
with the value at rₑ, and the probable cause.

**PC-507** — Change. P22.28 now gives the model with its fixed force constant in one sentence and the masses and the
task in the next.

**PC-508** (suggestion) — Change. The last sentence of the misconception box in 23.2 is now two sentences, one for
heavy atoms, which probably speed both crossings, and one for dissolved oxygen, which removes triplets before they emit.

**PC-509** (suggestion) — Change. The Stokes-shift step now has an unambiguous referent: "Emission starts from the
lowest level of S₁, and the Franck–Condon factors again favor an upper vibrational level of S₀ as its end."

**PC-510** — No change. The sentence states the recursion correctly, and its conditions (equivalent spin-½
neighbors, one J) are set in the paragraph above the Math note.

**PC-511** — No change. The preceding sentence sets the scale (Δν not much larger than J), and the sentence then
names the first-order spectrum where the term is defined.

**PC-512** — No change. The question is clear, and the solution answers it in the same order.

**PC-513** — Change. C24.7 now defines T₁,w and T₁,g and states the equal proton densities first, then asks (a) to
show the stated interval by setting a derivative to zero (the section reference stays), (b) for the interval and the largest difference, and (c)
to "compare this largest difference with the one at the interval of 500 ms used in the text".

**PC-514** — Change. The sentence is split in two at the power rule.

**PC-515** — No change. The first sentence of the caption of Figure 26.1 states the finding and the rest gives the
details needed to read the plot, the order the style guide asks for.

**PC-516** — Change. The note under Table 26.1 now gives its three model choices in three sentences: the symmetry
numbers, the doubly degenerate bend of CO₂ counted twice, and the CO₂ rotational constant of the lowest vibrational
level.

**PC-517** — Change. The sentence after Eq. 26.13 is split in two and no longer opens with "It": "The partition
function q counts the states of each molecule from its lowest level, so Eq. 26.13 gives the Gibbs energy measured from
the energy of that level, the molar internal energy at T = 0. That internal energy equals the enthalpy there, since
pV = nRT vanishes."

**PC-518** (suggestion) — Change. The sentence is split into three: the number of equivalent passes is the
reactants' symmetry numbers divided by that of the complex; each symmetry number counts indistinguishable
orientations; because they enter through the count of passes, the rotational factors leave them out.

**PC-519** (suggestion) — Change. The sentence is split as proposed: K‡ times N_Ac° is a pure number; writing it as
an exponential defines Δ‡G°; dividing by c° gives N_AK‡.

**PC-520** (suggestion) — Change. The sentence is split into three as proposed (symmetric stretch with the carbon at
rest and the harmonic ratio; the measured ratio and the larger anharmonic correction of C–H; the pair model's
near agreement).

**PC-521** — Change. The Hill-order sentence is now five short sentences, one rule each, and keeps the words "Hill
order".

**PC-522** — No change. The caption's comparisons are correct, and it already opens with its finding, as
`formatting.md` §8 asks; the proposed version would put a plain description first.

**PC-523** — No change. The introductory phrase in the logarithm step of the P2.20(a) solution is grammatical and
mirrors the wording of Derivation 2.3.

**PC-524** — No change. The sentence is readable: each value is followed by where it lies on the circle.

**PC-525** — Change, with PC-036. The C15.4(b) answer is rewritten: the growing solution increases by $\mathrm{e}^{\kappa
d}$ across a barrier of width $d$, a large factor when $d\gg1/\kappa$; in a wall without end it grows without limit,
so its coefficient must vanish, while a barrier of finite width keeps both.

**PC-526** (suggestion) — No change. The phrase about the two ways to write a conversion factor is followed at once by
the wrong choice and its leftover unit, which makes the point concrete.

**PC-527** — Change. The sentence after Eq. 3.1 now ends with the second value, and a new sentence follows: "This
much larger heat of condensation is why a scald from steam is far worse than one from boiling water."

**PC-528** — No change. The sentence is correct, and the next one (dividing by N_L! and (N − N_L)!) makes the criterion
concrete.

**PC-529** (suggestion) — Change. "Substituting q = ΔU or q = ΔH into Eq. 5.1 and multiplying both sides by −1, which
reverses the inequality, gives" the two inequalities.

**PC-530** — Change. "The ideal gas law, which knows nothing of condensation, would give …" → "Treating all the
carbon dioxide as an ideal gas gives …". The numbers are unchanged.

**PC-531** — No change. The variable held fixed is clear in context, and the Math note that follows spells out the
subscripts.

**PC-532** (suggestion) — Change. "At ξ = 0, the gas is pure dinitrogen tetroxide. Its mole fraction is 1, so its
logarithm vanishes, and G(0) = (1 mol) μ°(N₂O₄)."

**PC-533** (suggestion) — No change. A falling reactant concentration is the forward reaction, and the sentence is
correct as it stands.

**PC-534** — Change. With OS [019] the sentence now reads "The first term, with the second derivative of ψ, stands for
the kinetic energy, which depends on how sharply the wavefunction bends; the second, V(x)ψ, adds the potential
energy."

**PC-535** — Change. "Its general solution is the free particle's" → "The general solution of this equation is that
of the free particle".

**PC-536** — No change. The paragraph introduces the magnitudes; the sign convention follows explicitly a few lines
later, and Eq. 16.1 uses the square. Stating the sign first would put it before the student needs it.

**PC-537** — No change. "The zero of this energy is the electron far from the nucleus" is plain and correct, and the
misconception box uses the same reference state.

**PC-538** (suggestion) — Change. Eq. 18.1 is now introduced as "the expectation value of the Hamiltonian (Section
14.3), written as a quotient so that the function need not be normalized beforehand".

**PC-539** — No change. "Together with the repulsion …, this energy" names both parts, and the display that follows
removes any doubt.

**PC-540** — No change. The sentence is about the delocalized orbitals of a molecule, which are orthonormal, and the
next sentence says that the new orbitals are normalized and orthogonal like ψ₁ and ψ₂. A student cannot take them
here for overlapping atomic orbitals.

**PC-541** — Change. "Two special cases of Sₙ are already familiar."

**PC-542** — Change. The integration step now says "at the depth L, where the intensity has fallen to I".

**PC-543** (suggestion) — Change. The Math note now says that "the positive and negative parts of their product
cancel". The vibrational functions are real, so no complex conjugate is needed.

**PC-544** — Change. "With the proton's charge and mass, and ħ as the unit of angular momentum, the natural unit is
the nuclear magneton".

**PC-545** — No change. "They" follows "the populations," its nearest noun, and the two displayed sums make both
conditions explicit.

**PC-546** — No change. "Large" bath carries the second assumption of Derivation 25.1, which the paragraph applies by
name.

**PC-547** — Change. C3.5(b) now asks for Δ_cH "at 298.15 K".

**PC-548** — Change. C7.2(b) now names both approximations its answer uses: "Treating $V_\mathrm{B}$ and the molar
volume of pure ethanol as constant". The answer is unchanged.

**PC-549** — No change. The text rewrites Λ in terms of β before it differentiates, so 3/(2β) follows without
assigning β; comparing that result with Eq. 1.11 is the identification the paragraph claims, not a circle.

**PC-550** — Change. In Example 26.2 the sentence on the entropy of mixing of isotopes now ends after "by convention";
the claim that no chemical change alters it, which the isotope exchange of Section 26.3 contradicts, is gone.

**PC-551** — Change. Section 26.2 now adds S_E = R ln g₀ "when the excited electronic levels are out of thermal reach;
this is zero for the closed-shell molecules of this subsection."

**PC-552** — No change. Sources stay out of the chapters (style guide §10); the registry entry for P19.12 records the
database and the two basis sets.

**PC-553** (suggestion) — No change. Evaluated rate constants are averages of measurements, which the book calls
measured (with "evaluated" where it matters). The JPL source and its table are in the registry, and naming them in
the problem would break the book's no-citation rule.

**PC-554** — Change. The misconception box in Section 3.1 now says "At constant pressure, with expansion work only,
the reaction enthalpy fixes how much heat a reaction releases, not how quickly it releases it." Its opener also
changed, from "Many students" to "Some students", under the book's rule for these boxes.

**PC-555** — Change. The premise is now stated where it is introduced: "In an isolated system at equilibrium, every
microstate compatible with its energy, volume, and amount is equally probable." The misconception box builds on it and
needs no change; Section 25.1 states the same premise.

**PC-556** (should-fix) — Change. The misconception box of 5.1 now says that a negative ΔrG° "says that the change from
pure reactants to pure products, each in its standard state, can run, and it sets the most non-expansion work that
this change can deliver". Its kinetic lesson and both examples are unchanged; the passage just above the box already relates ΔrG° to
the reaction Gibbs energy of a real mixture.

**PC-557** — No change. Both bubbles are blown from the same solution at one temperature, so γ is fixed throughout
the box; stating it would add a hedge, not a condition the student lacks. (The box's opener changed under
NEW-ch06-1.)

**PC-558** — Change. The misconception box on ideal solutions no longer says that ideality "requires" similar size
and shape: an ideal solution "comes about not when the attractions vanish but rather when an A–B pair of neighbors is
held as strongly as the average of an A–A and a B–B pair, and when the molecules are similar in size and shape". The
thermodynamic criterion stays the equation of Section 7.2.

**PC-559** — Change. The misconception box now says that "no charge builds up as the cell runs and none is used up";
charge layers at the interfaces are not denied. Its opener also changed, from "Many people" to "Some students" (book
rule for these boxes).

**PC-560** (error) — No change. The box says what a printed half-life means for a drug whose elimination is first
order; the ethanol box and the zero-order subsection that follow show where that fails. The severity "error" is not
supported.

**PC-561** — Change. The misconception box now says "at any ordinary intensity" and ends "two photons do not pool their
energy on one electron except in intense laser pulses". The numbers are unchanged.

**PC-562** — Change. The pipe analogy stays for the traveling free electron. The hydrogen sentence now reads "The
stationary states of the electron in a hydrogen atom are not states of rest either; many, like the standing wave of
Figure 14.2, have no flow at all, yet their kinetic energy is not zero."

**PC-563** — Change. The misconception box of Section 17.1 now says "Its mean kinetic energy is positive" in place of
"Its kinetic energy is positive, as every kinetic energy is", which the zero-energy ring state of Section 16.1
contradicts.

**PC-564** — Change. The misconception box now says "The usual Lewis structure of O₂ draws its electrons in pairs",
which leaves room for odd-electron structures such as that of NO.

**PC-565** — Change. The misconception box in 20.4 now says "The measured bands compared here are fundamentals",
so overtones are not excluded from the measured bands in general.

**PC-566** (should-fix) — Change. "Only" contradicted Section 23.1, whose iodine band joins a singlet ground state
to a triplet. The box now says that the molecule "normally" reaches T₁ through intersystem crossing.

**PC-567** (suggestion) — Change. The box now ends "Amplification does not mean more energy than the pump supplies
but rather more photons in one beam, one direction, and one color."

**PC-568** (should-fix) — Change. The misconception box now says that the stiff vibrations across the pass enter K‡
through their partition functions in q‡ and through their zero-point energies in Δ‡E₀.

**PC-569** (should-fix) — Change. The text now says "The rate at which the relative concentration falls is minus the
slope, −d(c_ibu/c_ibu,0)/dt", which matches the plotted ratio and the caption.

**PC-570** (should-fix) — Change. An added common ion now "enters the activity product of Eq. 8.12, and to keep that
product equal to K_sp, the molality of Ag⁺ falls"; K_sp itself stays fixed.

**PC-571** — Change. "The factor v² counts the velocities that share one speed, because a molecule can move at that
speed in any direction." The next sentence, on the sphere of velocity vectors, is unchanged.

**PC-572** — Change. "Together they equal ΔU" could be read as adding two positive magnitudes. The sentence now reads
"The work done on the gas as it is pushed into the plug, minus the work the gas does as it leaves, equals its change in
internal energy, so its enthalpy is the same after the plug as before it." Derivation 2.4 already carries the signs and is
unchanged.

**PC-573** — Change. In Section 3.3 the sentence now reads "One part is the peak, whose area is the heat that the
unfolding itself takes up; the other is the baseline beneath it, which rises gradually as the protein unfolds", so
the heat is the area under the excess heat capacity, not the peak itself.

**PC-574** — Change. "In the later form of this scale, the thermodynamic temperature of Section 1.1 is defined so that T_cold/T_hot
equals −q_cold/q_hot, the heat a reversible engine rejects divided by the heat it absorbs."

**PC-575** (suggestion) — Change. "The attractions, through a, push μJT toward positive values, and the excluded
volume, through b, toward negative ones." The next sentences already let the sum decide the sign.

**PC-576** — Change. The last lines of 6.3 no longer compare a temperature with a temperature interval: "Pond ice at
−10 °C stays far below its melting point even when a blade lowers that point by 0.51 K. The base of an ice sheet, in
contrast, can sit right at its melting point, so the 1.43 K by which the weight of the ice lowers that point decides
whether it is frozen to the rock or wet." (1.43 K is the Bedmap3 value of PC-869; version 1 had 1.42 K.)

**PC-577** — Change. A gas now passes from a pure sample into a mixture that contains it "whenever the two are
connected at the same temperature and total pressure", the conditions of the comparison just made.

**PC-578** — Change. The activity coefficients 1.26 and 1.46 are now "the factors by which the partial pressures
exceed the Raoult lines", not "excesses"; the excesses, 26% and 46%, are those Section 7.2 prints.

**PC-579** (suggestion) — No change. The sentence says why the ends are not evaluated, because Q is zero at one and
infinite at the other, which is also why the signs of Q − K there are known.

**PC-580** — No change. The Math note defines "the Nernst slope" as RT ln 10/F, and the chapter uses the term in that
sense throughout (pH meter, ion-selective electrodes, P9.13).

**PC-581** (suggestion) — Change. The high-HBr limit is now three sentences with the same equations: "When that term
is much larger than 1, the 1 is dropped. Dividing by k₄[HBr]/(k₃[Br₂]) then multiplies by its reciprocal, and
[Br₂]^½[Br₂] = [Br₂]^3/2. The rate law hence becomes v → …".

**PC-582** — Change. The doubling time now holds "while [A] stays nearly constant" instead of "as long as A lasts".

**PC-583** — Change. "each molecule has a volume $V$ of 0.0300 nm³" → "each molecule has a share $V$ of the volume,
0.0300 nm³", so the next sentence no longer has to correct a misreading. The values are unchanged.

**PC-584** (suggestion) — No change. In context the relative clause "which is e^u" attaches to the derivative.

**PC-585** — No change. The causal sentence reads clearly as written.

**PC-586** — No change. The sentence on the liquefier is long but clear, and its parenthesis gives the two values of
$\mu_\mathrm{JT}$ that show why the cooling speeds up from pass to pass.

**PC-587** — No change. The sentence before it names the drifts before and after the rise, and "it" can only be the
rise; the sentence reads clearly in place.

**PC-588** — Change. "the hydrogens do not order into a single preferred arrangement, because …", which no longer
contradicts "keeps the arrangement it had" two sentences later.

**PC-589** (suggestion) — Change. "The variables whose changes appear in a fundamental equation are the natural
variables of the function."

**PC-590** (suggestion) — No change. The sentence gives the value "per kelvin", which makes it a rate, and the
meaning is clear in context.

**PC-591** — Change. "The next point already lies below the Henry line drawn through it" now ends "drawn through the
most dilute point", so the antecedent can no longer be the next point.

**PC-592** — Change. The vague "escapes nearly as readily" is replaced: treated as a solute, "the same ethanol is
compared instead with ethanol at infinite dilution. At this composition it is close to its ideal-dilute behavior, so
its coefficient on the scale of Eq. 7.24 is near 1."

**PC-593** — No change. The two sentences that follow say exactly what falls short of the ideal count: the activity,
the freezing point and the osmotic pressure.

**PC-594** (suggestion) — No change. The same sentence says that Q runs from 0 to infinity and that the curve
crosses every value, so a constant shift is not a likely reading.

**PC-595** (suggestion) — No change. The comparison is clear within its paragraph.

**PC-596** — No change. "Kept apart … also connected" is the point being taught, and the next sentence names the salt
bridge that does both.

**PC-597** (suggestion) — No change. The "not … but rather …" sentence is native to the book's voice, and the equation
just before it makes the distinction between the rate constant and the scarce ions concrete.

**PC-598** — Change. The sentence is split, and the clause no longer separates subject and verb: "…, while the
relative speed rises by only 1.7%, because it grows as T^{1/2}. The fraction thus carries the steep climb …". The
numbers are unchanged.

**PC-599** — Change. "And the lowering with it by RT ln 10" is now "and the lowering grows by RT ln 10 with each
unit".

**PC-600** — No change. "Keeps part of its direction" is a plain statement of the persistence of velocity that
students can follow; "correlated" would add a term without changing the message.

**PC-601** — Change. "We start the clock as one crest lifts the buoy and stop it at the 10th crest after that one. The
clock then shows 10 periods, 20 s, which again gives 0.50 Hz."

**PC-602** — Change. Two sentences now: Section 4.4 noted that stiff solids of light atoms gather little entropy
because many of their vibrations cannot take up energy at room temperature; "That section stated the fact; the model
of vibrations in this section explains it."

**PC-603** — Change. "Both descriptions therefore apply to each electron. The particle description accounts for the single,
whole dot that each electron leaves. The wave description gives how likely each place is to receive it."

**PC-604** — Change. Fixed by the rewrite under OS [079]: "Traveling quantum waves, and every wavefunction that changes
in time, …", so the clause no longer reads as a claim about classical waves.

**PC-605** — No change. With E ∝ 1/(Δx)², a region twice as large or half as large changes the estimate by a factor of
four in either direction, which is the point being made.

**PC-606** — Change. The box is a good description "as long as the walls are much higher than the energy of the
particle", the condition Section 15.2 makes quantitative. The proposed penetration depth is not yet introduced at
this point.

**PC-607** — No change. The sentence is hedged ("suggests") and rightly says that both paths contribute, as the
C15.5(d) answer does; the proposed rewrite drops the hedge on an interpretation.

**PC-608** — No change. The sentence is about 40 words in a natural order, two operator results and then the
conclusion, and it reads easily.

**PC-609** — Change, with OS [102]: "The particle on a sphere has no radial part, because its r is fixed. Rewriting
∇² in spherical polar coordinates is a long exercise in the chain rule, and we state the result; …"

**PC-610** (should-fix) — Change. "the potential energy, whose magnitude grows only as α^½".

**PC-611** (suggestion) — Change. "where the ratio of |H₁₂| to the spacing is 0.60".

**PC-612** (suggestion) — Change, with PC-369: "slow per excited atom" is removed.

**PC-613** — No change. "Lopsided" is a deliberate plain word that the book uses consistently for the anharmonic well
(Sections 15.3, 19.1, and 22.3).

**PC-614** — No change. The sentence reads clearly in context; "the first … the second" is unambiguous.

**PC-615** — No change. The referent of "which one holds" is the pair of orders that the sentence itself names.

**PC-616** — Change. The starting energy of the helium iteration is now "the first-order estimate of Section 18.2,
computed with the four-Gaussian form of that orbital".

**PC-617** — Change. "The subscript 1 or 2 marks a species as symmetric or antisymmetric under a twofold axis
perpendicular to the principal axis or, in groups without one such as C₂ᵥ and C₃ᵥ, under a vertical mirror plane,
σv(xz) in C₂ᵥ."

**PC-618** — Change. "high lines" now reads "high-J lines".

**PC-619** — Change. Both places now say that the points bend downward at the highest v, on the right of Figure 22.5,
and the Math note says "points" rather than "measured points".

**PC-620** — No change. Both uses name independent variables, here the independent coordinates and in the phase rule
the independent intensive variables, so the parallel is exact.

**PC-621** — Change, through OS [130]: the observation (I = 0 for even–even nuclei) and the pairing picture
("suggesting that …") are now separate parts of the sentence.

**PC-622** — Change, through OS [132].

**PC-623** — No change. The sentence defines the NMR time scale in plain words, and the next sentence names "slow"
and "fast on the NMR time scale"; the proposed rewrite says the same.

**PC-624** — No change. The counterfactual reading of q is correct and is the plain picture the section builds on;
the iodine number follows at once.

**PC-625** — No change. The Sackur–Tetrode validity sentence states one condition with its reason in about 40 words,
and splitting it would separate the two.

**PC-626** — No change. The antecedent of "its" (1/μ) is plain from the equation reference, and the next sentence states
the consequence.

**PC-627** (suggestion) — No change. The 30-word sentence makes one claim with its evidence and reads clearly.

**PC-628** — Change. "cannot lift" → "practically never lifts" (the Boltzmann factor across the gap is about
10⁻¹⁹ at 298 K).

**PC-629** — Change. The CdSe Quick example now writes the difference as $(3-1.8)\ \mathrm{eV}=1.2$ eV and the
division as $(1.2\ \mathrm{eV})/92$; the P15.10 solution writes its differences and sums the same way, and the two
$\kappa^2$ quotients of Example 15.2 and the P15.12 solution put the unit after a bracket.

**PC-630** — Change. The Quick example now says "At 800 MHz, the same δ corresponds to 2.98 kHz above TMS, twice
as far."

**PC-631** — Change. The Key idea of Section 3.1, and with it the chapter summary, now opens "Standard enthalpy
changes refer to substances in their standard states", so it no longer contradicts Table 3.1, whose coexistence
values are not standard. The rest reads "because enthalpy is a state function, enthalpy changes reverse sign when a
process is reversed and add as their equations add."

**PC-632** — Change. The Key idea of Section 3.2, and with it the chapter summary, now says that mean bond enthalpies
give rougher estimates "for reactions of gases where no tabulated value exists". The phase correction stays in the
body of the section.

**PC-633** — Change. Key idea: "heat capacities from a few kelvin upward, with the entropies of phase transitions,
give absolute entropies and every reaction's standard entropy change"; the lead of 4.4 says the same. In Fig. 4.8(a), the callout and the caption now
call the shaded area "the entropy gained within each phase", and the long description adds that sentence.

**PC-634** (should-fix) — Change. The Key idea of 5.3, and with it the chapter summary, now names the variable held
fixed for each slope: "At constant pressure the Gibbs energy falls on heating at a rate equal to the entropy; at
constant temperature it rises with pressure at a rate equal to the volume, large only for gases."

**PC-635** — Change, with PC-436. The Key idea now names "the Gibbs energy of activation", and the lead paragraph of
11.1 says "the Gibbs energy of that configuration above the reactants". The 11.2 sentence about lowering "the Gibbs
energy of the activated complex" is correct there, because the reactants are unchanged, and stays.

**PC-636** — Change. The Key idea of Section 12.2 now ends "in a liquid, viscous drag slows the spreading and caps how
fast two solutes can meet", in place of "the viscosity sets how fast they spread and how often two solutes meet",
which left out the temperature and the sizes. The chapter summary, built from the Key ideas, follows.

**PC-637** — Change. The Key idea now begins "A traveling wave repeats every wavelength in space and every period in
time"; the interference clause stays, and the chapter summary follows.

**PC-638** — Change. Both Key ideas now state their scope: 16.1 begins "A free particle's wave on a ring must join
itself …", and 16.3 ends "the same levels describe a rigidly rotating diatomic molecule". The chapter summary, built
from the Key ideas, follows.

**PC-639** — No change. The Key idea states the section's model, and 17.1 quantifies the departures (parts in 10⁵),
which 17.3 then explains. A qualification would weaken the summary line.

**PC-640** (should-fix) — No change. The Key idea of Section 18.3 is about the structure of the table, which the
filling order does explain; the section gives the count of 34 of 36 elements and names chromium and copper as the
two exceptions. A hedge would blur the summary line.

**PC-641** — Change. The Key idea of 19.1, and with it the chapter summary, no longer joins the two claims as cause
and effect: "Paired spins bind two hydrogen atoms in a well whose depth exceeds the dissociation energy by the
zero-point energy; s and p orbitals mixed into hybrids describe bond angles."

**PC-642** — Change. The Key idea of Section 22.4 now says that the rotation splits the infrared band of a diatomic
molecule into P and R branches; the chapter summary follows.

**PC-643** — No change. The Key idea of Section 26.2 summarizes; the body states the conditions of the comparison (the
same state, the correction to the ideal gas of the standard state).

**PC-644** — Change. The Key idea of Section 26.3 (and the chapter summary) now ends "so masses, spectra, and bond
energies fix K"; "at every temperature" is gone, since the section itself shows the model error growing with
temperature.

**PC-645** (should-fix) — Change. The Key idea of 27.1 (and with it the first bullet of the chapter summary) and the
sentence that announces the result now include the Boltzmann factor of the barrier.

**PC-646** — Change. The Key idea now says that the packets "fix the spectrum of a blackbody by its temperature"; the
threshold clause stays, and the chapter summary follows.

**PC-647** — Change. Section 4.1 now says that "the fraction on the left concentrates more narrowly around one half"
in place of "the even split takes over", and the first sentence of the Figure 4.2 caption reads "the more narrowly
its microstates crowd around the even split". The exact even split becomes less probable as N grows; the band
around it is what takes over.

**PC-648** (suggestion) — No change. Counting from the dose instead of the peak moves 0.024% to about 0.04%, and both
are "virtually complete", so the Quick example's agreement with the label holds for this check.

**PC-649** — Change. The Quick example now states the approximation: "Taking the external pressure as 1.00 bar and
neglecting the small volume of the pellet, …". The number is unchanged; the pellet is about 0.1% of ΔV.

**PC-650** (suggestion) — No change. The Quick example writes V_m = RT/p explicitly, and, as the review confirms, the
van der Waals root gives the same 0.00223 bar.

**PC-651** — No change. The Quick example applies the definition of the ionic strength with stoichiometric ions, and
its numbers are right in that model; ion pairing of MgSO₄ lies outside the section, and a caveat there would be a
defensive hedge.

**PC-652** — Change. The A look back box now says that the explanation began in 1859, when Kirchhoff found that a
sodium flame in full sunlight darkened the D lines, and that in 1860 Kirchhoff and Bunsen concluded that the dark
solar lines are the reversal of the bright lines of the Sun's atmosphere. The 1859 statement has a new registry entry,
read on the reprint of Kirchhoff's October 1859 Academy report, which he signed alone. A later sentence of the section
that credited the flame to "Kirchhoff and Bunsen" now says "Kirchhoff's sodium flame". The Fraunhofer dates stay:
they carry a checked source.

**PC-653** — No change. OS [021] gives the wording to use, and the year stays sourced in the registry note; the
chapters carry no catalog citations (`style_guide.md` §10).

**PC-654** — Change. The look back now says that Boltzmann took the entropy to be proportional to the logarithm of
the count; the registry statement and its source check were updated to match.

**PC-655** — No change. For molecules with similar potential shapes, the Boyle temperature is proportional to the
well depth, so the reading holds at this level, and Section 1.4 then gives T_B = a/(Rb), in which both constants
enter.

**PC-656** (should-fix) — Change. "A negative activation energy cannot be the height of a barrier, because no barrier
lies below the reactants" → "A negative activation energy cannot be the height of a barrier that the reactants must
climb." The pointer to the fast pre-equilibrium of Section 10.5 stays.

**PC-657** — Change. Section 26.3 now says that the same formula, applied to an activated complex, "gives the
equilibrium factor of a rate constant in Section 27.1", which matches 27.1's crossing factor k_BT/h.

**PC-658** — No change. The split of the lead sentence across Figure 12.1 is a float position of the version 1 build,
not a problem of the text; the version 2 rebuild moves the floats, and the page is checked at the layout review.

**PC-659** — Change, the same as OS [123].

**PC-660** — Change. The McBeath source now gives the citation with its DOI (10.1016/j.chemosphere.2020.126626,
checked), so the link no longer carries a trailing colon. The institutional URL is no longer printed.

**PC-661** (should-fix) — No change. The clause explains why the reaction entropy is large and negative, which is the
physics the box needs; the number itself is the tabulated one.

**PC-662** — Change. The box now ends: "Releasing the pressure at the end lowers the density, and with it the
dissolving power, without any boiling; the dissolved material separates, and the carbon dioxide leaves as a gas."
"Completely" is gone.

**PC-663** — No change. The box is about ethanol–water mixtures and says its numbers come from the ethanol–water fit;
the dissolved solids of sweetened spirits are beyond its point.

**PC-664** — Change. The unsupported appositive "the largest recovery of a single-pass plant" is deleted from the
reverse-osmosis box. The 50% recovery and the 51.8 bar of the brine stay as an illustration, and C7.7 uses the same 50%
without the claim. The comma splice that the deletion exposed is now a semicolon.

**PC-665** — Change. The water-activity box no longer ends "the activity decides". It now says that the mole fraction
of water misjudges how safe a food is, and that "the activity, not the mole fraction, measures the water available to
microbes". The registry thresholds stay as typical values.

**PC-666** (should-fix) — Change. The In practice box now ends its ideal-gas sentence at the 46% and adds "A real
converter falls short of its own equilibrium conversion when the gas spends too little time on the catalyst."

**PC-667** — No change. The box explains why blood analyzers work at body temperature; corrections for hypothermic or
febrile patients are clinical detail beyond its point.

**PC-668** (error) — Change. The technetium box now gives the late ratio as "the fraction of decays that feed it
times k₁/(k₂ − k₁) = 0.100"; the caption of Table 10.3 adds "counting every decay as feeding technetium-99m"; and the
solution of C10.8 compares with "the generator of Section 10.3" instead of "the real generator". The timing results
and Figure 10.6, which already states the idealization, are unchanged.

**PC-669** (should-fix) — Change. The methane box now ends "The three-parameter expression gives a factor of 5.5,
close to the Arrhenius estimate." The comparison of the ratio, in which A cancels, with the 20% uncertainty of k itself at 298 K is gone.

**PC-670** — Change. The In practice box on sulfa drugs computes purified-enzyme rates only, so its last sentence now
compares enzymes, not bacteria: "Sul1 itself keeps nearly its full rate, while the same drug concentration slows E.
coli DHPS 5.3-fold." The numbers are unchanged.

**PC-671** — Change. The In practice box "Why oxygen needs a bloodstream" now says "In a large animal, most cells must
instead lie close to a capillary", in place of "Every cell of a large animal", because some tissues, such as the cornea, take their
oxygen from a surface. Its first sentence gets the same correction (see NEW-ch12-1 below).

**PC-672** — Change. The In practice box of Section 22.2 now says that the lines give the rotational constant and, for a
diatomic molecule, its bond length, and that a polyatomic molecule needs the spectra of its isotopic forms as well. It
also gives each polar molecule its own pattern of lines rather than a comb, which only linear molecules show (PC-185).

**PC-673** — Change. The In practice box now says "The fitted excess falls by about 0.20 parts per thousand for every
kelvin of warming". In the registry the history entry on Urey's carbonate thermometer now records the primary paper
(J. Chem. Soc. 1947, 562–581, doi:10.1039/JR9470000562, pp. 578–579) in place of the note that it rested on a later
account; the DOI and bibliographic data were checked, and the pages are those read in the review's verification.

**PC-674** — Change. The In practice box now states the assumption once: "If it meets the agent at 0.500 mmol/L (a
chosen concentration), and the agent relaxes it as it does in blood, its rate rises by …". The arithmetic is
unchanged.

**PC-675** — Change. The box keeps the definition of the forcing and now ends "it acts, on average, on every square
meter of the planet, day and night, and the planet gains energy until its warmer surface radiates the extra power
away."

**PC-676** — Change. The In practice box of Section 22.1 now adds that a calibration turns the ratio into an oxygen
saturation. The pulsing-part sentence and the calibration are now sourced in the registry (Jubran 2015, the
wavelength source, for the calibration; Baek et al. 2018 for the pulsatile part of the signal).

**PC-677** (suggestion) — No change. An evaluated average of measurements is still a measured quantity, and the box
already explains the cross-section as the area a molecule blocks.

**PC-678** — No change. "Every repulsion integral computed in full, without the shortcut that the program takes by
default" is correct for scf_type pk and plain for students; naming density fitting adds a term they cannot use at
this point.

**PC-679** — Change. "Most of the ideal-gas heat capacities in thermochemical tables …"; the CO, H2 and N2
sentences stay.

**PC-680** — Change. The In practice box now says that a conventional light microscope, which uses visible light,
cannot resolve the atoms of a molecule. The electron comparison is unchanged.

**PC-681** (should-fix) — Change. In Figure 10.7, canister A is now drawn as large open circles and canister B as
small open squares on top of them, so both stay visible at 331 K and 312 K, also in grayscale (checked on the
rendered figure). The long description says "large open circles" and "small open squares".

**PC-682** — No change. Counting roots with multiplicity is an edge case that a four-sentence Math note need not
carry; the critical-point discussion already shows roots merging.

**PC-683** — Change. The Math note now says that an equation linking two small changes "is often solved by separating
the variables", since not every such equation separates.

**PC-684** — No change. The note means infinitesimal steps, for which the physical reading is right, and practice item
P2.25(c) already shows the error that a finite step brings.

**PC-685** (suggestion) — No change. The Maxwell relations start from known state functions and use only the
necessary direction of the test, and the state spaces of the book are simply connected; a topological caveat would
not help these students. OS [054] edits the same sentence.

**PC-686** — Change. The Math note now says "The exponential of an average of logarithms is a geometric mean, which is
why $\gamma_\pm$ is called a mean."

**PC-687** (should-fix) — Change. The Math note now says that the unknown function and its derivative "appear only to
the first power and are never multiplied together".

**PC-688** — Change. The text now says that E_a and A are taken at the temperature of the measurements, because RT
changes with temperature, and that A, evaluated at that temperature, yields the entropy of activation. No Eyring-plot
subsection was added; Chapter 27 has the same wording and is listed for that chapter.

**PC-689** — Change. The Math note now calls the centrifugal term the rotational energy L²/(2I) of the particle on a
sphere (Section 16.3, with its equation for the energies), where L² = l(l+1)ħ².

**PC-690** — Change. The Math note now says "If a solution ψ gives a finite area ∫|ψ|²dx = I"; the plane wave a page
later is the case it excludes.

**PC-691** — Change. The Math note now tests a function by checking "whether the result is the function times a
constant", which also works at nodes; the examples e^{2x} and x² stay.

**PC-692** — No change. The product-rule result iħf holds pointwise for every differentiable f; domains of operators
change nothing a student computes in this chapter.

**PC-693** — Change. The Math note now says "For $n=0$, $k=0$ and the equation reads
$\mathrm{d}^2\psi/\mathrm{d}x^2=0$, whose solution, with two new constants, is a straight line, $\psi=C+Dx$, which
vanishes at both walls only if $C=D=0$, so again there is no wave."

**PC-694** — No change. Every function the book integrates this way carries a Gaussian factor; "integrable" guards
against a case the reader does not meet here.

**PC-695** — No change. Eq. 17.17, directly above the Math note, states l > 0, and the count is right for l = 0 as
well.

**PC-696** (should-fix) — No change. The Math note names the product of the two 1s densities as the weight, so it is
already scoped to the unperturbed orbital product.

**PC-697** — Change. The Math note now says that the three-point formula estimates the curvature at the middle point,
which must lie at the minimum to give k_f.

**PC-698** — Change. The Math note no longer says that an operator acts on everything to its right; it keeps "acts on
the function written to its right" and now reads "The expression Âψ is the result of applying Â to ψ, not a product of
two numbers."

**PC-699** — Change. The bisection recipe now begins "For a continuous f, we start from two values …".

**PC-700** — No change. The Math note treats one uniform sample as cells in a row; a second, different cell is not
part of the picture.

**PC-701** — Change. Eq. 22.18 is now followed by "with J = 1, 2, … in both".

**PC-702** — Change. The Math note now says that Stirling's approximation is poor for small numbers, such as the
populations of Example 25.1.

**PC-703** — Change. The condition now reads "…from one term to the next, over the terms that contribute
appreciably."

**PC-704** (suggestion) — Change. The Math note now ends "…, which in this model is the zero-point energy of the C–H
stretch minus that of the C–D stretch".

**PC-705** — Change. A figure's "Long description and data" disclosure now follows the figure element instead of
sitting inside it after the caption, so the caption is the figure's last child. Wide figures keep their side-scrolling
image.

**PC-706** — Change. `build_print.ps1` runs makeindex a second time, after the second LuaLaTeX pass, then LuaLaTeX
again, so the index uses the final page numbers.

**PC-707** — Change, through D26 and the book-wide grouping pass (see PC-377).

**PC-708** — Change. Helium's ratio gives exactly $C_{p,\mathrm{m}}-C_{V,\mathrm{m}}=1.000R$, so the note to Table 2.2
now says the difference "equals $R$ or slightly exceeds it". Section 2.5, which speaks only of nitrogen and carbon
dioxide, keeps "exceeds $R$".

**PC-709** — Change. The note under Table 3.2 now says that every Hess-law calculation in the section uses the
rounded values, and that Figure 3.3 uses the measured enthalpies of combustion of ethanol, glucose, and tristearin.

**PC-710** — Change. "Within one phase, among similar substances, heavier and larger molecules have more entropy …"
and "At comparable molecular size, solids hold the least entropy, and stiff solids least of all." The argon–helium and
diamond examples stay.

**PC-711** (should-fix) — Change. The Table 8.1 caption now reads "A few tens of kilojoules per mole in the standard
reaction Gibbs energy change the equilibrium constant by many powers of ten." The A ⇌ B sentence above the table
stays.

**PC-712** — No change. Section 11.3 already says that the disproportionation R4 matters only when HBrO₂ is plentiful
and that it limits the growth of HBrO₂. Example 11.3 concerns the switch while HBrO₂ is scarce, where the competition
of R2 and R5 decides.

**PC-713** (should-fix) — Change. The caption of Table 23.1 is scoped to the table: "The allowed bands in this table
absorb up to 66,000 times more strongly than the forbidden ones, whatever their wavelength."

**PC-714** — Change. The caption of Table 25.1 now says that the halogens, iodine most, use more than one
vibrational state at room temperature, and that the ratios match Table 15.3 for the molecules both tables list.

**PC-715** — No change. The note under Table 22.2 says that these B̃₀ are computed from tabulated constants, and both
routes give 10.44 cm⁻¹ at the precision the later text uses.

**PC-716** — No change. The caption already says that the peaks are computed from Eq. 13.11 for the measured effective
temperatures, and the text before the table says that stellar spectra only roughly follow Planck's curve.

**PC-717** — Change. The text now says that the l angular nodes "run through the gaps between their lobes," and the
first sentence of the Fig. 17.6 caption reads "Lobes of opposite sign are separated by angular nodes, which run
through the gaps between them." The long description is worded the same way.

**PC-718** (should-fix) — Change. The caption of Figure 5.4 now opens "Attractions pull the fugacity coefficient down
and repulsions push it up; at low pressure the second virial coefficient alone predicts it", which holds for methane
at 600 bar, whose curve rises without crossing 1. The curves, alt text and long description are unchanged.

**PC-719** (should-fix) — Change. The Figure 8.5 caption now says the curves are computed for ideal gases with K
derived from the JANAF Gibbs energies of formation, as in Figure 8.2, and gives K = 1.7 × 10⁻³, 8.8 × 10⁻⁵, and
8.9 × 10⁻⁶ at 600, 700, and 800 K.

**PC-720** — No change. The finding holds physically: any soft repulsion or attraction gives an exponent above 1/2,
as the text explains, so the caption states the general result, shown for three gases.

**PC-721** — Change. The caption and long description of Figure 22.4 now say that each level is drawn between its
turning points or to the edge of the plot.

**PC-722** — No change. Both places state the two-level restriction in the sentence before, and the next level
of chlorine would add about 2 × 10^−7 over the plotted range.

**PC-723** (should-fix) — Change. The script now takes the bound-level share on a grid extended from 7 to 12 Å,
where all 82 bound Morse levels lie below the dissociation limit; on the old grid three of them were box states
above it. The printed share changes from 0.94 to 0.93. The peak at v′ = 32, the landing at v′ = 37 and Figure 23.2
are unchanged.

**PC-724** — Change. "At constant volume, with no work other than expansion, đq_rev = dU = C_V dT".

**PC-725** (suggestion) — No change. The sentence derives ΔrG − ΔrA = Δν_g RT "by the argument that gave Eq. 3.5",
which carries that derivation's stated assumptions, and C5.2(a) repeats them.

**PC-726** — Change. After the entropy-of-mixing route through the expansion of each gas, one sentence now meets the
confusion you describe: "Although the mixing itself exchanges no heat, the entropy is a state function, so Eq. 4.9,
obtained from the heat of a reversible expansion, gives its change between the same two states." Chapter 4 is
unchanged.

**PC-727** (should-fix) — Change. "They also agree for a reaction in dilute solution, …" → "For a reaction in dilute
solution, where c_B/c° serves as the activity and the factor c°RT/p° never appears, the difference is ΔrH°
directly."

**PC-728** — Change. Section 12.2 now says why a liquid's molecules have the speed distribution of a gas: "because the
distribution of speeds of classical molecules depends only on their mass and the temperature, not on the forces
between them." The mean speed of water, 592 m s⁻¹, is unchanged.

**PC-729** — Change. The isotope-shift sentence now says that the harmonic wavenumber scales as μ^−1/2; the next
sentence already scales every constant by its own power.

**PC-730** (should-fix) — Change. "Each photon loses 0.084 eV" now reads "The emitted photon carries 0.084 eV less
than the absorbed one"; the numbers are unchanged.

**PC-731** (should-fix) — No change. The worked case is the dilute gas of a helium–neon tube, whose refractive index
differs from 1 by under 0.1 percent, so a clause on the index would add nothing a student can use here.

**PC-732** — Change. Near absolute zero the text now says that the vibrations of a real crystal follow the Debye
T^3 law, the restriction that Section 4.4 already states.

**PC-733** — Change. The Your turn of Example 26.1 now takes C_V "from the molar heat capacity of bulk copper at
constant pressure, C_p,m = 24.442 J K⁻¹ mol⁻¹, used in place of C_V,m", as P26.5 already does for water. The answers
are unchanged.

**PC-734** — Change. The run numbers of Table 10.1 and the M_L values of Table 18.3 are now row headers
(th scope="row"), recognized by the column heading, although they are numbers. Tables whose header row LaTeXML left in
the body, as Table 18.3, now get row headers too.

**PC-735** — Change. In the body of a table, a cell that LaTeXML guessed as a second row header ("Straight plot" in
Table 10.2, "Color seen" in Table 13.1, "Sample" in Table 16.1) is now a data cell.

**PC-736** — Change. Each numbered table is named by its caption (aria-labelledby). The two halves of Table D.1 are
named "Table D.1, rows Ag(s) to Cu²⁺(aq)" and "Table D.1, rows Fe(s) to Zn²⁺(aq)".

**PC-737** — Change. The hidden text of a math-only header keeps its scripts as Unicode sub- and superscripts:
"Ru(bpy)₃²⁺", "MnO₄⁻", "Ni(H₂O)₆²⁺" in Table 23.1, instead of "Ru(bpy)32+".

**PC-738** — Change. A number in scientific notation can no longer break after ×; short calculations split across
pages are part of the final layout check.

**PC-739** — Change. The text now separates the value from the slope: "At the nucleus itself, this fit reaches only
0.81. Its slope there is zero, as for every sum of flat-topped functions, so it has no cusp." The fit and Figure
20.6 are unchanged.

**PC-740** (suggestion) — No change. The caption of Figure 18.4 names the dips in the same sentence group, and the
next paragraph explains them; from alkali metal to noble gas the rise holds.

**PC-741** — Change. The data column of Figure 19.2 is now headed "Paired spins, symmetric sum of two products". For the same reason, the sum is no longer called a
"product function" in Section 19.1, in C19.2, and in its key, where it is now "the paired function" or "the
spin-paired sum of two products".

**PC-742** — Change. C22.10(b) now gives the N₂ Raman shift, 2329.9 cm⁻¹, with a pointer to P22.22.

**PC-743** (should-fix) — Change. P23.6(a) now states the absorption profile, "and much more weakly at both ends of
the visible spectrum", as part (b) already does, so the item has one answer. The solution is unchanged.

**PC-744** — Change. P24.20(a) now asks for the spacing "in terms of the ¹⁵N hyperfine coupling constant", which is
what the answer gives.

**PC-745** — Change. Index entries for Boyle's law, Charles's law and Avogadro's law at their statements in Section
1.1, and "Z (compression factor)" at the definition of Z in Section 1.3.

**PC-746** (suggestion) — Change. The index now has "free energy" with the subentries Gibbs and Helmholtz, each
pointing to its definition in 5.1.

**PC-747** — Change. The index now has "electromotive force (emf)" at the definition of the cell potential and
"emf, see cell potential".

**PC-748** (suggestion) — Change. The index has a new entry "lifetime, first-order decay" at the lifetime 1/k in
Section 10.2.

**PC-749** — Change. "Ultraviolet catastrophe" now has an index entry at the place where the term is introduced.

**PC-750** — Change. The index now has "zero-point energy, harmonic oscillator" at $E_0=\frac{1}{2}h\nu$ in Section
15.3.

**PC-751** — Change. The index now routes "hydrogen-like" to "hydrogenic" and "azimuthal quantum number" to "orbital
angular momentum quantum number", the two "also called" names of Chapter 17.

**PC-752** — Change. The index now routes SALC, FRET, DSC, NMR and MRI to their defined terms, as the Chapter 20 lead
did for SCF. FID already had its entry. Each see-target is the headword of the existing term, so MRI points to
"Magnetic resonance imaging" with its capital.

**PC-753** — Change. The index gains "FID, see free-induction decay", "T₁, see longitudinal relaxation" and "T₂, see
transverse relaxation". That no acronym (NMR, MRI, EPR, TMS) has an index entry is a book-wide question, passed to
the editor-in-chief.

**PC-754** — Change. "Boltzmann factor" now has an index entry at its use in Section 25.2.

**PC-755** (suggestion) — Change. The index gains a Chapter 27 locator for "Eyring equation" (at "The Eyring
equation, derived") and for "kinetic isotope effect" (next to Eq. 27.9).

## Items of other chapters with a part in Chapter 27

**PC-756** (suggestion) — No change. The P0.16 solution says in the next clause why the mean surface pressure is
lower, which makes the sentence clear.

**PC-757** (should-fix) — Change. The C0.3 solution now says "the relative uncertainty of the half-life carries over
unchanged".

## Changes from the book-wide decisions and passes

**PC-758** — No change. The two conclusions belong together and the sentence is clear.

**PC-759** — Change. P1.17 solution (now P1.19): "…so a straight line across a wide interval reaches B = 0 at too high
a temperature."

**PC-760** — Change. The solution of P2.16 now says that the slope of the chord "nearly equals" the slope at the
midpoint, in line with the "almost linearly" of the sentence before it.

**PC-761** — No change. The solution of P2.17 gives the cause and then the mechanism; the repetition is the link
between the two.

**PC-762** — No change. The last sentence of the C3.7 solution names the calculation, gives its value, says what it
is (a liquid that is not the stable phase) and what it misses; it is correct and reads clearly.

**PC-763** — Change. The C4.8 solution sentence is split into three: the crystal sum is low and why, the liquid sum is
high and why, and the two errors nearly cancel. The numbers are unchanged.

**PC-764** — No change. Either reading is correct: the residual entropy is the amount a perfect-crystal assumption
omits, and 2.9% is its size.

**PC-765** (should-fix) — Change. The C5.8 solution now says that the trapezoid grid would fail "for a gas whose
integrand bends sharply, such as carbon dioxide close to its vapor pressure", instead of "whose Z curves sharply".

**PC-766** (suggestion) — Change. The C5.5 solution now gives "14.63 bar for carbon dioxide, about 45% below the
26.60 bar of part (a)", the percentage computed by the section's script.

**PC-767** — Change. The P6.25 solution now says that γ is "a Gibbs energy per unit area".

**PC-768** — No change. The last sentence of the C6.3 solution is long but clear and correct.

**PC-769** — Change. The P7.32 solution now says that $\ln\gamma_\pm$ of CaCl₂ is "3.1 times as large in magnitude"
as that of NaCl.

**PC-770** — Change. The C7.5 solution now says that the higher vapor pressure of water "lowers the partial pressure of
the air at the same total pressure", instead of "leaves less room for the air".

**PC-771** (suggestion) — No change. The C8.4 solution sentence is long but correct.

**PC-772** — Change. The end of the C9.2 solution now reads "Because the reaction forms gas, its entropy rises, so
even a reversible cell absorbs this much heat; this uptake offsets part of the heat released by dissipation."

**PC-773** — Change. The P9.14 solution now speaks of "half the relative uncertainty in the activity".

**PC-774** (suggestion) — Change. The second limit in the solution of P10.31(b) is now three sentences: the
denominator, the cancellation with the first-order result, and "Every OONO formed then goes on to react, so step 1
limits the rate."

**PC-775** — No change. "Pass" is the book's defined picture of the barrier (Section 11.1, "The top of the pass", and
the Figure 11.3 caption), and the sentence already explains why trehalase lowers it more than invertase.

**PC-776** — Change. The key of C11.5(c) now has two sentences, one for each rearrangement: 1/θ against p^{−1/2} for
dissociative adsorption, and 1/θ against 1/p for Eq. 11.7.

**PC-777** — Change. In the solution of P12.12(c), the long sentence is now two, split at the former semicolon: the 1%
change in $T$, the 7.6% rise in viscosity, and the 8% smaller radius in the first, the 3.8 nm at body temperature in
the second. The closing sentence of (c) is unchanged, and no content was added.

**PC-778** — Change. The C13.10(b) key now gives one sentence per case and names argon's temperature; every number
is unchanged.

**PC-779** — Change. The P13.19 key now says "The Einstein C_V,m can never exceed 3R, while the measured C_p,m rises
above it".

**PC-780** — No change. The sentence reads correctly and ends on the reason.

**PC-781** — No change. The book writes both waves with one positive k and puts the direction in the sign of the
exponent (Section 14.1), so "the same k" is the book's convention.

**PC-782** — Change. The P15.2(c) solution now reads "… in the state $n=2$, the node sits at the center, and the peaks
at $L/4$ and $3L/4$ lie outside the middle third, which therefore holds less than a third."

**PC-783** — Change. The answer to P16.6(b) now says that "the electron is about 1.8 times as likely to be found
nearer carbon 1 in the standing wave as in the running wave, although both states have the same energy."

**PC-784** — No change. The C17.1 solution (now C17.2) is correct and readable as a worked solution; splitting it is a
matter of taste.

**PC-785** — No change. The parenthesis in the C17.3(b) solution (now C17.4) links the line to C13.9, where students
first met it.

**PC-786** (suggestion) — No change. The P18.17(b) solution gives both values element by element, in the order of
the question.

**PC-787** (suggestion) — No change. "Under the step" is the usual phrase for the region where the potential is
raised, and part (a) defines that probability.

**PC-788** — Change, together with PC-248. The C19.7(b) key now names both comparisons: "The A state has a smaller
wavenumber than X, so its zero-point energy is … smaller than that of X, and the energy needed to reach A falls", and
likewise for B.

**PC-789** — Change. The P20.28 solution (P20.26 in version 1) splits the long "A good record …" sentence into four,
with "them" replaced by "the calculated values"; every number and the tolerance sentence are kept.

**PC-790** — Change. The solution of P21.16 (now P21.18) now begins "the integrand of the transition integral with x,
y, or z contains a₁ only when …", as the main text says.

**PC-791** — Change. The key of C22.3(b) now reads "the combined coefficient of s on the left (the denominator)".

**PC-792** — Change. The key of P22.6 now reads "so that the centimeters cancel and leave s⁻¹".

**PC-793** — Change. The keys of C22.9(b) and P22.20(b) now read "Dividing h/8π²c = … by B̃ = … gives I = …".

**PC-794** (suggestion) — No change. The prompt asks whether smaller steps "would raise or lower the Euler result",
and the solution answers in those words and gives the value the steps approach.

**PC-795** (suggestion) — Change. The P23.1 solution now says "among all the electrons"; the count that follows
already includes the filled u orbitals.

**PC-796** — No change. The methyl set is named in the sentence before, and the count of four signals follows from
it directly.

**PC-797** — Change. The C25.6(a) solution is split into three sentences.

**PC-798** — No change. "11.0 times lower" is plain, and "classical share" is defined in the section.

**PC-799** — Change. The P25.4(b) solution now says that the ratio equals 1 at 21.5 K and exceeds 1 above it.

**PC-800** — No change. The sentence in the solution of P26.7(b) is a chain of computed steps, each with its number,
and splitting it would add words without making a step clearer.

**PC-801** — Change (decision D38). We obtained Mori et al., Biosci. Biotechnol. Biochem. 73, 2466 (2009), free on
J-STAGE. Its Table 1 gives k₀ = 860 s⁻¹ and K_M = 0.66 mM for honeybee trehalase (0.1 M sodium phosphate, pH 6.7,
35 °C), and the legend of its Figure 4 corrects the 86.2 s⁻¹ of Lee et al. (2001), whose plot carried a tenfold scale
error. The Your turn of Example 11.2 and P11.12 now use 860 s⁻¹ and state the assay conditions. The specificity
constant becomes 1.3×10⁶ L mol⁻¹ s⁻¹ (was 3.9×10⁶), about 5×10³ times below the encounter ceiling (was 2×10³); in
P11.12 the rate enhancement becomes 2.6×10¹⁷ (was 7.9×10¹⁷) and the lowering 99.4 kJ/mol (was 102), still well above
the 82 kJ/mol of invertase. The registry keeps Wolfenden and Yuan's 2.6×10³ s⁻¹ with a note on the conflict. P11.12
still pairs this k_cat (35 °C) with Wolfenden and Yuan's k_non (25 °C) and asks the reader to take both as valid near
room temperature, as before; its key now repeats that condition instead of speaking of two constants "at one
temperature".

**PC-802** — Change. A steady-flow inflator would need $C_p\Delta T$ of shaft work per mole, while the key treats a
closed charge, so C2.8 now describes a closed one: "The piston of a hand pump compresses the air in its
cylinder from … so quickly that no heat escapes", and in (b) "The compressed air is then held at that volume, as in a
rigid tire, and cools …". The last line of the solution says "the pump" instead of "the inflator". All numbers stay.

**PC-803** (should-fix) — Change. P10.7(b) now says "in a rigid vessel held at a fixed high temperature"; the
solution is unchanged.

**PC-804** — Change, with PC-110: P9.16(b) asks for the energy delivered at the nominal voltage.

**PC-805** — Change. P12.7 now asks for "the energy transferred as heat by conduction per unit area and time". The
numbers are unchanged.

**PC-806** — No change. The Your turn of Example 6.3 is the same canner calculation at 10.5 psi, so the method and
its reference point stand right beside the item.

**PC-807** — No change. The prompt of C2.9(b) already says "at constant pressure", and the solution already says that
the air space must be several times larger than the expansion so that its pressure rises only a little.

**PC-808** — No change. The deuterium paragraph gives the reduced-mass model's prediction, and to the printed
precision every line is shifted by the same fraction (0.027217 against 0.027218%, the reviewer's own numbers).

## Changes not tied to an item of this chapter

- **Two conceptual items (D47).** P17.1 asks why a cold hydrogen cloud absorbs the Lyman but not the Balmer
  wavelengths, and the new first item of 17.3 asks what is wrong with "spin parallel or antiparallel to l" for the two
  2p levels. Both are answered in words.
- **Precision and guard digits (D24, PC-031).** The scripts now carry unrounded intermediates. Three results
  move in the last digit, and one more figure is printed where needed so that each result follows from the numbers
  on the page. P17.5(b): 9 × 13.5984 eV = 122.3856 eV, the infinite-mass limit 122.4523 eV, 0.0021 eV below NIST's
  122.4544 eV (v1: 122.386, 122.453, and a gap of 0.001 eV). C17.3: x = 5.44334 × 10⁻⁴ against the accepted
  5.44617 × 10⁻⁴, 0.052% below (v1: five figures and 0.053%). Example 17.3: the 4p constant is 3.727 cm⁻¹, and the
  3p constant is 3.08 times as large (v1: 3.73 and 3.07). In prose, the deuteron's mass is now "2.00 times" that of the proton (it was
  1.99901); the six-figure value stays in the C17.3 solution, which needs it.
- **Serial commas and commas after introductory phrases** (book-wide passes 1 and 2, D23), about forty places in the
  chapter's text, practice items and solutions.

**PC-809** — Change. The name-cleaning step now cuts only at a semicolon outside parentheses and drops CAS numbers
and repeated formulas, so the CD₄, DEET and HD titles close their parentheses.

**PC-810** — Deferred to the book-level step. Building the Used-in lists from the values each script actually reads
needs a change to `compute/registry.py`, which every chapter script uses, and a run of all scripts after the last
chapter merge. Until then the lists come from the scripts' text, as v1.

**PC-811** — Change. The zeolite example now says "of the 5.86 mol/kg that the fitted model assigns to a full
surface". "Sites" stays as the model's language elsewhere; the figure, its CSV and P11.10 already say "fitted".

**PC-812** (suggestion) — Change. The weighted fit now has its own sentence: "A fit that weights each point by the inverse
variance of ln k, the inverse square of the relative uncertainty of k, gives 1711 K", without a new symbol.

**PC-813** — Change. In the tagged PDF, a script on a closing delimiter now attaches to the whole group through a
filter in the build (D49), with no change to the printed page. Table D.3's half-reactions are now written as the
chapters write them: each species is one upright formula, and the reaction is split only before its arrow, so that
the longest row can wrap on a phone.
The squared magnitudes and arrow-led reactions in the chapter sources are part of the book-wide pass.

**PC-814** — Change. In the HTML MathML, the charge of a polyatomic ion now takes the whole formula as its base:
H₃O⁺, H₂PO₄⁻, Ni(H₂O)₆²⁺ and Ru(bpy)₃²⁺ are each one superscript structure, so a screen reader hears the ion's
charge, not the last atom's. A coefficient, an operator or a state label ends the formula; the print is unchanged.

**PC-815** — Change. "…the three gases agree to within 2.3% at every pressure shown."

**PC-816** — No change. A monatomic ideal gas stores energy only in translation, so within the treatment of Part I its
$C_{p,\mathrm{m}}$ is $\frac{5}{2}R$ at every temperature, and the text gives the tabulated range for argon in the sentence
before.

**PC-817** (suggestion) — No change. Every system in the chapter has a nondegenerate ground state, so the general
wording for a degenerate ground level would add nothing for students here.

**PC-818** — Change. The excluded volume of the soft repulsive wall is now described as "changing only slowly with
temperature" instead of "nearly the same at every temperature".

**PC-819** — Change. We read Daniell's 1836 paper (Phil. Trans. 126, pp. 117–118 and Plate IX, on the Internet
Archive scan): a copper cylinder held the copper sulfate solution, and a membrane tube of ox gullet inside it held
the zinc in dilute acid. The sentence now reads "John Frederic Daniell built a cell on this plan in 1836, with a
porous membrane separating the zinc in dilute acid from copper sulfate solution in a surrounding copper vessel." The
registry entry now cites the paper itself.

**PC-820** — Change. The text now says "Planck reported his law in 1900 and gave a fuller account in 1901." The
registry entry adds the December 14, 1900 paper in the Verhandlungen der Deutschen Physikalischen Gesellschaft, read
on its scan, which also refers to the formula he had presented some weeks before.

**PC-821** — No change. The static polarizability serves as a scale and for the comparison with CO₂; a dispersion of
about 4% changes no statement.

**PC-822** — Change, in Section 19.1 only (not in Chapter 3). There the sentence "and that of H₂, the element in its
reference state, is zero" becomes "and that of gaseous H₂, which the tables take as zero at every temperature, is
zero", which no longer contradicts the reference-state definition of Section 3.2 at 0 K. The Chapter 3 definition and
P22.17 stay, and no number changes. The edit is left to the Chapter 19 editor.

**PC-823** — Change. Every nuclear row names its nuclide: "Nuclear spin, natural abundance and magnetic moment,
¹³C", "Nuclear spin and parity, ³⁵Cl".

**PC-824** — Change, with PC-360. The Balmer and sodium D rows now say what each list holds ("wavelengths in air and
relative intensities" for the Handbook, "observed and Ritz wavelengths in air, transition rates and level energies"
for ASD).

**PC-825** — Change. The lysozyme rows name buffer and pH for each source and mark the Hinz values as interlaboratory
means; the units are unchanged.

**PC-826** — Change. No row prints a raw key any more; for example "Ortho–para conversion rate constant, liquid
(uncatalyzed)". The generator now stops on any row without a curated label.

**PC-827** — Change in part. In the HTML each data card's table is named by the card's title. The print half (the
card title as a tagged heading) is not done: the card is a minipage with tagging suspended for its measuring pass,
and it needs its own veraPDF trial.

**PC-828** — Change. The header row of a one-row data card is now in a thead, as on the other cards, so it no longer
stacks as data on a phone.

**D27, build flag B1 of Chapters 10 and 23** — Change. The step labels of the mechanism displays, "(1, −1), fast",
now stand 2 em clear of their reactions in the HTML.

**Eq. 15.6 at 320 px (Chapter 15 build flag)** — Change. Below 400 px the equation-number column is 3 em instead
of 4 em, which gives the display back its room.

## The print edition

**PC-829** (suggestion) — Change, in the script and registry only. We checked the effective gas constant of the
stored WebBook hydrogen series directly: densities at 300 K and 1–5 × 10⁻⁴ bar give 8.3144596 to 8.3144601
J K⁻¹ mol⁻¹, in agreement with the review's 8.3144598. The registry keeps the paper's 8.314472 and records the series value
in a new field, which the fugacity script now uses for hydrogen. Its extrapolated B becomes 14.58 cm³/mol, consistent
with the 14.6 of Table 1.4, and the script's note on the 14.5 against 14.6 difference is removed. The printed answers
of C5.9 stay 1.38 and 1.45; only the dashed hydrogen line of Figure 5.4 and its data column move, by at most 0.0013.
Nitrogen, methane, and carbon dioxide keep the 8.31451 of their equations, which an earlier check had confirmed from
the same kind of low-pressure data; helium already used 8.3144598.

**PC-830** — Change, in the scripts only. Both `ch07_02.py` and `ch07_05.py` now record beside the shared calculation
that the most dilute ethanol point lies 1.55 K beyond the range of the Antoine fit and that your check against the
reference equation of state differs by 0.65%, far inside the one-figure value both figures print. No printed number
changes.

**PC-831** — Change (decision D18), made in the credit generator by the book-level agent: the credit of Figure 15.5
will state "Cropped and combined from Fig. 1a and 1e" and link the CC BY 4.0 license. No Chapter 15 file changes.

**PC-832** — Change, as decided (D11). The caption of Figure 1.9 no longer gives a year: "Heike Kamerlingh Onnes (left)
and Johannes Diderik van der Waals (right) beside the liquefier in Leiden." The 1908 date of the first liquefaction of
helium stays in the prose. We read Leiden's photograph catalog of the Kamerlingh Onnes Laboratory: item 095, the
photograph of Kamerlingh Onnes with van der Waals at the helium apparatus, is dated 1911, and item 098 is a different
photograph taken the day after the liquefaction of July 10, 1908. Both dates and their sources are now in the
registry and in the image record.

**PC-833** (should-fix) — Change. The data table of Figure 5.2 now ends with two labeled rows, the measured
inversion temperature (607 K, filled triangle) and the van der Waals one (852 K, filled square), each with μJT = 0
in its own series, at the precision of the figure labels.

**PC-834** — Change. The CSV of Fig. 9.2 has a column for the dashed tangent at 298.15 K over its plotted range.

Changes not tied to a review item of this chapter:

**PC-835** (should-fix) — Change. The data file of Figure 10.9 has two new columns with the plotted ends of the error
bar of the 1234 K measurement, ln(k − u) and ln(k + u).

**PC-836** — Change. The CSV of Figure 11.5 now holds, besides the simulated rates, the weighted nonlinear fit and the
unweighted straight-line fit at the data concentrations and the ends of the transformed error bars, 1/(v + σ) and
1/(v − σ). The other CSVs of the chapter were checked and hold their plotted curves.

**PC-837** — No change in this pass. The Chapter 18 lead already added the marked row "1.6875 (variational minimum,
filled circle)" to the Figure 18.2 CSV from the script's own value.

**PC-838** (should-fix) — Change. The CSV of Figure 23.2 now has a column for the drawn ground-state wavefunction of
panel (a), labeled as scaled and drawn on its level, for the rows where it is drawn.

**PC-839** — No change. The neglected fine structure of oxygen, about 0.4 kJ/mol in all, is about 1% of the
32.7 kJ/mol gap between methods and bases that the passage discusses, and smaller than other effects the passage
also leaves out, such as core correlation. A sentence on it would not help students.

**PC-840** — Change. "Atoms emit their lines only after their upper levels have been populated, for example by a
flame, an electric discharge, or light of the right wavelength."

**PC-841** (should-fix) — Change. "The transition energy first changes through the second-order correction"; the
rest and the numbers are unchanged.

## Changes not tied to an item of this chapter

- **Two conceptual items (D47).** The new first item of 18.1 asks why a small x³ term leaves every oscillator level
  unshifted in first order while a positive x⁴ term raises them; the new first item of 18.3 asks why the Pauli
  principle is not a repulsive force between electrons of parallel spin, and what keeps them apart. Both are answered
  in words (about 60 words each). The later practice items of 18.1 to 18.4 move down by one or two numbers in print.
- **Serial commas and commas after introductory phrases** (book-wide passes 1 and 2, D23), about seventy places in the
  text, captions, practice items and solutions, among them the Key idea of 18.4 ("L, S, and J").
- **Precision in prose (D24).** The helium singlet–triplet gaps are now given in whole wavenumbers, 6421 and
  2048 cm⁻¹ (were 6421.47 and 2048.05); their eV values and the P18.25 solution are unchanged. No printed value
  changed, and no PC-031 site lies in this chapter.
- **"Why it matters" (pass 5).** "The periodic table follows from two quantum rules" is now "from two rules", because
  the first of them, that electrons repel each other, is not a quantum rule. Every number in the field is delivered
  by Section 18.3.
- **Display breaks (pass 15).** The six shortest broken displays were joined on trial; each one widened the HTML page
  at 320 px, so all keep their version 1 breaks.

**PC-842** — Change. "Their common spacing of 7 Hz fits a coupling between the two groups, because two coupled
multiplets always share their J."

**PC-843** — Change. The clause "but within a fraction of a percent for the others" is deleted; HCl, in Table 25.2,
differs by 1.45%.

**PC-844** — Change. "…the heat capacity of a gas of intact diatomic molecules at every temperature."

**PC-845** — No change. Print and the visible HTML are right; the difference is one invisible operator character.
Rewriting every operator use is out of proportion before a screen-reader test shows a spoken problem.

**PC-846** — Change. "…never reached by a real gas, which condenses first" (v1: "liquefies first"), which covers
carbon dioxide, which deposits as a solid at 1 atm.

**PC-847** — No change. The sentence says where these forces occur, not that every polar molecule forms hydrogen
bonds. The §4.2 clause is answered in the Chapter 4 letter.

**PC-848** — Change. A liquid that contracts on warming, such as water below 4 °C, would lose pressure in a rigid
vessel. The sentence now reads "When a liquid that expands on warming is heated in a sealed rigid vessel, its volume
cannot change, and its pressure rises instead." The caption of Table 2.3 stays, since it is true for both liquids at 298 K.

## Changes not requested

**NEW-ch02-1** — All five Common misconception boxes of Chapter 2 opened "Many students …", against the rule of
2026-11-13 (`style_guide.md` §9, `formatting.md` §5), which came after the chapter was written. They now open in five
ways: "Some students picture a hot object …" (2.1), "It is tempting to think that a gas that expands always does work
…" (2.2), "A common reading of enthalpy is that it is the heat a substance contains …" (2.3), "Some students expect the
temperature of a gas to stay constant in an adiabatic process …" (2.4) and "It is easy to assume that every gas cools
when it expands through a valve" (2.5).

**PC-849** (should-fix) — Change. "Gas accordingly passes from region 1 to region 2 only if μB(2) < μB(1), and no net
amount passes if the two are equal." The next sentence already speaks of flow from high to low chemical potential.

## Changes not raised by a review item

- **NEW-ch05-1.** The four Common misconception boxes opened with "Many students"; they now open "It is tempting to
  read …", "It is easy to mistake the internal pressure of a liquid for …", "Some students expect …", and "A common
  reading of fugacity is that it is …" (style guide §9).
- **D47.** Two conceptual items with written answers: one first in the 5.1 group (why the hydrogen cell's work limit
  falls short of its heat of combustion while glucose's exceeds it) and one first in the 5.3 group (why condensed
  phases need no pressure correction in the laboratory and gases do).
- **D24 and PC-031.** Guard digits at the five sites the review names for this chapter. Printed values change in the
  last digit only: C5.1 (aluminum oxide at 1500 K, 872.1 → 872.2 and 472.1 → 472.0 kJ/mol, with the reaction
  entropies now shown to two decimals as their inputs), the Your turn of Example 5.3 (32.1 → 32.2 kJ/mol), C5.7 (the
  bracket and correction shown as 508.3 K and 5.05 kJ/mol; the answer −192.5 kJ/mol is unchanged) and C5.10 (RT shown
  as 2494.34 J/mol, ln φ = −0.2710 and φ = 0.7626; the fugacity, 38.1 bar, is unchanged). P5.13 needed no change: the
  script already carries full precision, and the 0.787 of the review comes from re-rounded inputs.
- **D23.** Commas after introductory phrases of four or more words, or ending in a symbol or number, in 41 sentences,
  among them the Key idea of 5.1.
- **D25.** Four-digit numbers in the 5.4 solutions and P5.25 lose their thousands comma (2494, 2500, 1781, 5000).
- **Pass 5 (opener).** See PC-307.

**PC-850** — Change. "When water sealed in a rigid container is cooled" → "When water completely fills a rigid,
sealed container and is cooled". The 62 MPa stays.

**PC-851** (should-fix) — Change. "In this example the equilibrium absorbs part of the disturbance, not all of it."

**PC-852** (should-fix) — Change, at all three places: "a fixed chance per unit time that temperature and chemical
bonding hardly change" (Section 10.2), "Because the decay of a nucleus is almost unaffected by its surroundings"
(radiocarbon), and "a rate constant that hardly any condition changes" (Section 10.3).

**PC-853** (should-fix) — No change. Section 10.5 and Derivation 10.2 assume ideal gases throughout, and the point of
C10.13 is that the falloff cancels; an added "ideal-gas" would be a hedge.

**PC-854** (should-fix) — Deferred. The registry change asks for Table I of Patterson et al. (1997) to be checked
before it is recorded as the primary source of Φ_F = 0.64; the table could not be read in this run. No printed
number depends on it: 0.64, 492 nm, 509 nm and 2.9 ns stay.

**PC-855** — Change. The caption of Table 22.1 now reads "the motion excited"; the note under the table already names
the first strongly absorbing excited state.

**PC-856** (suggestion) — Change. "Whatever its color" now reads "Across this range", the 450–570 nm of the measured
yields.

**PC-857** — Change. The registry now stores the molar mass of native hen egg-white lysozyme with its four disulfide
bonds, 14,305.1 g/mol, which we summed from the 129-residue sequence of the same PDB entry (C₆₁₃H₉₅₁N₁₉₃O₁₈₅S₁₀, CIAAW
atomic weights) and record with that derivation; the PDBj formula weight is kept in a note. In Section 7.3 and P7.18
the osmotic pressure is now 3.47 kPa (was 3.46), the column 35.5 cm (was 35.4) and the freezing-point depression
2.61 mK (was 2.60); the recovered molar mass, 14,300 g/mol, is unchanged, and the solution's "value from the
amino-acid sequence" is now literally that. P25.14 and the lysozyme data card follow when Chapter 25 and the back
matter are rebuilt.

**PC-858** — No change. Using the natural-abundance mass with isotopologue constants shifts the entropies by 0.003–0.007
J K⁻¹ mol⁻¹, a tenth of the 0.05 shortfall and below the printed precision; the B̃₀ test already locates the gap.

**PC-859** — Change. Figure 1.10 now draws all markers open, in nested sizes (the largest first), with the shapes and
colors kept, so that coinciding points of nitrogen, argon and methane stay visible. The two reduced temperatures are
told apart by their bands and the labels in the figure; the caption and the long description say "lower band" and
"upper band" instead of "filled" and "open", and add one sentence on the open markers. The data are unchanged.

**PC-860** (should-fix) — No change. The pre-industrial reference is correct for the method, the example is labeled
illustrative, and calibration is mentioned. The Libby reporting convention is bookkeeping that would not change what
students learn about first-order decay.

## Changes from the book-wide passes and decisions, not requested for this chapter

**PC-861** — Deferred. The registry entry should record the medium of the measurement (0.1 M KCl with phosphate
buffer, as you report), but the primary paper (Jordan, Ackerman and Berger, J. Am. Chem. Soc. 1956) is not open
access, and the registry is changed only from a checked source. The question is on the morning list. In the text,
"oxygen in water" stays in any case: the book uses 2.1 × 10⁻⁹ m² s⁻¹ as a representative dilute-aqueous value and
says that values in tissue differ.

**PC-862** — Change, in part. The unused 37 °C row, which the reproducing table marks as extrapolated, is no longer
stored in the registry, so the water data card lists only the 25 and 30 °C values that Section 12.2 uses. Citing
Holz et al. directly waits for a check of their Table 1, which is behind a paywall; until then the registry keeps both
the open reproducing paper and the primary reference. The workflow note in the printed sources ("not opened …") goes
with the book-wide decision D51 on such notes, which is applied in the data generator.

**PC-863** — Change. The titles of derivations, worked examples, misconceptions, In practice and A look back boxes
are now H5 headings in the tagged PDF, as they are headings in the HTML; Quick examples keep their run-in title as
text. Checked in a short build of Chapters 9, 10, 11, 18, 21 and 23: 61 box titles, 61 H5 headings, veraPDF
PDF/UA-2 PASS, the page look unchanged.

**PC-864** — Change, as decided in D50: in the HTML edition, Method, Answer and Your turn become h4 headings under
the example's h3, through one change in the `\step` binding; print keeps the run-in labels, so the PDF/UA-2 tagging is
not put at risk. The binding is part of the book-level infrastructure, not of the Chapter 3 files.

## Changes not requested by a review item

**NEW-ch03-1** — Change. The three Common misconception boxes no longer open "Many students", under the book's rule for
these boxes (`style_guide.md` §9). They now open "Some students take a large negative reaction enthalpy …" (3.1),
"It is tempting to think that breaking chemical bonds releases energy …" (3.2) and "A common reading of a
bomb-calorimeter measurement is that the heat it records is the enthalpy of combustion" (3.3).

**D23** — Change. A comma now follows an introductory phrase of four or more words, or one that ends in a symbol or
number, in about 25 places of the chapter's text, practice items and solutions, for example "At the triple point of
water, the sum is …" and "In the combustion of methane, ν_CH₄ = −1".

**D24** — Change. In Section 3.2 a mole of hydrogen now weighs "only 2.02 g" in prose (the six-figure molar mass stays in
the calculations), and in Section 3.3 the initial temperature of a bomb calorimeter is "usually close to room
temperature, 298 K"; every other 298.15 K in the chapter marks the standard temperature and stays. With PC-031, C3.5
now also adds its gas correction to the unrounded Δ_cU; its printed values do not change.

**D47** — Change. Two conceptual items with written answers open the practice groups of Sections 3.1 and 3.3: P3.1 asks
why a standard reaction enthalpy is well defined although no process runs between standard states, and P3.16 asks how
two reaction enthalpies that are equal at 298.15 K change on warming when the reaction heat capacities differ. The
practice items renumber accordingly (3.1: P3.2–P3.7; 3.2: P3.8–P3.15; 3.3: P3.17–P3.22); the challenges keep their
numbers. Item numbers elsewhere in this letter are those of version 1 unless marked.

**PC-865** — No change. Derivation 11.1 tells its stages in prose ("First, … Second, … Third, …"), which is the
book's voice; no rule asks for derivations as lists, and both editions pass their accessibility checks.

**PC-866** — Change. NIST masses, NIST SRD 108, LNHB and IAEA Nuclear Data now link their dataset pages (the NIST
database pages, the LNHB nuclear-data table and the IAEA LiveChart of Nuclides), each opened and checked; the
registry keeps every per-value link.

**PC-867** — Change. The CDMS source links the entry's documentation page, which names the version and references and
links the catalog file.

**PC-868** — Change. "Huber 1979" now expands to the book itself, "Huber and Herzberg, Constants of Diatomic
Molecules (Van Nostrand Reinhold, 1979)" with its DOI, followed by the WebBook route; the citation is printed as
the registry records it.

**NEW-bm-1 to NEW-bm-4** — Change. Card labels come from a curated table that covers every non-scalar entry (159
labels; the build stops on a missing one); three card titles close their parentheses; "NUBASE2020" replaces the cut
tag "NUBASE2020: F. G."; and Table D.3's source reaches the Sources list.

**NEW-bm-5** — Change, with PC-211.

**NEW-bm-6** (D28) — The back matter carries no character tables; `formatting.md` §1 now says they stay in Section
21.2, and the generator's placeholder comment is gone.

**NEW-bm-7** (D29) — Deferred, as decided: print keeps the full solutions, the HTML gains the forward links of
PC-225, and `formatting.md` §10 records the deferral. The preface sentence on full solutions stays true.

**NEW-bm-8** — Change. The two solutions pages that were wider than 320 px are fixed at their source by the Chapter 2
and Chapter 10 leads (an inline chain split at its equals sign in each).

## Whole book

**PC-869** — Change. The ice-sheet values now come from Bedmap3 (Pritchard et al., Scientific Data 12, 414, 2025,
Table 5, checked in the paper): mean grounded thickness 2148 m (was 2126 m) and thickest ice 4757 m (was 4897 m),
now in a subglacial canyon. The computed values follow: at the base of the mean thickness 19.31 MPa, a drop of 1.43 K
and a melting point of 271.72 K (measured curve 271.66 K); in P6.17, 42.77 MPa, 3.17 K and 269.98 K (measured curve
269.69 K). The P6.17 prompt says "in a subglacial canyon" in place of "in a deep subglacial basin".

## Changes not requested

**NEW-ch06-1** — The four Common misconception boxes opened with "Many students" or "Many people", against the rule
of 2026-11-13. They now open "Some students think …", "It is tempting to expect …", "A popular explanation attributes
…", and "A common picture of the surface of water is …".

**D47** — Two conceptual practice items with written answers of about 60 words: one in 6.2 (equal chemical
potentials but unequal enthalpies at the melting point) and one in 6.4 (why a mist evaporates in air in which a
beaker of water does not).

**D23** — A comma now follows each introductory phrase of four or more words, or one that ends in a symbol, number,
or equation, in the sections, captions, practice items and solutions of the chapter (about 70 places).

**D24 and PC-031** — The eight Chapter 6 results that PC-031 lists now carry guard digits and are rounded once:
the Quick example of 6.1 (span 6.96 K, was 6.9 K, with the boiling point now printed as 280.12 K), P6.9 (ratio 5.0, was 4.9, from a vapor gap printed as 1.634 kJ/mol), P6.10 (40.8 J/mol from gains of 491.3 and 450.5 J/mol, was 40 J/mol from 491 and 451), P6.24
(0.956 nm, was 0.955 nm), C6.7 (28.17 bar and 6.7%, were 28.2 bar and 6.9%; 3.5%, was 3%), C6.8 (272.1 K, was 272.2 K), C6.9
(8.17 × 10⁵ k_BT, was 8.25 × 10⁵; 31.2 k_BT, was 31.1) and C6.10 (376.15 K and 3.0 K, were 376.2 K and 3.1 K). In running prose the six-figure
triple-point pressure is now 612 Pa (the full 611.657 Pa stays where the triple point is defined and in
calculations), and 298.15 K becomes room temperature (298 K) where the standard temperature is not meant, also in the long
description of Fig. 6.7. The critical pressure of water in 6.1 now reads 2.21 × 10⁷ Pa (was 2.2064 × 10⁷ Pa), and
the In practice box on boiling chips says "at 1 atm" in place of "at 1.01325 bar". Where a printed result is the
difference or ratio of printed numbers, those numbers now carry the digits that make the arithmetic check.

**PC-870** — No change. The tested heat rate is EIA's measure of the same conversion, the registry records the basis,
and the distinction does not change the comparison the opening makes.

**PC-871** — Change. The carbon dioxide box now says "on a dry basis" for the coal flue-gas range, for the gas-turbine
range and for the 13% feed, the basis the registry records.

**PC-872** — Change. Section 26.2 now keeps the two operations apart. The symmetry number "corrects the rotational
count of a molecule with identical nuclei"; the spin states are "a separate factor, the same for each nucleus whichever
molecule it belongs to", which tables leave out "because an ordinary reaction keeps every nucleus and the factor
cancels; only the ortho and para forms of hydrogen (Section 25.3) need the spins counted together with the rotation."
Table 26.1 is unchanged.

**PC-873** — Change. The box now says that the measured rate constant gives an initial conversion of about 0.64%
per hour.

**PC-874** — Deferred. Reading the 1936 JACS paper needs library access; a registry agent will confirm
0.82 ± 0.05 cal/(K mol) there and replace the secondary quotation. The book text is unchanged.

## Changes not raised by a reviewer

- **Misconception openers (NEW-ch04-1).** The four boxes opened "Many students …", against the style guide (§9). They
  now open "Some students picture …" (4.1), "It is tempting to think that …" (4.2), "Some students expect that …" (4.3)
  and "A common reading of the third law is …" (4.4).
- **Four-digit numbers (NEW-ch04-2, D25).** 1000, 1400, 3412 and 7781 are no longer written with a comma.
- **Conceptual questions (D47).** Two new practice items answered in words: in 4.1, why ink spreads through water but
  never gathers back into a drop; in 4.4, why elements have zero formation enthalpies but positive standard entropies.
  The practice numbers of the chapter shift accordingly.
- **Commas after introductory phrases (D23)** at about 70 places, and one serial comma (OS [013]).
- **Guard digits (D24, PC-031).** C4.4 prints the final temperature as 296.72 K, so that its logarithms reproduce the
  printed entropy changes; P4.16 and P4.19 show the cancellation of q/T symbolically instead of dividing a rounded heat;
  P4.4(b) divides the unrounded entropy. No printed answer changed.
- **Chapter opener.** "one table yields every reaction's entropy change" now says "standard entropy change", which is
  what a table gives (book-wide review of the openers, OS [028]).

**PC-875** — No change. The C7.10 solution is correct and uses the prompt's notation; the size of the nested
subscripts is typographic taste.

**PC-876** — Change. In the C24.7(a) solution, D(t) and dD/dt are a displayed set of lines with built-up fractions;
the results are unchanged.

**PC-877** — Change. The caption of Fig. 7.4 now says that each Henry guide is "drawn from the end where its
component's mole fraction is zero through that component's most dilute point", and the long description gives the
water guide as ending at pure ethanol with a slope of 2.5 against the water mole fraction.

**PC-878** — No change. Breaking a name at its en dash is ordinary typesetting, and every rebuild moves the breaks;
the HTML edition and the index give exact lookup.

**PC-879** — No change. The MathML tags and the HTML edition are correct; the order of the tilde in the PDF text layer
comes from the LaTeX tagging code, not the chapter source, and a copy-and-search quirk does not justify patching the
kernel's tagging for version 2.

**PC-880** — Change. The caption of Figure 24.5 now says that panel (a) shows the first 60 ms of the signal and that
panel (b) is the transform of the full 400 ms record, sampled every 10 µs; both numbers come from the script.

**PC-881** — No change. The sentence describes a single line, and the lines of Figure 24.6 (half-width 0.10a) are
resolved; no statement in the book is wrong.

**PC-882** — Change. The registry now holds the published slit geometry, 62 nm wide and 272 nm apart, read in Section 2
of the published article (the 50 nm and 280 nm came from the arXiv preprint). Every value that follows was
regenerated by the script: the fringe spacing is 184 µrad (was 179), the envelope's first zero about 810 µrad (was
about 1000), the central-fringe share 23% (was 18%), P13.26 gives 553 µrad and 544 nm, and C13.12 counts nine fringes
(was eleven). Figures 13.13 and 13.14, their data files and their long descriptions were rebuilt. Section 14.2 uses
only the 600 eV energy and is not affected.

**NEW-ch13-1** — Change (found in triage). The misconception box printed the authors' "2.3 × 10⁶ m" between
consecutive electrons next to its own speed of 1.45 × 10⁷ m s⁻¹ and a rate of one electron per second; it now prints
the computed spacing, about 1 × 10⁷ m (one figure, because the rate is only "about" one per second), at about one
detected electron per second.

**PC-883** — Change. Example 15.2 now asks for "the lower bound of 4 eV from the first measurement", as its answer
already treats it.

## Decisions and book-wide passes applied in Chapter 15

**D24 and PC-031** (guard digits; the Chapter 15 sites of PC-031). The scripts now carry full precision and round once,
with one guard digit where a printed step must reproduce the next. Printed values that change, last digit only unless
noted: P15.1 $E_2$ 6.00 → 6.02 eV, $\Delta E$ 4.50 → 4.51 eV, $\lambda$ 276 → 275 nm ($E_1$ shown as 1.504 eV); P15.7
$n$ 4.7 → 4.74 × 10⁹, relative gap 4.3 → 4.2 × 10⁻¹⁰, hump width 64 → 63 pm, humps per wavelength 5.9 → 6.0 × 10³;
Example 15.2 κ 11.5 → 11.46 and 10.2 → 10.25 nm⁻¹, factors 10 → 9.9 and 7.7 → 7.8, Your turn 3.2 → 3.1; P15.10 second
onset shown as 2.07 eV (2.1 eV), wavelength 590 → 600 nm; P15.12 electron fraction 7.2 → 7.1 × 10⁻⁴, hydrogen
fraction 2.3 × 10⁻¹³⁵ → about 10⁻¹³⁵ (with a width of two figures its first digit is not meaningful); P15.13
$E_\mathrm{a}/R$ 1058 → 1057 K and $\ln(k_2/k_1)$ 0.112 → 0.111 (factor 1.12 unchanged); C15.6(b) 13.30 → 13.31 and
12.43 → 12.44 (1/1.21 shown as 0.8264); P15.14 ν 6.70 → 6.69 × 10¹¹ Hz (ω shown as 4.206 × 10¹² s⁻¹); P15.16, P15.17 and P15.19 intermediate
products in the last digit only, final answers unchanged. In prose, the zero-point energy of H₂ is given to three
figures, 26.3 kJ mol⁻¹ (opener and Section 15.3), and that of iodine 1.28 kJ mol⁻¹; Table 15.3 keeps four.

**D47** (two conceptual items). New first item of Section 15.1: a particle in the state $n=2$ is never found at the
node, so how does it get from one half of the box to the other? The written answer explains that a stationary state
has no path to follow. New first item of Section 15.3: why a measured bond length in the ground state shows a spread,
and whether the spread is wider for H₂ or D₂.

**Book-wide passes 1 and 2** (serial comma and comma after introductory phrases). Applied in the chapter's prose,
captions, practice items, solutions, alt text and long descriptions, without changing any wording.

**PC-884** — Change. C22.13 now gives the five modes in three sentences (the two C–H stretches, the C≡C stretch, the
two bends), then the questions, which ask which bands can appear.

**PC-885** — Change. Item (d) of P20.28 (P20.26 in version 1) is split into short sentences: what to record, then
the two comparisons, the check for imaginary frequencies, and the record of error messages and of which numbers came
from the program. All five checks are kept.

**NEW-ch20-1** (triage) — Change. The Your turn of Example 20.4 asked for a molecule three times as large with the
basis-series slope; it now states the same assumption as the example ("if the slope of Figure 20.7 also holds for
it"), as described under PC-181.

**NEW-ch20-2** (triage) — Change. The long description of Figure 20.5 repeated "where the iteration stops" while the
figure plots rounds after it; it now says where an iteration with this tolerance would stop and that the later points
show the iteration converging further, as described under PC-179.

**NEW-ch20-3** (triage) — No change. Removing the photon wavelength under OS [116] leaves the key for 560 nm unused
in the section's script. It is kept, because an unused key does not affect the build, and neither the alt text nor
the long description of Figure 20.1 quoted it.

**PC-886** — Change. The opening of P16.12 is split into two sentences at the former colon: "This item uses a
classical model, not the quantum picture of a π electron. An electron on a benzene ring is treated as …". All givens
and both tasks are kept.

## Changes from the book-wide passes and decisions

- **D47** — Two conceptual items, each first in its section's practice group, with written answers: P16.1 asks why
  the angular momentum on a ring comes in whole multiples of ħ while a free particle on a line can have any momentum,
  and P16.17 asks what is wrong with picturing a molecule with J = 0 as a rod pointing in one fixed direction. The
  items after them renumber, so the item numbers above are those of version 2.
- **D23** — A comma after about thirty introductory phrases ("For l = 1, the length …", "By Eq. 16.11, this requires
  …"), in the text, the practice items, the answers, and one long description.
- **D24** — The opener gives the carbon monoxide line as 115 GHz instead of 115.2712 GHz; the In practice box keeps
  the full value for its comparison at the fourth digit.
- **D25** — "about 2,900 times larger" is now "2900".
- **Serial comma (OS [013])** — One list in the answer to P16.3.
- **Display line breaks** — The last chain of Derivation 16.1 no longer leaves a single factor alone on a line, and
  two short chains are set on one line. Y₂⁰ in Eq. 16.16 keeps its break, because on one line it is wider than a
  320 px phone screen.

**PC-887** — Change. P14.18 is split in two: the prepared state with its weights, then "Here ψ3s describes the ground
level and ψ3p the higher of the two 3p levels, 2.1044 eV above it (Section 13.3)."

**PC-888** — Change. The C25.6 premise is split into three sentences; both statements stay.

Related items from other chapters and book-wide decisions, applied here: PC-031 with D24 (guard digits; printed
results from unrounded values) at P25.3, Example 25.2, the Quick examples of 25.2 and 25.3, P25.8, P25.10–P25.14,
P25.19 (no printed change), P25.20, the Your turn of Example 25.4, C25.7 and C25.8; the last digit changes, for
example P25.13 0.923 → 0.924, P25.20 74.1 → 74.2 J/mol, the Your turn 0.5% → 0.4%, and the ortho mean of C25.8
at 77.35 K, 1419.0 → 1419.6 J/mol, which no longer lies below the J = 1 energy. PC-857 (Chapter 7): P25.14 now uses
the native lysozyme molar mass, 14,305.1 g/mol (2.375 × 10^−23 kg per molecule; Λ unchanged). OS [089] (Chapter 14):
"the Worked example" is now "Example 25.1" or "Example 25.4" in the text. OS [013] and D23 (book-wide passes 1
and 2): serial commas and commas after introductory phrases throughout the chapter, alt and long descriptions
included. D24 also makes the Quick example of 25.4 and the equipartition sentence use room temperature, 298 K,
instead of 298.15 K. For D8, Before you start now lists partial derivatives (Section 0.2), and the new Derivation
has a short Math note on them.

**PC-889** — Change. The hint of P14.20(b) is now four short sentences in the same order (factor; integrate by parts;
the antiderivative; "Finally, use the area …"). The givens are unchanged.

Not raised by a reviewer, and the book-wide passes:

- **NEW-ch14-1** (triage) — Section 14.3 typed the year of Schrödinger's papers by hand; it now comes from the
  registry through `\val{s141-year}`.
- **D47** — Two conceptual items with written answers, first in their groups: new P14.1 (v2; why moving the zero of
  potential energy changes no prediction of position) and new P14.8 (v2; why a probability density can exceed 1 and
  depends on the unit of length). The practice items renumber; references are automatic.
- **Book-wide passes** — Serial commas, both titles included ("Wavefunctions, operators, and measurement";
  "Uncertainty, the postulates, and Dirac notation"); commas after introductory phrases (D23); the four-digit counts
  6871 and 6830 without a comma (D25); in P14.13 the expected counts now carry the unrounded probability (PC-031,
  D24), with the printed 4.6 and 460 unchanged.

**PC-890** — Change. P24.13 now says that the D₂O shifts are "referenced to DSS, the water-soluble counterpart of
TMS", and the registry condition of the source records the DSS reference, as its Experimental Section states. The
shifts and the solution are unchanged.

**PC-891** (a Chapter 26 item that names a Chapter 2 solution) — The solution of C2.8(b) held the chain
"$q/n=\Delta U/n=C_{V,\mathrm{m}}\Delta T=\ldots$" in one piece of math, which widened the HTML page beyond 320 px. It
is now split at its relation signs, as the book does elsewhere; the printed text is the same.

**PC-892** — Change, in the registry only. The second author is now M. Fujita, checked against the Crossref record of
the DOI. The conditions now record that the ThermoML file encodes 101.3 kPa and a visual method while you report laser
light scattering at the mixture's saturation pressure in the article, and that the critical point is marked separately;
the entry quotes your
report rather than the article. No printed number changes.

## Changes not requested

**NEW-ch07-1** — All five Common misconception boxes opened "Many students", against the rule of November 13
(`style_guide.md` §9). They now open "Some students picture …", "It is tempting to take …", "A common expectation is
that …", "A common reading of an azeotrope is that …" and "It is easy to assume that …".

**NEW-ch07-2** — Part of OS [055]: the clause of Section 7.1 that said the mole fraction is "written with $x$ for a
liquid" is gone, because Chapter 1 writes $x_\mathrm{B}$ for gases.

**D47** — Two conceptual practice items with written answers now open the practice groups of Sections 7.3 and 7.4: why
a solute lowers the freezing point of water far more than it raises the boiling point (from the plot of chemical
potential against temperature), and why more plates cannot take a distillation past the azeotrope and what a feed
richer in ethanol does. Each answer is under about 60 words and prints no number.

**D24 and PC-031** — The five scripts now carry full precision and round once, for printing, while data that a prompt
or the text states (water's $K_\mathrm{f}$ and $K_\mathrm{b}$, $A_\mathrm{DH}=0.510$, the tabulated $K_\mathrm{H}$,
given vapor pressures and molar masses) are used as stated. This settles the Chapter 7 sites of PC-031: the vapor over
the 360 K liquid (0.718 → 0.717), Example 7.5's Your turn (0.86% → 0.83%), P7.8 (0.0436 → 0.0437), P7.10 (0.46 →
0.47 and 0.63 → 0.64 mg/L), P7.13 (5.15 → 5.14), P7.14 (0.0980 → 0.0978 mol/kg, 0.501 → 0.500 K), P7.16 (78.3 → 78.6 g),
P7.20 (0.459 → 0.458) and P7.26 (2.00 → 1.99), and some thirty further last-digit changes (47 printed values in all,
including the lysozyme values of PC-857), each listed in the changelog; P7.11, C7.9 (eight plates) and the other
answers you checked keep their printed values. In a worked step the shown intermediates are now rounded results of an
unrounded chain, so in about twenty steps the arithmetic of the printed operands no longer gives the printed result
in its last digit: Example 7.1 140.0 + 439.1 = 579.2 mL (579.1); P7.1 38.86 × 17.91 = 695.9 (696.0); P7.2
1073.89 − 1062.16 = 11.72 (11.73); Example 7.2 4.8 × 10⁻⁶ × 55.34 = 2.65 × 10⁻⁴ (2.66), and "2% above" 8.26 for the
estimate 8.5 (2.9% from the printed numbers); P7.8 0.0437 (0.0436); C7.4 34.2 (34.3); P7.15 0.176 (0.175); P7.16
1.34 × 58.443 = 78.6 g (78.3 g, the largest gap); C7.7 25.9 × 1.39 = 35.9 bar (36.0); Example 7.4
0.346 × 1.653/1.01325 = 0.565 (0.564); P7.20 0.458 (0.459); C7.9 891 (892); the 7.5 lead 0.753/0.819 = 0.920
(0.919); Example 7.5 1.0% (1.1%) and 10^−0.177 = 0.666 (0.665), its Your turn 0.83% (0.86%); P7.26 0.486 and 0.846
(0.487, 0.847); P7.30 0.591 (0.592); C7.12 0.0721 (0.0719). Every printed result is the unrounded value rounded
once, as the rule implies; if you prefer, the shown intermediates could carry one guard digit (morning list). In running prose, the lead and the chapter opener now give the freezing point of seawater as −1.92 °C
(271.23 K) instead of −1.922 °C (271.228 K), and five sentences of Section 7.2 write 298 K where the standard
temperature is not the point.

**D23 and OS [013]** — About ninety sentences of the chapter, its prompts and its solutions gained the comma after an
introductory phrase of four or more words or one ending in a symbol or number ("At $x_\mathrm{B}=0.30$, the fit …",
"In 1887, Jacobus van 't Hoff …"), and three lists gained the serial comma. No chapter or section title of Chapter 7
needed one.

**PC-893** — Deferred. The registry note on F + H₂ (JPL note E118) is a registry wording item outside the printed
text. The 10 MB JPL evaluation could not be opened in this run to check the wording against p. 244, and the registry
is changed only with a checked source; the entry is left for the registry check.

## Changes not requested

**D47 (OS [151])** — Two conceptual items, answered in words, open the practice groups of 11.1 and 11.3. The first
asks why the steric factor of OH with methane is far smaller than that of F with methane (answer: orientation, the
oxygen end meeting a C–H bond nearly end-on). The second asks why a closed vial of the BZ reaction
stops oscillating while a flow reactor need not (answer: the second law in a closed system; an open system held far
from equilibrium).

**PC-894** — Deferred. The wording "measured at room temperature, which the source does not give as a number" needs a
look at the Methods of Swaminathan et al. (1997); the PubMed Central scan of that page could not be read here. Until
it is checked, P12.12 keeps "the temperature of the measurement is not stated", and the question is on the morning
list. Both assumed temperatures stay in any case.

## Changes not requested

**NEW-ch12-1** — The In practice box opened "Every cell of an animal consumes oxygen", which is not true of mammalian
red blood cells, which have no mitochondria. It now opens "Most cells of an animal consume oxygen", together with
PC-671.

**D47** — Two conceptual practice items, answered in words, open the practice groups of the two sections. P12.1 asks
whether the self-diffusion coefficient and the viscosity of argon in a sealed vessel rise, fall, or stay the same when
it is heated, and why the answer for $D$ differs from the $T^{3/2}$ of the text (both rise as $T^{1/2}$, because the
mean free path stays fixed at constant density). P12.10 asks how the diffusion-controlled rate constant of two equal
solutes changes when both are twice as large (it stays the same, because the slower diffusion and the larger target
cancel). The later practice items are renumbered accordingly.

**D24** — Precision. (a) The two compute scripts no longer feed printed, rounded values into later steps; they carry
full precision and round once. Where a shown step would then no longer reproduce its result from the printed
inputs, the step now prints one more figure. Five printed results change: in the In practice box "Argon between the
panes", the argon flux 22.1 → 22.2 W m⁻²; the predicted helium-to-nitrogen conductivity factor 3.52 → 3.5 (two
figures, which the three printed factors reproduce); the waiting time of one B molecule 0.14 → 0.13 µs, with
$k_\mathrm{d}[\mathrm{A}]$ now printed as 7.43 × 10⁶ s⁻¹ (was 7.4 × 10⁶); the time for GFP to cross a 10 µm cell in
cytoplasm 1.9 → 1.8 s (also in the long description of Fig. 12.4; the text says "about", and 0.57 s × 3.2 gives the
same); and, in P12.14(b), the reacting fraction of encounters 4.8 → 4.7 × 10⁻¹⁴, with $RT$ and $8RT/3\eta$ now shown
as 2520.5 J mol⁻¹ and 8.423 × 10⁹ L mol⁻¹ s⁻¹ (the guard-digit site of PC-031 in this chapter; "one in 2.1 × 10¹³"
is unchanged). Two unprinted intermediates of the Your turn of Example 12.1 also change. Values that a problem gives
as its data stay its inputs. (b) Where 298.15 K only named the condition of tabulated data, the prose
now says 298 K: the lead, the viscosity of nitrogen, the In practice box, the compression of nitrogen, and the caption
of Fig. 12.1 in Section 12.1 with its practice items, and the mean speed and viscosity of water in Section 12.2.
298.15 K stays where a calculation on the page uses it (for example $RT$ for $k_\mathrm{d}$).

**D23, OS [013]** — Commas after introductory phrases of four or more words or ending in a symbol or number, in 28
sentences of the text, the practice items, and the solutions ("At 50 bar, the mean free path …"), and the serial comma
in the chapter title, now "Diffusion, viscosity, and heat flow".

**PC-895** (should-fix) — Change. The syringe paragraph is rewritten. Viewed across the barrel, the gas is darker
after the push than before, once it is back at room temperature; part of the NO₂ has combined into N₂O₄, but the
remaining brown molecules are crowded into a smaller volume. The step at frozen composition cannot be seen,
because the chemical adjustment is over within microseconds, and the fading seen after a quick push comes from
cooling, because the compression warms the gas and more N₂O₄ forms as it returns to room temperature. The thought
experiment before it stays.

## Items owned by other chapters, applied here

**PC-896** — Change. The link to the book's start page is now `index.html` instead of "./", which opened a directory
listing when the HTML edition is read from a downloaded folder.

## Changes not requested by either review

- D26 (pass 11), marked sites (bookwide): The 28 sites the tool marks "check" (a number over a number and symbols) are all quotients by their context (Stokes friction 1/(6πηr_A), Gaussian 1/(2σ²), lifetime width 1/(2πτ), 1/(2x_e), (2/(5N))^{1/2} …): written `1/(2\pi\tau)`; none is a product (1/2)x
- D26 (pass 11) (bookwide): The ratio of two integrals, `…\mathrm{d}E/\int_0^\infty E\,\mathrm{e}^{-E/RT}\,\mathrm{d}E` → denominator in `\bigl(…\bigr)` (the tool stops at the thin space and would have grouped only `\int_0^\infty E`)
- D26 (pass 11), not changed (bookwide): 23 tool sites left alone: the denominator is one factor that the tokenizer splits (`1/\tilde\nu`, `1/\sqrt2`, `a/\lvert z\rvert`, `\tilde{B}_\mathrm{e}(\mathrm{HCl})`, `\gamma(\isotope{1}{H})`, `\isotope{16}{O}`); grouping `\lvert z` would have broken the bars
- NEW-bm-8 (infra log item 10), 320 px (bookwide): Eq. 23.9 `\Phi=\frac{n(\text{reactant used or product formed})}{n_\mathrm{ph}}` → `\Phi=\frac{n}{n_\mathrm{ph}}`, "where $n$ is the amount of reactant used or product formed and $n_\mathrm{ph}$ is the amount of photons absorbed, both in moles" (the display was wider than a 320 px screen)
- D27, build flag B1 (ch10, ch23) (bookwide): The cell of a mechanism step label ("(1, −1), fast") gets class `steplabel`, `padding-left: 2em`
- D8 (bookwide): Decision 3 ("no Lagrange multipliers anywhere in Part V") kept and followed by "Reversed by D8 (OS, 2026-11-21): Section 25.1 now has an optional Derivation box … with Lagrange multipliers (α and β) …; the reservoir route stays the main line, and a challenge part repeats the result with the multipliers."
- D26 ripple, 320 px (bookwide): The inline chain `$(RT/(zF))\ln Q=(RT\ln10/(zF))\log_{10}Q$`, 9 px wider than a 320 px screen once its denominators were grouped, split at the equals sign: `$(RT/(zF))\ln Q$ ${}=(RT\ln10/(zF))\log_{10}Q$` (formatting.md, 320 px rule)
- OS 2026-11-22 (bragg): New values `s134-br-2th` 31.7, `s134-br-th` 15.85, `s134-br-sin` 0.2731 (guard digit in the shown step, D24), `s134-br-d` 0.282; asserts that the shown step and a/2 of the lattice constant give the same 0.282 nm and that the history statement holds the three wordings used; alt text `s134-fb-alt` (112 characters) and long description `s134-fb-long`. All other values of the section unchanged (compute/out diff: additions only)
- D23 pass 2 (ch00): Comma after an introductory phrase: "Since 2019," "For energies in chemistry," "Written as 2.00×10⁵ Pa," "From 1889," "In the same way," "From 1971 to 2019," "Since 2019," "At 1000 K,"
- D23 pass 2 (ch00): C0.1(b) "In 2019 the new kilogram" → "In 2019, the new kilogram"
- D23 pass 2 (ch00): "with ν = c/λ it is Eq. 0.2" → "with ν = c/λ, it is Eq. 0.2"
- D23 pass 2 (ch00): Comma after an introductory phrase: "After 1.50 s," "curve at 4.0 h," "For an ideal gas at constant temperature," "In the same way," "For the decaying sample," "For the base 10," "At the smaller volumes," "With k = 0.347 h⁻¹," "On a logarithmic axis," "For iodine-131,"
- D24 pass 8 (ch00): Nitrogen in the chain-rule example: s02-ch-M 0.0280134 → 0.0280 kg mol⁻¹ (three figures in prose, formatting §7); v_rms 517 m/s still from the unrounded molar mass
- D47 (ch00): New conceptual item prc-ch00-clc-concept, first in the 0.2 group (v2 P0.7): two vials of iodine-131, one with ten times the nuclei; why ten times the decays per day but the same half-life. Written answer (54 words), no script function
- D23 pass 2 (ch00): "(b) Along the same curve," "(c) Up to one half-life," "(d) Beyond a time t₁," "At r_min,"
- D23 pass 2 (ch00): Comma after an introductory phrase: "Yet for nitrogen at 1 bar and 300 K," "In 1890," "With a disk 6 mm across hung from a balance," "near any point x₀," "For a small drop in pressure," "For small x," "For eˣ ≈ 1 + x," "For ln(1 + x) ≈ x," "For sin θ ≈ θ,"
- D47 (ch00): New conceptual item prc-ch00-est-concept, first in the 0.3 group (v2 P0.14): a reaction known to take longer than 1 s and less than a day; why the arithmetic mean (43,200 s) is a poor estimate and the geometric mean (290 s, about 5 minutes) a better one. Written answer (59 words); its bounds and means come from ch00_03.py (keys s03-cq-lo, s03-cq-hi, s03-cq-am, s03-cq-gm, s03-cq-gmmin)
- D23 pass 2 (ch00): P0.14 (v1) "In one of his trials Rayleigh spread" → "In one of his trials, Rayleigh spread"
- D23, flags S6–S9, S19 (ch00): More introductory commas: "To multiply two numbers in scientific notation, we"; "For hc/(N_Aλ), the units are"; "For N_Ahν, they are"; "in each small step dV, it does"; "At a distance r, they attract"; "As a fraction of the starting number, this is"; "With k = ln2/t½, the area is"; "For t½ = 1.8 h, it is"; "for 2.0 h, it is"
- D32, flag S1 (ch00): "Unit conversions and powers of ten (Section 0.1) are the only tools such an estimate needs" → "…are all the tools the next example needs" (the new subsection teaches more tools)
- D32, flags S2, S5, S14 (ch00): In "Tools for estimates": "Section 0.2 bounded the work … before it evaluated the integral" → "In Section 0.2, we bounded the work … before evaluating the integral"; "10 to 100 fs" → "10–100 fs"; "Bounds this far apart are uncertain by factors, and the geometric mean is their midpoint on a logarithmic scale" → "When the bounds lie this far apart, the answer is uncertain by a factor rather than by an amount, and the geometric mean is the midpoint of the bounds on a logarithmic scale"
- D47, flags S2, S12 (ch00): prc-ch00-est-concept answer: ", so it all but ignores the lower bound" dropped; "Bounds this far apart are uncertain by factors, not by amounts" → "With bounds this far apart, the time is uncertain by a factor, not by an amount" (about 52 words)
- D24, flag S18 (ch00): C0.2(c): "= 2.464 mol, where kJ/(kJ mol⁻¹) = mol, with a fourth figure kept for the next step" → "= 2.464 mol, kept to a fourth figure for the next step, where kJ/(kJ mol⁻¹) = mol"
- D24 (pass 8) (ch01): "1 Torr is 133.322 Pa" → "133 Pa" (three figures in prose; the argument "close to 1 mmHg" needs no more)
- D23 (pass 2) (ch01): commas after introductory phrases that end in a symbol or number or have four or more words ("Until 2019, the gas constant"; "At constant $n$ and $T$, the right-hand side"; "At constant $n$ and $p$, the volume"; "…and at constant $p$ and $T$, it is"; "At constant $n$ and $V$, the pressure"; "…and the same pressure, the molar volume"; "…of laboratory size, the pressure"; "In SI units, $p=$")
- D24 (pass 8) (ch01): Table 1.2 note: viscosity "at 298.15 K" → "at 298 K" (the standard temperature is not what matters there)
- D23 (pass 2) (ch01): commas after introductory phrases ending in a number, a symbol or a figure reference, or of four or more words ("At 300 K and 1.00 bar, its mean speed"; "At 300 K, this is"; "…and at 300 K, $RT=$"; "With $v_2=\infty$, the area"; "In Figure 1.3, the area"; "For $v>0$, the factor"; "In a time $\Delta t$, it sweeps"; Fig. 1.4 caption "In the time $\Delta t$, it sweeps"; solutions "At $2v_\mathrm{mp}$, the exponent is 4, and at $v_\mathrm{mp}$, it is 1"; "With $\mathrm{e}^{-3}=…$, the ratio"; "At $v_\mathrm{mp}/2$, the exponent"; "In a sealed rigid flask, $N/V$"; "At any lower pressure, a molecule")
- D47 (ch01): new conceptual item `prc-ch01-spd-concept`, first in the Section 1.2 group: helium and carbon dioxide at one temperature, same mean kinetic energy, different mean speeds; written answer of 55 words, no numbers. Practice items P1.7–P1.12 become P1.8–P1.13
- NEW-ch01-1 (ch01): Common misconception opener: "Many students conclude that a gas whose compression factor equals 1 behaves as an ideal gas at that pressure." → "A common reading of a compression factor of 1 is that the gas behaves as an ideal gas at that pressure." (style guide §9)
- D23 (pass 2) (ch01): commas after introductory phrases ("At still shorter distances, the electron clouds"; "At a given pressure, the gas hence packs"; "For $x=0.1$, the function"; "At the pressures of practical gas storage, the truncated series"; "For helium and hydrogen, $B$ is"; "At the Boyle temperature, the initial slope"; "…at several hundred bar, the repulsions win"; P1.15 "At 320 K and 75 bar, the amount density"; C1.5 "At 200 K, the amount density"; C1.5(c) "At the middle density, the line"; C1.6(d) "At 300 K, nitrogen")
- D47 (ch01): new conceptual item `prc-ch01-rea-concept`, first in the Section 1.3 group: why "attractions slow the molecules before they reach the wall" is wrong; written answer of 58 words, no numbers. Practice items P1.13–P1.17 become P1.15–P1.19
- D24 (pass 8) (ch01): Tc in running prose to three figures: lead "304.13 K for carbon dioxide and 126.19 K for nitrogen" → "304 K … 126 K"; misconception box "126.19 K" → "126 K" (keys `s14-co2-Tc`, `s14-n2-Tc`, used only there). Table 1.4 keeps 304.13 and 126.19
- D24 (pass 8) (ch01): water after Eq. 1.27: "a = 5.5350 … becomes critical at 647.10 K" → "a = 5.5 … at 647 K" (new keys `s14-h2o-a-r`, `s14-h2o-Tc-r`; a to two figures because 5.53, the correct three-figure value of 5.53496, would read as a misprint beside the table's 5.5350)
- NEW-ch01-1 (ch01): Common misconception opener: "Many students expect that …" → "Some students expect that …"
- D23 (pass 2) (ch01): commas after introductory phrases ("In Eq. 1.25, the free volume"; "At 330 K, the pressure"; "At 270 K, it falls"; "Between the minimum and the maximum, the pressure"; "Above $T_\mathrm{c}$, no isotherm"; "To locate the critical point, we need"; "On the critical isotherm, the maximum"; "At constant $T$, we differentiate"; "In the first term, the rule"; "With $\Vm=3b$, the first equation"; "Above $T_\mathrm{c}$, the cubic"; "…of the loop, it has three"; "…with $x=…$, the cubic reads"; "At $x=0.05$, the left side … at the ideal-gas value $x=0.266$, it is"; "After 12 such steps, the interval"; "At this reduced temperature, the compression factors"; solutions "At 300 K, that leaves"; "For $\Vm>0$, the first derivative"; "By the principle of corresponding states, its compression factor")
- D23 (pass 2), fix editor (ch01): commas missed in the first pass (style flags S4–S8): "On the summit of Mount Everest, the air pressure"; Math note "At a peak of a smooth curve, the tangent"; "In the virial expansion, the small quantity"; C1.2 "By Eq. 1.6, each partial pressure"; Fig. 1.10 long description "(the lower band), Z falls" and "(the upper band), Z stays"
- D23 (pass 2) (ch02): "For an isolated system, $q=0$ …"; "For a system inside adiabatic walls, $q=0$ …"; "On the hot plate, the same energy enters as heat"
- D23 (pass 2) (ch02): P2.4: "On path 1, it absorbs …"; "On path 2, it absorbs …"
- NEW-ch02-1 (ch02): Misconception opener "Many students expect that a gas …" → "It is tempting to think that a gas …"
- D23 (pass 2) (ch02): Commas after introductory phrases: "By Eq. 2.3, the work is"; "In the limit of infinitely many infinitesimal steps, the staircase"; "For the gas behind the piston, that variable"; "For an ideal gas at constant n and T, that curve"; "In a definite integral, any constant"; "In the limit V_f = V_i, the logarithm"; "In the reversible expansion, the gas absorbs"; "For the one-step expansion, the area"; "In Figure 2.5, one step delivers"; "Physically, on the reversible path, the gas pushes"
- D47 (ch02): New conceptual item prc-ch02-con-paths, first in the 2.2 group: "(Concept) Two identical samples of an ideal gas … expand … one reversibly and one in a single step … State which of ΔU, q, and w are the same …", with a written answer of about 65 words (no script function; "starts and ends at the bath temperature" after science flag S3, D23 commas after style flag S3). The later practice items of the chapter are renumbered by one (P2.7 → P2.8 and so on), and those of 2.3–2.5 by two
- D23 (pass 2) (ch02): C2.3(b): "For the three steps, 1 − p_f/p_i is …"
- D23 (pass 2) (ch02): "On a straight line, the slope"; "Between two states at the same pressure, its change"; "For an ideal gas, the difference"; "Between 300 K and 1000 K, the molar heat capacity"; "In a step dT, the enthalpy"; "With the polynomial of Eq. 2.12, the integral"; "Between the limits a and b, each result"; "For the temperatures of this example, τ_i = …"
- NEW-ch02-1 (ch02): Misconception opener "Many students picture enthalpy as the heat that a substance contains" → "A common reading of enthalpy is that it is the heat a substance contains"
- D47 (ch02): New conceptual item prc-ch02-con-cpcv, first in the 2.3 group: "(Concept) A helium atom stores energy only in its translation, while a carbon dioxide molecule also rotates and vibrates. … both nevertheless have C_p,m − C_V,m = R. Explain why …", with a written answer of about 56 words (shortened after style flag S6)
- D23 (pass 2) (ch02): "For a monatomic ideal gas, C_V,m = …"; "For an ideal gas, C_V,m = …"; "In the rigid container, all the heat raises U"
- D23 (pass 2) (ch02): "With q = 0, the first law reduces"; "With p = nRT/V from the ideal gas law, this becomes"; "In the limit of an infinite heat capacity, the exponent"; "In the same way, we can eliminate"; "In Figure 2.8, an adiabat and an isotherm"
- NEW-ch02-1 (ch02): Misconception opener "Many students expect the temperature …" → "Some students expect the temperature …"
- D23 (pass 2) (ch02): "(a) For an ideal gas, C_p,m = …"; "(c) For a monatomic gas, R/C_V,m = 2/3"; "For a monatomic ideal gas, R/C_V,m = 2/3"
- D23 (pass 2) (ch02): Key idea: "In a real substance U and H depend …" → "In a real substance, U and H depend …". Ripple: chapter summary (generated)
- D23 (pass 2) (ch02): Commas after introductory phrases: "On the mountain of Section 2.1, the altitude"; "For U, the steps are"; "In an ideal gas, there are no such forces"; "For an ideal gas, both coefficients"; "At 298.15 K and 1 bar, these are"; "with x = p, y = T, and z = V, it is Eq. 2.23"; "With the total differential of U, we can"; "For an ideal gas, π_T = 0, and the two slopes"; "For an ideal gas, π_T = 0 and αV = …"; "For an ideal gas, H = U + nRT depends"; "In a throttling experiment, a gas flows"; "On the upstream side, the gas volume"; "On the downstream side, the gas volume"; "With q = 0, the first law"; "With x = H, y = p, and z = T, it gives"; "For an ideal gas, the left side"; "At 1 bar, it is 607 K for nitrogen"
- NEW-ch02-1 (ch02): Misconception opener "Many students expect every gas to cool when it expands through a valve." → "It is easy to assume that every gas cools when it expands through a valve."
- NEW-ch02-1 (ch02_s1): Common misconception box: "Many students picture a hot object …" → "Some students picture a hot object …" (style guide §9, formatting §5; the rule of 2026-11-13 came after Chapter 2 was drafted)
- D23 (pass 2) (ch03): Comma after an introductory phrase: "In the same way, the …"; "At the triple point of water, the sum …"; "In the combustion of methane, ν…"; "For the combustion of methane, Δν_g …"; "At constant T and p, a change …"
- NEW-ch03-1 (ch03): Misconception opener "Many students take …" → "Some students take …"
- D47 (ch03): New conceptual item `prc-ch03-trn-concept` (why a standard reaction enthalpy is well defined though no process runs between standard states), written answer of about 57 words, no script function. Practice items of 3.1 renumber by one (P3.1 → P3.2 …); all references are `\ref`
- D23 (pass 2) (ch03): "…→ H₂O(l) the standard reaction enthalpy" → "…→ H₂O(l), the standard reaction enthalpy"
- D23 (pass 2) (ch03): "Over 24.0 h = 8.64 × 10⁴ s the heat leaks in" → "…s, the heat leaks in"
- D23 (pass 2) (ch03): "In the first stage, the reactants …"; "In the second stage, ν_B moles …"; "(Figure 3.2), the stoichiometric numbers …"; "In an engine or a furnace, it leaves as vapor"; "By Eq. 3.6, its enthalpy change …"
- D24 (pass 8) (ch03): "weighing only 2.01588 g" → "weighing only 2.02 g" (new key `s32-M-h2-prose`, three figures; the six-figure molar mass stays in the Method lines that calculate with it)
- NEW-ch03-1 (ch03): Misconception opener "Many students believe that breaking …" → "It is tempting to think that breaking …"
- D23 (pass 2) (ch03): Commas after introductory phrases: "In a rigid, insulated calorimeter, no heat …"; "In an electrical calibration, a heater …"; "In a bomb calorimeter (Figure 3.4), a pressed pellet …"; caption "In a bomb calorimeter, the sample burns …"; "At 298.15 K, the product RT …"; "On the first route, …" / "On the second route, …"; "Over a wider range, each heat capacity …"; "At 298.15 K, the reaction enthalpy is"; "On the first piece, τ …" / "On the second piece, τ …"; "For the ammonia synthesis, it misses …"; "For the vaporization of water, this difference …"
- D24 (pass 8) (ch03): "usually close to 298.15 K" → "usually close to room temperature, 298 K" (new key `s33-T0-room`); the other 298.15 K in the chapter mark the standard temperature and stay
- NEW-ch03-1 (ch03): Misconception opener "Many students take the heat measured in a bomb calorimeter to be the enthalpy of combustion." → "A common reading of a bomb-calorimeter measurement is that the heat it records is the enthalpy of combustion." (style flag Y4 replaced a first wording)
- D47 (ch03): New conceptual item `prc-ch03-cal-concept` (how two reaction enthalpies with equal values but different Δ_rC_p° change on warming), written answer of about 60 words, no script function. The prompt names the temperature as 298.15 K through `s33-T0` (first "the temperature of the tables", style flag Y12), and the answer has the D23 comma "In the first reaction, the products …" (style flag Y7). Practice items of 3.3 renumber by one
- D23 (pass 2) (ch03): "(a) At 1.00 K per minute each kelvin …" → "(a) At 1.00 K per minute, each kelvin …"
- D23 (pass 2) (ch03): P3.11(a): "For HCl(g) → H(g) + Cl(g) it is" → "…Cl(g), it is" (missed in the first pass; style flag Y8)
- NEW-ch04-1 (ch04): Box opener "Many students picture entropy as disorder" → "Some students picture entropy as disorder" (style guide §9)
- NEW-ch04-1 (ch04): "Many students expect that the entropy of a system must increase …" → "It is tempting to think that the entropy of a system must increase …"
- NEW-ch04-1 (ch04): "Many students expect that a better engine design …" → "Some students expect that a better engine design …" (openers in the chapter: Some students picture / It is tempting to think / Some students expect / A common reading of)
- NEW-ch04-2, D25 (ch04): Table 4.1 "1,000" → "1000"
- NEW-ch04-2, D25 (ch04): `s44-vol-ratio` "1,400" → "1400" (ch04_04.tex:300)
- NEW-ch04-2, D25 (ch04): `s43-fl-btu` "3,412" → "3412" (C4.6, ch04_03_practice.tex:46–47)
- NEW-ch04-2, D25 (ch04): `s43-p1-gas-rate` "7,781" → "7781" (C4.6)
- D47 (ch04): New conceptual item, first in the 4.1 group: `prc-ch04-spo-ink` (ink spreads but never gathers; explain with microstates). All later P numbers of Chapter 4 shift by one (by two from 4.4 on); every reference goes through `\ref`, and no text names a P number
- D47 (ch04): Written answer to `prc-ch04-spo-ink` (61 words), before the solution of `prc-ch04-spo-six`
- D47 (ch04): New conceptual item, first in the 4.4 group: `prc-ch04-thl-zero` (why elements have zero formation enthalpies but positive standard molar entropies)
- D47 (ch04): Written answer to `prc-ch04-thl-zero` (57 words; the temperature through `\val{s44-T}`)
- D23 (ch04): Comma after an introductory phrase of four or more words or ending in a symbol or number ("For an ideal gas, the …", "For $N=4$ and 10, this …", "When $T_\mathrm{hot}>T_\mathrm{cold}$, every …"); 18 sites
- D23 (ch04): "At 37 °C, the temperature is …"; "As the water evaporates, its molecules …"
- D23 (ch04): Same rule; 15 sites ("On path A, …; on path B, …" counted once)
- D23 (ch04): "By the first law, the kitchen …"; "By the first law, the engine …"
- D23 (ch04): (the D23 site inside the Math note on logarithms, listed above) "For a product of $N$ equal factors, the rule gives"
- D23 (ch04): (inside the solution `prc-ch04-spo-towel`, listed above) "As the water evaporates, its molecules"
- D23 (ch04): (inside derivation `der-ch04-ent-tv`, listed above) "In the first step, …", "In the second step, …"
- D23 (ch04): (inside example `ex-ch04-ent-ice`, listed above) "For $n=\SI{…}{\mole}$, the heat capacities"
- D23 (ch04): (inside example `ex-ch04-car-plant`, listed above) "For each megajoule of electricity, it takes in"
- D23 (ch04): (inside the In practice box 'Heating a house with a heat pump', listed above) "With the ground at … (… K), the limit rises"
- D23 (ch04): (fix editor, style flag Y2) "By Eq. 4.12, it turns a boiling point …"
- D23 (ch04): (fix editor, Y2) "By Eq. 4.1, the gas does the net work"
- D23 (ch04): (fix editor, Y2) C4.6(b) "In 2025, the gas-fired plants"; :57 C4.7(b) "Over the whole process, the"
- D23 (ch04): (fix editor, Y2) P4.24 "At 20 K, crystalline n-heptane"; :59 C4.9 "At 298.15 K, the standard molar heat capacities"
- D23 (ch04): (fix editor, Y2) "(b) On the reversible isotherm, ΔU = 0"; :99 "(b) Along the same path, the"; :147 "With the coefficients for carbon dioxide, the"
- D23 (ch04): (fix editor, Y2) "By Eq. 4.17, the limits"; :71 "(c) With the ice as a cold reservoir, the"; :95 "(b) With ΔS_tot = 0, the"
- D23 (ch04): (fix editor, Y2) "(b) With a constant Δr Cp°, the"
- D23 (ch04): (fix editor, Y2) the D23 commas above fall inside the items and solutions `chl-ch04-ent-co2`, `chl-ch04-ent-supercool`, `chl-ch04-thl-hot` and `prc-ch04-car-ship`
- D23 (ch05): "For an ideal gas $pV=nRT$, so" → "For an ideal gas, $pV=nRT$, so"
- D23 (ch05): "At constant temperature and pressure it obeys" → "…pressure, it obeys"
- D23 (ch05): der-ch05-gib-criteria: "For the Gibbs energy we split" → "For the Gibbs energy, we split"
- D23 (ch05): ex-ch05-gib-lime: "In C4.x the standard molar entropies" → "In C4.x, the standard molar entropies"
- NEW-ch05-1 (ch05): misconception opener "Many students read a negative ΔrG° as …" → "It is tempting to read a negative ΔrG° as …"
- D47 (ch05): new conceptual item prc-ch05-gib-concept, first in the 5.1 group: why the hydrogen cell's work limit falls short of its heat of combustion while glucose's exceeds the heat of its own combustion (wording fixed by the fix step, style flag S1)
- D47 (ch05): written answer of prc-ch05-gib-concept (58 words, no numbers)
- D23 (ch05): "For an infinitesimal change the first law" → "…change, the first law"; "On a reversible path the work" → "…path, the work"
- D23 (ch05): "On a reversible path $T\,dS$ is the heat" and "On an irreversible path the Clausius inequality" get commas
- D23 (ch05): "For an ideal gas, $(\partial p/\partial T)_V=nR/V$" and "With a Maxwell relation, it follows"
- D23 (ch05): "At 4.00 mol/L, its measured slope"; "Near the critical point, a single constant"
- D23 (ch05): "For liquid water at 298.15 K, the molar difference"
- NEW-ch05-1 (ch05): misconception opener "Many students take the internal pressure of a liquid to be the pressure that …" → "It is easy to mistake the internal pressure of a liquid for the pressure that …" (fix: first written "is often taken to be", style flag S4)
- D23 (ch05): "In a molecular picture, the thermal motion"
- D23 (ch05): "Between the two temperatures, B is already positive"
- D23 (ch05): chl-ch05-max-isochore: "For carbon dioxide at 2.00 mol/L, the corresponding pressures"
- D23 (ch05): prc-ch05-max-free "With $p=nRT/V$, the integral"; prc-ch05-max-vdwenergy "On the reversible isothermal path, the heat"
- NEW-ch05-1 (ch05): misconception opener "Many students expect" → "Some students expect"
- D23 (ch05): "With $p^\circ=1$ bar, the ratio"; "At 1 bar, a diamond survives"
- D23 (ch05): "With a constant enthalpy, the equation"; "At 400 K, the constant-enthalpy estimate"
- D47 (ch05): new conceptual item prc-ch05-gtp-concept, first in the 5.3 group: why standard Gibbs energies of liquids and solids need no pressure correction in the laboratory and those of gases do
- D47 (ch05): written answer of prc-ch05-gtp-concept (about 60 words; its three numbers through \val: s53-dGbar-w, s53-ratio-bar, s53-dGbar-id)
- D23 (ch05): prc-ch05-gtp-slope: "Over the same step, 1/T falls by"
- D23 (ch05): "At a fixed temperature and pressure, every mole"
- D23 (ch05): "For an ideal gas, the chemical potential follows"; "For a single pure gas at one temperature, the fugacity"
- D23 (ch05): der-ch05-fug-lnphi: "For an ideal gas at the same temperature, the same step gives"
- D23 (ch05): "Up to 100 bar, the dashed line"; ex-ch05-fug-methane "For the stretch from 0 to 1 bar, it is"
- D23 (ch05): "Near p°, it is small"; "At the tens of bar of a gas cylinder, it reaches"
- NEW-ch05-1 (ch05): misconception opener "Many students take fugacity to be a correction factor" → "A common reading of fugacity is that it is a correction factor" ("that it is" added by the fix step, style flag S5)
- D23 (ch05): In practice 'Hydrogen for fuel-cell vehicles': "At 600 bar and 300 K, hydrogen has"
- D23 (fix) (ch05): Key idea sec-ch05-gibbs: "At constant temperature and pressure, a change can run by itself …" (chapter summary follows)
- D23 (fix) (ch05): fig-ch05-gib-lime caption: "Above 1117 K, the entropy term outweighs"
- D23 (fix) (ch05): ex-ch05-max-jt: "In the inversion temperature, all units but the kelvin cancel"
- D23 (fix) (ch05): "For one mole of a pure substance, the same equations hold"; "In the other direction, the logarithm falls"
- D25 (fix) (ch05): prc-ch05-fug-standard: s54-e3-RT 2{,}494 → 2494 (four-digit numbers ungrouped, formatting.md §7; compute/ch05/ch05_04.py:540)
- D25 (fix) (ch05): prc-ch05-fug-second: s54-e6-C 2{,}500 → 2500; solution s54-e6-Bsq 1{,}781 → 1781 (ch05_04_solutions.tex:57–58; compute/ch05/ch05_04.py:592–594)
- D25 (fix) (ch05): chl-ch05-fug-co2table: s54-p3-ratio 5{,}000 → 5000
- NEW-ch06-1 (ch06): Misconception openers, varied: "Many students think" → "Some students think"; "Many students expect" → "It is tempting to expect"; "Many people explain the glide … by" → "A popular explanation attributes the glide … to"; "Many students picture the surface of water as" → "A common picture of the surface of water is" (style guide §9)
- D47 (ch06): Two conceptual items with written answers (about 60 words; "its level" → "the water level in the beaker", style S13), first in their groups: `prc-ch06-coe-concept` (equal chemical potentials but unequal enthalpies at the melting point) and `prc-ch06-srf-concept` (a beaker of flat water in saturated air against a mist that evaporates)
- D23 (pass 2) (ch06): Comma added after an introductory phrase of four or more words or one ending in a symbol, number or equation ("At 216 K, liquid carbon dioxide…", "In μ_B = H_m − TS_m, the entropy term…"; in Example 6.4 [ex-ch06-srf-capillary] "With r = …, the denominator"; in the solutions of chl-ch06-pha-tunable, chl-ch06-pha-diamond, chl-ch06-pha-tube, prc-ch06-pha-standardbp, prc-ch06-pha-states, chl-ch06-srf-cloud, chl-ch06-srf-barrier, chl-ch06-bnd-test)
- D23 (pass 2, fix editor) (ch06): Commas the first pass missed (style S14–S18): "From such a map, we read", "To a good approximation, the water vapor", "At the critical point, both reach", "Inside a small drop, the pressure", Fig. 6.6 caption "Below the triple-point pressure, the vapor", "By Eq. 6.4, the gap", "At a given temperature, the two phases", "For a beaker of water, that treatment", "By the phase diagram, such a vapor", and others; solutions of prc-ch06-coe-drive and prc-ch06-coe-dryer; figure fig-ch06-coe-lowp
- D24 (pass 8) (ch06): Running prose: 611.657 Pa → 612 Pa (not at the triple-point definition, 6.1:151, nor in calculations or where a difference needs the digits, 6.3:141, 355); 2.2064 × 10⁷ Pa → 2.21 × 10⁷ Pa (6.1:71); 298.15 K → room temperature, 298 K, where the standard temperature is not meant (vapor pressure and density of water, relative rise and departure of the vapor pressure, written "room temperature (298 K)" after style S9; the long description of Fig. 6.7, figure fig-ch06-bnd-vapor, key s63-fig-long, also says 298 K, build B1); "at 1.01325 bar" → "at 1 atm" in In practice "Boiling chips". New keys `s61-w-pt-r`, `s61-e3-pc-mant-r`, `s61-Troom`, `s62-ptp-r`, `s63-pt-r`, `s63-Troom`, `s64-atm`. The 298.15 K of the graphite–diamond comparisons (standard data) and of the practice data stay
- NEW-ch07-1 (ch07): Misconception openers (style guide §9): "Many students picture…" → "Some students picture…"; "Many students take an ideal solution to be…" → "It is tempting to take an ideal solution to be…"; "Many students expect a solute … to lower…" → "A common expectation is that a solute … lowers … than a small, inert one does"; "Many students take an azeotrope to be a compound…" → "A common reading of an azeotrope is that it is a compound…"; "Many students assume that…" → "It is easy to assume that…"
- D23 (pass 2) (ch07): Comma after an introductory phrase of four or more words or one ending in a symbol, number or equation ("At constant temperature and pressure, only…", "At $x_\mathrm{B}=0.30$, the fit…", "In 1887, Jacobus…", "In Chapter 8, these…"); wording otherwise unchanged
- D23 (pass 2) (ch07): The same comma in prompts and solutions
- D24 (pass 8) (ch07): Running prose where the exact standard temperature is not the point: 298.15 K → 298 K (lead, nitrogen in air, the trace, one mole of air, the CO2 box); the K_H table caption, the prompts and the solutions keep 298.15 K, where RT is computed
- D24 (pass 8) (ch07): Lead and chapter opener: seawater freezes at −1.922 °C (271.228 K) → −1.92 °C (271.23 K); Example 7.3 keeps −1.922 °C, the measured value it compares with
- D24 (pass 8) (ch07): Each script states the version 2 precision rule (round once; prompt data used as stated) in place of "printed results follow from printed inputs"
- D25 (ch07): RT printed as 2479 J/mol instead of 2,479 (four digits ungrouped, formatting.md §7; fix editor, numbers flag N1)
- D24 (pass 8) (ch07): Running prose: the humidity standard of the 7.5 lead and the permittivity of water "at 298.15 K" → "at 298 K"; A_DH, the Fig. 7.10 caption and Example 7.5 keep 298.15 K (fix editor, numbers flag N5)
- D23 (pass 2) (ch07): Commas the first pass missed: "In an ideal mixture, each…" (7.2 Key idea; the chapter summary follows), "At the ends of the range, the product…", "As x_A → 1, it approaches…", "For a single component, it reduces…", "At x = 0, this slope…", "For K_f, the molar mass…", "In 100 g of the liquid, there are…", "At 2.03 nm, it is…" (fix editor, style flags S2–S5)
- NEW-ch08-1 (ch08): Misconception openers, varied: "Some students think …"; "It is tempting to treat …"; "A common reading takes …"; "It is easy to assume that …" (style guide §9)
- D47 (ch08): New conceptual item, first in the 8.1 group (`prc-ch08-rgk-solids`): why a gas-phase A ⇌ B always leaves some B while two crystal forms of a solid can convert completely; written answer (about 60 words) from the shape of G(ξ), as 8.1 argues at :128–134
- D47 (ch08): New conceptual item, first in the 8.3 group (`prc-ch08-eqs-dilute`): why a buffer's pH hardly changes on tenfold dilution and what limits the argument at extreme dilution; written answer (50 words; "stays the same" and "extreme" after style flags S4 and S9)
- D24, os_queue item 10 C18 (ch08): One sentence added: standard reaction Gibbs energies in this chapter keep a second decimal wherever they enter an exponential, because 0.1 kJ/mol alone changes K by 4% (new keys `s81-prec-step`, `s81-prec-pct`); the values themselves unchanged (question 3)
- D24 (prose precision) (ch08): Critical temperature of ammonia in prose: 405.56 K → 406 K (`s84-nh3-Tc`, three figures)
- D23 (book pass 2) (ch08): Comma after an introductory phrase of four or more words or one that ends in a symbol, number or equation ("At $p=p^\circ$, the ratio …")
- D23 (ch08): Example ex-ch08-shf-tube: "Between ice water and boiling water, the constant …"
- D23 (ch08): In practice "The bicarbonate buffer of blood": "In normal arterial blood, the partial pressure …"
- D23 (ch09): comma after "In the Daniell cell", "For the same reason", "In both kinds of cell", "In a galvanic cell", "In an electrolytic cell", "In a gas electrode"
- D47 (ch09): new conceptual item, first in the 9.1 group: why the zero-current reading and not the voltage under load gives Δ_rG, and where the rest of the voltage goes; written answer (58 words; comma after "At almost zero current", style flag T1). All later P numbers of the chapter shift by one in 9.1 and by two from 9.2 on
- D23 (ch09): commas after "With E > 0", "In a galvanic cell", "by Eq. 9.2", "In the reversible cell", "Per mole of chlorine", "By the first law at constant pressure", "At the left electrode", "at the right one", "in J K⁻¹ mol⁻¹", "with every species in its standard state"
- D24 (ch09): pH meter opener "at 298.15 K" → "at 25 °C (298 K)" (an everyday condition; 25 °C is the same temperature)
- D23 (ch09): commas after "With z = 1", "On the standard pressure of 1 bar" (table note), "Away from standard conditions", "(Eqs. 9.1 and 9.2)", "For Cu²⁺ + 2e⁻ → Cu(s)", "At 298.15 K" (Math note), "When E has reached zero", "At b = 0.0100 mol kg⁻¹", "For an ion J of charge number z_J", "At 25 °C (298 K)" (In practice), "within 10 K of 298.15 K", "on the 1 bar basis" (Fig. 9.2 caption)
- D23 (ch09): Math note: "At 298.15 K the factor" → "At 298.15 K, the factor" (also listed in the row above)
- D23 (ch09): Fig. 9.2 caption: "on the 1 bar basis each value" → "on the 1 bar basis, each value" (also listed in the row above)
- D24 (ch09): fluoride electrode slope "at 298.15 K" → "at 25 °C (298 K)"
- D47 (ch09): new conceptual item, first in the 9.2 group: why the zero of the hydrogen electrode changes no cell potential and does not mean the electrode has no potential; written answer (58 words; "difference in potential" after style flag T9)
- D23 (ch09): commas after "by Eq. 9.4", "For z = 2", "which, with … and F = …, gives", "On a reversible path", "For this cell", "At 0.0200 mol kg⁻¹", "At the lower molality", "At the higher molality"
- D23 (ch09): commas after "In a nerve cell", "In the strict sense", "At the negative plate", "at the positive plate", "with M = 207.2 g mol⁻¹", "At 298.15 K" (fuel cell), "at pH 7", "with ln(1/x) = −ln x", "At two electrons per zinc atom", "At 298.15 K" (concentration cell)
- D23 (ch09): "At two electrons per zinc atom this charge" → "At two electrons per zinc atom, this charge" (also listed in the row above)
- D23 (ch10): "By $t=20$ s the slope" → "By $t=20$ s, the slope"
- D23 (ch10): "For a second-order reaction the factor appears once" → "…reaction, the factor …"
- NEW-ch10-2 (ch10): misconception opener "Many students read the orders …" → "Some students read the orders …" (style guide §9; the five boxes of the chapter now open "Some students" twice, "It is tempting" twice, "A common reading" once)
- D23 (ch10): "In a flow apparatus two solutions" → "In a flow apparatus, two solutions"; "In the stopped-flow method the flow" → "…method, the flow"
- D23 (ch10): "For the oxidation of nitric oxide such a series" → "…nitric oxide, such a series"
- D23 (ch10): "Over an interval $\Delta t$ the concentration" → "…$\Delta t$, the concentration"
- D23 (ch10): Math note: "On such an axis equal vertical steps" → "On such an axis, equal vertical steps"
- D23 (ch10): "Between the times $t_1$ and $t_2$ the logarithm" → "…$t_2$, the logarithm"
- D23 (ch10): "On a base-10 axis it is natural" → "On a base-10 axis, it is natural"
- D23 (ch10): "In panel (a) of Figure 10.3 the curve" → "…Figure 10.3, the curve"
- D23 (ch10): "When an organism dies the exchange stops" → "When an organism dies, the exchange stops"
- D23 (ch10): "When A and B start at equal concentrations they are used" → "…concentrations, they are used"
- NEW-ch10-2 (ch10): misconception opener "Many students expect every reaction to have a half-life" → "It is tempting to expect every reaction to have a half-life"
- D23 (ch10): "Over the 300 s of Figure 10.4 the misses" → "…Figure 10.4, the misses"
- D47 (ch10): new conceptual item prc-ch10-tim-concept, "(Concept)", first in the 10.2 group: a straight semi-log plot over a quarter of a half-life does not prove first order
- D47 (ch10): written answer of prc-ch10-tim-concept (about 60 words, no numbers)
- D23 (ch10): "After 90% of the change a tenth of the gap remains" → "…change, a tenth …"
- D23 (ch10): "At $t=\tau$ the first has reached" → "At $t=\tau$, the first …"
- D23 (ch10): "For A ⇌ B in dilute solution the concentrations" → "…solution, the concentrations"
- NEW-ch10-2 (ch10): misconception opener "Many students picture chemical equilibrium as the point at which the reaction stops." → "A common reading of chemical equilibrium is that it is the point at which the reaction stops."
- D23 (ch10): "For a small displacement the relaxation is" → "…displacement, the relaxation is"
- D23 (ch10): "For so fast a reaction this relaxation is slow" → "…reaction, this relaxation …"
- D24 (ch10): Mo-99 example in the prose: k₁ = 0.010514 → 0.0105 h⁻¹, k₂ = 0.11539 → 0.115 h⁻¹, ln 10.97 → ln 11.0, 0.10488 → 0.105 h⁻¹ (three figures in prose, pass 8; new keys s103-k1p, s103-k2p, s103-k2k1p, s103-dkp from unrounded rate constants; t_max = 22.8 h unchanged; the five-figure keys stay in the solutions and C10.9)
- D23 (ch10): "Before $t_\mathrm{max}$ the formation wins" → "Before $t_\mathrm{max}$, the formation wins"
- D23 (ch10): Math note: "Over a short time $\Delta t$ the curve" → "…$\Delta t$, the curve"
- D23 (ch10): "For steps longer than 1/k₂ the factor", "With Δt = 17 h the second value", "With Δt = 20 h the factor" get commas
- NEW-ch10-3 (ch10): prc-ch10-seq-rds (b): the inline chain "[B]/[A] = [k₁/(k₂ − k₁)](1 − e^−(k₂−k₁)t)" split at the equals sign into two math pieces, because it widened the solutions page to 322 px at a 320 px viewport (formatting.md, "Equations must reflow at 320 px"; found by the gate's reflow check); print unchanged
- D23 (ch10): "As $T\to\infty$ the exponent" → "As $T\to\infty$, the exponent"
- D23 (ch10): Math note: "On a curved plot the slope" → "On a curved plot, the slope"
- NEW-ch10-2 (ch10): misconception opener "Many students carry from general chemistry the rule …" → "It is tempting to carry over from general chemistry the rule …"
- D23 (ch10): Derivation 10.1: "For an ideal gas $p_B=c_BRT$" → "For an ideal gas, $p_B=c_BRT$"
- D23 (ch10): "Compared with ΔrH° itself, the gap"; "At 298 K, the exponential factor"; "Over the 56 K of Figure 10.7, the Arrhenius plot"
- D47 (ch10): new conceptual item prc-ch10-arr-concept, "(Concept)", first in the 10.4 group: two reactions with the same k at 298 K and different E_a, which speeds up more and which has the larger A
- D47 (ch10): written answer of prc-ch10-arr-concept (about 55 words, no numbers)
- D23 (ch10): "In a gas or a solution the number" → "In a gas or a solution, the number"
- NEW-ch10-2, D23 (ch10): misconception opener "Many students take a mechanism …" → "Some students take a mechanism …"; "For nitric oxide and oxygen at least three" → "For nitric oxide and oxygen, at least three"
- D23 (ch10): "In the second limit, every dimer reacts"; "In the reaction of hydrogen with bromine, the intermediates"
- D23 (ch10): "Early in the reaction $(k_4/k_3)…\ll1$" → "Early in the reaction, …"
- D23 (ch10): "At 500 K, the two terms"; "At 0.100 bar of each gas, an H atom finds"
- D23 (ch10): "Below about 0.0026 bar it stays" → "…bar, it stays"
- NEW-ch10-2 (style S4) (ch10): misconception opener "…is that it is the point at which the reaction stops" → "A common reading of chemical equilibrium makes it the point at which the reaction stops."
- D23 (style S1, S2) (ch10): Math note "Over a short interval $\Delta t$, the concentration"; "At the same moment, nitric oxide"
- D23 (style S2) (ch10): "(b) For a second-order constant, the factor"
- D23 (style S2) (ch10): prc-ch10-tim-n2o5: "In a laboratory experiment, an excess"
- D23 (style S2) (ch10): misconception box: "For other orders, $t_{1/2}$ is the time"
- D23 (style S1, S2) (ch10): "(a) At 20 mg dL⁻¹ h⁻¹, it takes"; "From the start to time $t$, the left side"; "For a given fraction, the age"
- D23 (style S2) (ch10): "Without its right side, this equation"
- D23 (style S1, S2) (ch10): "For an ideal dilute solution, the activities"; "For $n=8$, the step is"
- D23 (style S1, S2) (ch10): caption fig-ch10-arr-curved "Over a wide range of temperature, the Arrhenius plot" (first sentence otherwise unchanged); "By Eq. 10.20, the fractional rise"
- D23 (style S2) (ch10): "Early in the reaction, the rate"; "In a unimolecular step, one molecule"; "To obtain that rate law, we must"
- D23 (style S1) (ch10): prc-ch10-mec-n2o4 "In nitrogen at 298 K, the evaluated limits"; chl-ch10-mec-ea "Over the same interval, $k_2$ rises"; chl-ch10-mec-ssa "During the first milliseconds, $[A]$ hardly changes"
- D23 (style S1) (ch10): prc-ch10-mec-n2o4 "Even at 1 bar, the dissociation"; chl-ch10-mec-ea "(b) For $k_2$, the ratio", "For $K_\mathrm{c}$, the ratio"
- D24 (ch11): Encounter ceiling "in water at 298.15 K" → "298 K" (`s111-kd-T`, `s112-kd-T`); a one-figure estimate, not the standard temperature
- D24 (ch11): Zeolite isotherm temperatures "298.15 K" → "298 K" and "353.15 K" → "353 K" (`s112-TL`, `s112-Thot`) in text, caption, P11.10 and long description; the computation still uses 298.15 and 353.15 K
- D23 (pass 2) (ch11): Comma after an introductory phrase of four or more words or ending in a symbol or number ("In Section 1.2, we counted"; "At 298 K, the ratio"; "At 308 K, the fraction"; "Above the threshold of OH + CH₄, the same warming"; "For F + H₂, the threshold"; "In the model of Figure 11.2, the pass"; "In an energy profile, it appears"; "In water without an added catalyst, it is"; "In the upper troposphere, the air"; "With one and the same E/R, the two factors"; "In the ratio of Eq. 11.6 at two temperatures, the entropy factor"; "With a = 0, the denominator")
- D23 (pass 2) (ch11): Misconception box of 11.1: "In an energy profile it appears as a dip" → "In an energy profile, it appears as a dip"
- D23 (pass 2) (ch11): Same rule ("For the same reason, [H⁺]"; "… at the same temperature, the factor"; "At 298 K, each"; "By the Eyring equation, both"; "In the Michaelis–Menten mechanism, the enzyme"; "At low substrate concentration, the advantage"; "In a double-reciprocal plot, the inhibitor"; "For E. coli DHPS, it is"; "With v = k_cat[ES], this is")
- D23 (pass 2) (ch11): Same rule ("In a spontaneous change, the total entropy"; three "In the Belousov–Zhabotinsky reaction, …"; "For the calculations here, we choose"; Fig. 11.6 caption "In the Lotka–Volterra model, each start")
- D23 (pass 2) (ch11): Seventeen more introductory commas found by the style checker (S1–S3), e.g. "At 298 K, the measured rate constant", "For a first-order reaction, the standard concentration cancels", "At 353 K, the constant", "Along the bottom edge, X, no longer fed by Y, falls back"
- D47 (ch12): New conceptual item prc-ch12-flx-concept, first in the 12.1 group: argon heated in a sealed vessel; do D and η rise, fall, or stay the same, and why does D not follow T^{3/2}? Inputs s121-p3-T1, s121-p3-T2
- D47 (ch12): Written answer for prc-ch12-flx-concept (56 words): both rise as T^{1/2}, because the mean free path stays fixed at constant density
- D47 (ch12): New conceptual item prc-ch12-dif-concept, first in the 12.2 group: does k_d of two equal solutes change when both are twice the radius?
- D47 (ch12): Written answer for prc-ch12-dif-concept (55 words): unchanged, D_AB halves while d_AB doubles
- D24 (ch12): s121-T0 printed "298.15" → "298" (the condition of the WebBook data, not the exact standard temperature): ch12_01.tex:6, 75, 224, 310, 324 (Fig. 12.1 caption, fig-ch12-flx-pressure) and ch12_01_practice.tex (P12.2, P12.4, P12.7, P12.8)
- D24 (ch12): New key s122-T25r = "298": "the viscosity at 298.15 K" → "at 298 K"; 298.15 K kept where the page computes with it (RT for k_d, P12.12, P12.13, C12.6)
- D23, D24 (ch12): In practice "Argon between the panes": "… across the gap the gradient" → "… across the gap, the gradient" (D23); argon flux s121-ip-J-ar 22.1 → 22.2 (D24, full-precision κ)
- D23 (ch12): Comma after an introductory phrase of four or more words or ending in a symbol or number ("Over a distance as short as λ, the gradient"; "For κ, they are"; "For an ideal gas, N/V"; "… across the gap, the gradient"; "Over the same compression, the"; "From 1 bar to 50 bar, the density"; "At 50 bar, the mean free path"; "In the simple model, all three")
- D23 (ch12): Same rule in the solutions of P12.1, P12.3, P12.5, P12.7, C12.1, C12.3
- D23 (ch12): Same rule ("At x=±w, it"; "Between 0.01 s and 1 s, the width"; "Between the two dots, the"; "In each time interval Δt, the"; "After N steps (…), its"; "In the first of these times, an oxygen molecule"; "Near B, the"; "At 37.0 °C (310.15 K), water")
- D23 (ch12): Same rule in the solutions of P12.9 (prc-ch12-dif-curvature) and C12.4 (chl-ch12-dif-gauss, "At x=0, the exponential is 1")
- fix editor: style S8, D47 (ch12): prc-ch12-flx-concept answer reworded: "Both rise by the same factor. In the sealed vessel, the number density stays fixed and so does the mean free path of hard spheres; only the mean speed grows, …"
- D23 (pass 2) (ch13): Comma after an introductory phrase: "At $x=\lambda/2$, the angle", "At $t=0$, the buoy", "At $t=0$, it is", "At a fixed place, the angle", "At the buoy's fixed position, the inner", "For the stronger sodium line, we first"
- D23 (pass 2) (ch13): `prc-ch13-wav-twoways` key: "At $t=0$, the angle"
- D23 (pass 2) (ch13): "At 5772 K, it puts the peak"
- D23 (pass 2) (ch13): "In 1965, Arno Penzias", "In a picture of packets, there is no such wait", "In 1905, Einstein proposed"
- D47 (ch13): New conceptual item `prc-ch13-pho-concept`, first in the 13.2 group: why the classical cavity spectrum runs away at short wavelengths while Planck's falls to zero; written answer (52 words) in ch13_02_solutions.tex; the following items of the chapter renumber (P13.9 → P13.10 …)
- D23 (pass 2) (ch13): `chl-ch13-pho-mean`: "With $x=h\nu/k_\mathrm{B}T$, this is"; `chl-ch13-pho-rjlimit`: "For small $x$, the Taylor series"
- D23 (pass 2) (ch13): "In Figure 13.9, we measure", "At these three figures, air and vacuum", "For copper and graphite, we fit", "At 298.15 K, the measured", "In Figure 13.10, the solid curve"
- D24 (pass 8) (ch13): "Graphite reaches only 0.341 of $3R$ at 298.15 K" → "… at room temperature (298 K)" (`s133-Troom`)
- D24 (pass 8) (ch13): Misconception box: "At 298.15 K lead and copper have $C_{p,\mathrm{m}}$ = 26.836 and 24.442 J K⁻¹ mol⁻¹, close to $3R$ = 24.94 …, but graphite has only 8.517 …" → "At room temperature (298 K), lead and copper have 26.8 and 24.4 …, close to $3R$ = 24.9 …, but graphite has only 8.52 …"; new three-figure keys `s133-pb-cp298p`, `s133-cu-cp298p`, `s133-gr-cp298p`, `s133-3Rp`; `s133-pb-cp298` and `s133-cu-cp298` no longer used in the text. Opener "A common reading of …" already varied
- D24 (pass 8) (ch13): `s133-na-Esplit-eV` 0.002132 → 0.00213 eV (three figures in prose)
- D25 (ch13): `s133-na-fracinv` "1,000" → "1000" (four-digit numbers ungrouped, formatting.md §7)
- D23 (pass 2) (ch13): `prc-ch13-dis-limit` key: "In Eq. 13.16, the wavenumber"
- D23 (pass 2) (ch13): "Even at 600 eV, the exact", "For the de Broglie wavelength, we first need" (in `ex-ch13-mat-davisson`), "After 1000, the fringes stand out", "In the 2013 experiment, an electron", caption of Fig. 13.13 (`fig-ch13-mat-slits`) "At the dark fringes, fewer electrons"
- NEW-ch13-1 (ch13): Misconception box: "The authors estimated that consecutive electrons were 2.3 × 10⁶ m apart." → "At about one detected electron per second, consecutive electrons were about 1 × 10⁷ m apart." (`s134-ds-sp` now the computed speed over the detection rate, to one figure because the rate is "about 1 Hz" (numbers flag N2): 2.3 → 1, ×10⁶ → ×10⁷)
- D25 (ch13): `thousands()` groups only from 10,000: `s134-xr-ph` 8,048 → 8048, `s134-p3-ph` 6,200 → 6200, `s134-p4-E` 2,400 → 2400, `s134-ds-ntot` 7,000 → 7000, `s134-f1-n3` 1,000 → 1000, `s134-f1-n4` 7,000 → 7000, `s134-f2-n1` 3,500 → 3500, and the figure labels "(c) 1000 electrons", "(d) 7000 electrons" and the axis range in the long descriptions
- D47 (ch13): New conceptual item `prc-ch13-mat-concept`, first in the 13.4 group: some students conclude that each electron splits at the slits; which observation rules it out, and where the wave appears instead; written answer (about 55 words) in ch13_04_solutions.tex ("The wave appears only in the pattern that many dots build up. That pattern has fringes spaced by about λ/d …", wording after style flags S10, S11); the following items of 13.4 renumber
- D23 (pass 2) (ch13): Fix editor, style flag S5: "From the FM band to the copper line, the wavelength"; "At 298 K, the steps of visible light"; "After six more halvings, the root"; "At this potential difference, the beam" (the last in `chl-ch13-mat-second`, the third in `prc-ch13-dis-half`)
- D23 (pass 2) (ch14): Commas after introductory phrases: "For a real number, the modulus"; "For a point to the left of the imaginary axis, the arctangent"; "In the Schrödinger equation, the factor"; "Over the same quarter turn, the imaginary part"
- D47 (ch14): New conceptual item `prc-ch14-sch-concept` (why moving the zero of potential energy changes no prediction of position), written answer of about 60 words, no script function. Items of 14.1 renumber by one (all references are `\ref`)
- D23 (pass 2) (ch14): "For ψ = sin kx, the chain rule gives"; "(a) For Ψ = sin kx cos ωt, the left side"
- D23 (pass 2) (ch14): "In the Copenhagen view, this indeterminacy"; "For 100 electrons, that is 68"; "For 10,000, it is 6830"; "In the Copenhagen view, this is why"
- D25 (ch14): `s142-qe-k2` 6,871 → 6871; `s142-qe-e2` 6,830 → 6830 (four-digit numbers ungrouped, `formatting.md` §7)
- D47 (ch14): New conceptual item `prc-ch14-bor-concept` (why a probability density can exceed 1 and depends on the unit of length), written answer of about 60 words (shortened, and "a density squeezed" for "a wavefunction squeezed", after style flag ST8 and science flag S4), no script function. Items of 14.2 renumber by one
- D23 (pass 2) (ch14): "(a) Between −2σ and +2σ, the area"; "(b) For σ = 0.10 nm, the region"; "For σ = 0.050 nm, the same region"
- NEW-ch14-1 (ch14): "the title of his 1926 papers" → "the title of his \val{s141-year} papers" (hard rule 1)
- D23 (pass 2) (ch14): "In the last step, orthonormality removes"; "Before a measurement, quantum mechanics assigns" (three words, but "measurement quantum mechanics" misreads)
- D23 (pass 2) (ch14): "In an eigenstate of Â, every measurement"; "For position and momentum, the commutator"
- D23 (pass 2) (ch14): "In the same way, a · s = …"
- pass 5, D24 (pass 8) (ch15): Why it matters: zero-point energy of a mole of H₂ `s153-lad-e0m` 26.33 → new key `s153-lad-e0m3` 26.3 kJ (three figures in prose)
- D47 (ch15): New conceptual item prc-ch15-box-concept, first in the 15.1 group: a particle in the state $n=2$ is never found at the central node; how does it get from one half to the other, and what does the question assume?
- D47 (ch15): Written answer for prc-ch15-box-concept (60 words): a stationary state has no path; the density does not change in time, and the node is a point of zero density, not a wall
- D24 (pass 8) (ch15): "amounts to 26.33 kJ mol⁻¹" → "26.3 kJ mol⁻¹" (`s153-lad-e0m` → new key `s153-lad-e0m3`; the 4.37 × 10⁻²⁰ J before it has three figures)
- D24 (pass 8) (ch15): "the largest harmonic zero-point energy of all, 26.33 kJ mol⁻¹ … Iodine has the smallest, 1.283" → "26.3 … 1.28" (`s153-tab-h2-e0`, `s153-tab-i2-e0` → `s153-lad-e0m3`, new `s153-i2-e0p`; Table 15.3 keeps four figures)
- D47 (ch15): New conceptual item prc-ch15-osc-concept, first in the 15.3 group: why a measured ground-state bond length shows a spread instead of exactly $r_\mathrm{e}$, and whether it is wider for H₂ or D₂
- D47 (ch15): Written answer for prc-ch15-osc-concept (58 words): the stationary Gaussian of Eq. 15.11, width set by $(\hbar/\mu\omega)^{1/2}$; same $k_\mathrm{f}$ makes $\mu\omega$ larger for D₂, so its spread is narrower
- D23 (pass 2) (ch16): "In the time $\mathrm{d}t$, the particle", "For motion in a plane, it points", "For an electron on a molecular ring, the opposite holds"
- D47 (ch16): New conceptual item `prc-ch16-rin-concept`, first in the 16.1 group: why a particle moving freely on a ring can have only whole multiples of ħ as its angular momentum while a free particle on a line can have any momentum (prompt reworded after style flag S4); written answer (55 words) in ch16_01_solutions.tex; the later items of the chapter renumber (P16.1 → P16.2 …)
- D23 (pass 2) (ch16): `prc-ch16-rin-cyclic` key: "For $m_l=\val{s161-pc-ml}$, the angle", "For $m_l=2$, the angle"
- D23 (pass 2) (ch16): Fig. 16.1 long description (`s161-fig1-long`): "For quantum number 0, the line", "For 1, it bulges", "For 2, it has"
- D23 (pass 2) (ch16): "For an ordinary arrow, this", "On the ring of Section 16.1, the particle", "To describe such a rotation, we need", "By Eq. 16.11, this requires", "For $l=1$, the length", "even with $m_l=l$, the vector stays" (Example 16.2), "For that last value, the length", "for $l=1$, it is" (misconception box)
- D23 (pass 2) (ch16): `prc-ch16-ang-circle`: "At the angle $\varphi$, its position is"
- D23 (pass 2) (ch16): "In $L_z=m_l\hbar$, the two senses" (`prc-ch16-ang-circle`), "For $m_l=3$, 2, 1, and 0, this is" (`prc-ch16-ang-f`), "for $l=\val{s162-p6-lb}$, it is" (`prc-ch16-ang-ten`), "applied to $\hat{L}_y$, it gives …, and applied to $\hat{L}_z$, it gives" (`chl-ch16-ang-cyclic`)
- D23 (pass 2) (ch16): "On a sphere of fixed radius, only", "For $l=0$, the density", "With $l=2$, the shapes", "In general, $Y_l^{m_l}$ has", "in the same way, $r_2=$", "With $1\ \mathrm{u}=\ldots$, it is" (Example 16.3)
- D47 (ch16): New conceptual item `prc-ch16-rot-concept`, first in the 16.3 group: some students conclude that a molecule with $J=0$ points in one fixed direction, like a rod at rest; written answer (60 words) in ch16_03_solutions.tex; the later 16.3 items renumber
- D23 (pass 2) (ch16): "On the upper nodal cone, $\cos^2\theta_0=1/3$" (`prc-ch16-rot-cones`), "For two equal masses, $\mu=$" (`prc-ch16-rot-nitrogen`), "In each case, $L_z=m_l\hbar$" (`prc-ch16-rot-lz`), "By Eq. 16.15, the energy is" (`chl-ch16-rot-ltwo`)
- D25 (ch16): `s163-sc-ratio` "2,900" → "2900" (four-digit numbers ungrouped, `formatting.md` §7); used at ch16_03.tex:144
- D24 (pass 8), pass 5 (ch16): Why it matters: the CO line "at 115.2712 GHz" → "at 115 GHz", new key `s163-ip-nu3` (three figures in prose); the In practice box keeps 115.2712 GHz for its comparison at the fourth digit
- D23 (pass 2) (ch17): Commas after introductory phrases: "In spherical polar coordinates, a point …"; "For l = 0, it is absent"; "For l = 1, the well …"; "Far from the nucleus, both terms …"; "For a negative energy, its solution …"; "At this length, Ze²/… equals …"; "For n = 1, Z = 1, and μ = m_e, it returns …"; "Per mole of atoms, the ionization energy …"; "In the ground state of hydrogen, the electron …" (misconception box); "For a one-electron atom, it is −E₁" (style flag S10, ch17_01.tex:297); "For hydrogen, m_N is …"; serial comma "e is the elementary charge, and ε₀ is …"
- D24 (pass 8) (ch17): Deuteron mass in prose: "1.99901 times that of the proton" → "2.00 times" (new key s171-md-mp3, three figures; the six-figure s171-md-mp stays in the C17.3 solution, where the argument needs it). The other five- and six-figure numbers in the chapter's prose are spectroscopic constants or comparisons at the fourth or fifth digit and stay (formatting.md §7)
- D47 (ch17): New conceptual item prc-ch17-hyd-concept (why a cold hydrogen cloud absorbs the Lyman but not the Balmer wavelengths), written answer of about 60 words with s171-E2-E1 and s171-E21-kT, no script function. Practice items of 17.1 renumber by one (P17.1 → P17.2 …); all references are \ref
- D23 (pass 2) (ch17): "At r = a₀/Z, it has dropped"; "For r < a₀/Z, the factor" (Math note); "On a sphere alone, every l ≥ 0"; "For 1s, it gives"; "At n = 100, the orbital …"; "At n = 100, the electron of hydrogen …"; "At n = 1009, the radius" (In practice); "For l = 0, the spherical harmonic"; "For l = 1, the spherical harmonics"; "In the first four, these are"; "For 1s, the boundary surface"; "For the 2p orbitals of hydrogen, it reaches"
- D24 (pass 8) (ch17): Guard digits: the unrounded a₀ replaces the four-figure 52.92 in every calculation, and no rounded intermediate (shell factors, Rydberg radii, kT ratio, 1s boundary radius, 3s node positions, He⁺ 2s peaks and their ratio, e⁻² and e⁻⁴ terms, 2a₀ in μm, n² of the E. coli item, the k_BT/hcR∞ ratio, the 2p reach) is fed into a later step. No printed value changed
- D23 (pass 2) (ch17): "At the two peaks, ρ²(2−ρ)²e^(−ρ) is"; "At n = 1000, the bracket is"; "At large n, the levels near n"; "(b) At n = 1009, the binding energy"
- D23 (pass 2) (ch17): "In the vector model of Section 16.2, its x and y components"; "On the ring of Section 16.1, the wavefunction" (S11, ch17_03.tex:135–136); "In a uniform field, this energy" (S8, ch17_03.tex:28); Fig. 17.7 long description "Between the magnet and the plate, the beam divides" (S13, ch17_03.tex:71–72); "For m_s = +½, the moment is"; "In the vector model, l and s are then drawn"; "With R∞ = 109737.32 cm⁻¹, this is"; "so for 4p, ζ = …" (Example 17.3)
- D24 (pass 8) (ch17): s173-h-dirac-pct and s173-h-zeta from the unrounded splitting and α²R∞/16 (v1: from the printed four- and five-figure values). No printed value changed (0.2%, 0.244 cm⁻¹)
- D47 (ch17): New conceptual item prc-ch17-spi-concept (why "spin parallel or antiparallel to l" misdescribes the two 2p levels, and what distinguishes them), written answer of about 55 words with s173-ang-32 and s173-ang-12 (first sentence split after style flag S14). Practice items of 17.3 renumber by one; all references are \ref
- D23 (pass 2) (ch17): "For l = 1, the shifts are"; "(a) For a d electron, l = 2" (style flag S12)
- D23 (ch18): "By Eq. 18.2 every value" → "By Eq. 18.2, every value"
- D23 (ch18): ex-ch18-app-gauss: "By the power rule, the derivative"; "At the best α, the first term"; "With E_h = 27.211 eV, this is"
- D23 (ch18): "When H₁₂ = 0, the two functions"; "Whenever H₁₂ ≠ 0, the square root"
- D23 (ch18): "For the ground state, this sum"; "For the sloped box, Ĥ⁽¹⁾ = ΔV x/L"; "For the ground state, it is always negative"; "For ΔV = 2.0E₁ and E₂ − E₁ = 3E₁, it is"
- D47 (ch18): new conceptual item prc-ch18-app-concept, first in the 18.1 group: why a small x³ term leaves every oscillator level unshifted in first order while a positive x⁴ term raises them (hint "starting from what the first-order correction averages", fix step, style flag S7)
- D47 (ch18): written answer of prc-ch18-app-concept (about 60 words, no numbers; "the contributions of the two sides cancel", fix step, style flag S6)
- D23 (ch18): prc-ch18-app-oscillator (P18.1(b)) "With this α, the trial function"; prc-ch18-app-bound (P18.4(a)) "By Eq. 18.2, both energies"; prc-ch18-app-step (P18.5(a)) "Between 3L/4 and L, this gives"; chl-ch18-app-improve (C18.2(a)) "With ψ_trial = f₁ + c f₂, the two integrals"
- D43 (ch18): new first paragraph of "Repulsion as a perturbation": the two results of Section 18.1 that the rest of 18.2 uses (first-order shift of a nondegenerate level = average of the added term; trial energy ≥ true ground-state energy), restated for a reader who has postponed 18.1; "rests mainly on two results" (fix step: was "needs only two results", science flag S1, style flag S1)
- D43 (ch18): "The first-order energy of Section 18.1 is the average of the perturbation over the unperturbed wavefunction. Here that is the average repulsion …" → "The first-order correction is then the average repulsion …" (the restated result is not said twice)
- D23 (ch18): "For two electrons in 1s orbitals of charge Z, a standard calculation"; "In the real atom, the electrons adjust"
- D23 (ch18): "At Z_eff = Z, the orbitals are the unperturbed ones"; "From the first-order point at Z_eff = 2 to the minimum, the energy falls"
- D23 (ch18): "In the orbital product, each electron's position"; "In ions of higher charge, the repulsion"
- D23 (ch18): "In each of its two terms, the electrons"; "For two electrons in different orbitals, it has the form"
- D23 (ch18): "Within a p subshell, the electrons" (fix step, style flag S4); "For most light atoms, the simple ladder"; "From neon to sodium, the ionization energy"; "From scandium to zinc, the ionization energy"
- D47 (ch18): new conceptual item prc-ch18-pau-concept, first in the 18.3 group: why the Pauli principle is not a repulsive force between electrons of parallel spin, and what keeps them apart
- D47 (ch18): written answer of prc-ch18-pau-concept (58 words, no numbers)
- pass 1, D23 (ch18): P18.13 "iron's 26 give …, and silver's"; P18.14 "… in 5f, and 2 in 5g", "(b) In the fifth period, the 5s subshell", "cadmium, …), and then 5p", "The 5d, 5f, and 5g subshells", "In the same way, the n = 3 shell"
- pass 1, D23 (ch18): prc-ch18-pau-speed (P18.19(b)) "1 − x² = 0.659, and"; chl-ch18-pau-general (C18.7(c)) "With b = a, the two columns"; chl-ch18-pau-alkali (C18.8(b)) "In the same way, the ratios"
- D23 (ch18): "In the same way, the total spin quantum number"
- D23 (ch18): "For the same reason, a sodium atom"; "In place of L, the symbol carries"
- D23, pass 1 (ch18): ex-ch18-ter-carbon: "With M_S = 1, both electrons"; "at M_L = 1, 0, and −1"; "With M_S = 0, one electron"; "at M_L = 2, 0, and −2"
- D23 (ch18): "For the second rule, a rough picture"; "For a subshell more than half full, the vacancies"
- D23, pass 1 (ch18): "In Section 17.3, it is proportional"; "with J, L, and S"
- D23 (ch18): "For carbon's ³P term, it predicts"
- D23 (ch18): "In the excited configurations 1s¹2s¹ and 1s¹2p¹, the electrons occupy"
- D24 (ch18): helium singlet–triplet gaps in the prose in whole wavenumbers, 6421.47 → 6421 cm⁻¹ and 2048.05 → 2048 cm⁻¹ (new keys s184-he-2s-cm-text, s184-he-2p-cm-text; compute/ch18/ch18_04.py:276); the eV values and P18.25's solution keep their precision
- pass 1, D23 (ch18): prc-ch18-ter-gaps (P18.25) "e, h, and c", "For 1s¹2s¹, the separation is", "For 1s¹2p¹, it is"; prc-ch18-ter-excited (P18.26(b)) "In 1s¹2s¹, both electrons"; chl-ch18-ter-twop (C18.9(b)) "M_S = 1, 0, and −1", (c) "³S (three), and ¹S (one)", (d) "In 2p², the two electrons"; chl-ch18-ter-interval (C18.10(a)) "By Eq. 18.19, the interval"
- D43 (ch18): Before you start ends "Section 18.1 can also be read last, because Section 18.2 restates its main results." (wording of the fix step, style flags S1, S2)
- D23 (pass 2) (ch19): Comma after an introductory phrase: "At still shorter distances, the two nuclei", "For $\mathrm{H_2}$, the measured", "Even at absolute zero, it vibrates", "For $\mathrm{H_2}$, this is", "In the paired function, the electrons", "In the electron-pair picture, an atom", "In its ground state, a carbon", "With two p orbitals, it gives", "With one p orbital, the s orbital", "In a many-electron atom, an s electron"
- D23 (pass 2), flag S1 (ch19): Math note: "At the bottom of a well, the slope"
- D24 (pass 8) (ch19): "deeper than $N_\mathrm{A}k_\mathrm{B}T$ at 298.15 K" → "… at room temperature (298 K)"; new key `s191-Troom` (298). The bond-enthalpy comparison at 298.15 K (lines 134–142) keeps the standard temperature, which is meant there
- D47 (ch19): New conceptual item `prc-ch19-pai-concept`, first in the 19.1 group: why the spins decide whether two hydrogen atoms bind although the forces are electrical; written answer (56 words, antisymmetry → spatial sum gathers the electrons between the nuclei, difference moves them out). The following items of the chapter renumber (P19.1 → P19.2 …, up to the second new item, then by two)
- D23 (pass 2) (ch19): "(c) On the short side, the two nuclei" (`prc-ch19-pai-curv`), "(For $\mathrm{H_2}$, it still lies" (`chl-ch19-pai-d2`), "For $i=j$, every product", "For $i\neq j$, the two hybrids" (`chl-ch19-pai-ortho`)
- D23 (pass 2) (ch19): "At 300 pm, the attraction", "At 100 pm, the cloud of A", "In the bonding orbital, the density at the midpoint"
- D23 (pass 2), flag S1 (ch19): "For Eqs. 19.9, this condition"; "By Hess's law (Section 3.x), the two totals" (`prc-ch19-lca-cycle`)
- D23 (pass 2) (ch19): "In the bonding orbital, $\psi_+=…$", "In the antibonding orbital, $\varphi_\mathrm{A}-\varphi_\mathrm{B}=0$" (`prc-ch19-lca-midpoint`), "For $0<S<1$, the denominator" (`chl-ch19-lca-average`)
- D23 (pass 2) (ch19): "Across the second period, the 2s level", "For boron, carbon, and nitrogen, the two levels", "For oxygen and fluorine, the gap", "For $\mathrm{N_2}$, the bonding orbitals", "In $\mathrm{He_2}$, two electrons", "From $\mathrm{B_2}$ to $\mathrm{N_2}$, each pair", "Over the same steps, the bond", "From $\mathrm{N_2}$ to $\mathrm{F_2}$, the added", "For $\mathrm{O_2}$, the value", "In $\mathrm{N_2}$, every electron", "In the mixed order of $\mathrm{N_2}$, that level", "In the order of $\mathrm{O_2}$, they would pair", "For $\mathrm{O_2}$, the first ionization energy"
- D24 (pass 8) (ch19): "about 3.5 times $k_\mathrm{B}T$ at 298.15 K (0.0257 eV)" → "about 3.5 times $k_\mathrm{B}T$ at room temperature (0.0257 eV at 298 K)"; new key `s193-Troom` (298)
- D23 (pass 2), flag S1 (ch19): "In the orbital picture, both electrons", "Without a $1\pi_\mathrm{u}$ electron, the bond is", "Without a $3\sigma_\mathrm{g}$ electron, it lengthens"
- D23 (pass 2), flag S1 (ch19): P19.20 key (`prc-ch19-dia-pes`): "(a) By Eq. 19.16, each electron carries"
- D47 (ch19): New conceptual item `prc-ch19-dia-concept`, first in the 19.3 group: how a molecule with an even number of electrons can have unpaired electrons, and why $\mathrm{O_2}$ has them; written answer (54 words, pairing needs a shared orbital; the degenerate $1\pi_\mathrm{g}$ pair and Hund's first rule; "go into" for "meet" after style flag S6)
- D23 (pass 2) (ch19): "(a) In the antibonding $\pi$ combination, the two", "(b) In the antibonding $\sigma$ combination, the two" (`prc-ch19-dia-gu`), "In the mixed order, they fill", "In the unmixed order, the last" (`prc-ch19-dia-c2`)
- D23 (pass 2) (ch19): "For $
- D23 (pass 2) (ch19): "At $R_\mathrm{e}=…$, the Coulomb energy" (`prc-ch19-pol-lif`), "With $\beta^2=…$, the square of the ratio" (`chl-ch19-pol-coef`)
- D23 (pass 2) (ch20): "In the orbital picture, the many-electron…"; "With four valence electrons, only the lowest two…"; "In the Walsh diagram, the same shift…"
- D47 (ch20): New conceptual item `prc-ch20-hyb-concept`, first in the 20.1 group: why each delocalized orbital of water has an energy of its own while a localized orbital has none; written answer (48 words) in ch20_01_solutions.tex:3 (new). All later items of the chapter renumber (P20.1 → P20.2 …; the 20.3 item below adds one more from P20.15 on)
- D23 (pass 2) (ch20): "In 1931, Erich Hückel published…"
- D23 (pass 2) (ch20): Commas after introductory phrases: "For a molecule with $N$ carbons, the matrix"; "To find the eigenvalues, we move"; "with $S=0$, the coefficients"; "With $\sqrt5=2.236$, these are"; "For a larger molecule, nobody expands"; "At $x=…$, the polynomial … and at $x=…$, it is"; "In Python with the NumPy library, the whole"; "for even $N$, the last is"; "For $m=0$, all coefficients"; "for a chain of $N$ carbons, the Hückel levels"; "For the chain of 22 carbons, the same"
- D23 (pass 2) (ch20): "With $S=0$, the normalization"; "At $x=…$, the polynomial", "at $x=…$, it is" (twice); "With $N$ electrons, the HOMO"; "for even $N$, $m=0,…$"; "For $N=22$, the exact form", "For $N=22$, the two relative gaps"
- D23 (pass 2) (ch20): Math note: "Near the fixed point, each step"; "for $
- D24 (pass 8) (ch20): The whole fall of the basis ladder in prose: 1.1008 → 1.10 E_h (three figures; the table keeps four decimals)
- D24 (pass 8) (ch20): "the thermal energy RT at 298.15 K" → "…at room temperature (298 K)" (new key `s203-Troom`; `s203-gap-RT` unchanged)
- D47 (ch20): New conceptual item `prc-ch20-har-concept`, first in the 20.3 group: why no basis set brings the Hartree–Fock energy of helium down to its measured energy; written answer (55 words) in ch20_03_solutions.tex:3 (new)
- pass 1, D23 (ch20): Serial commas (`prc-ch20-har-phosphoric`, `prc-ch20-har-count`, `prc-ch20-har-minimal`, `chl-ch20-har-helium1`, `chl-ch20-har-ladder`, `chl-ch20-har-dilute`); "With the minimal set, the error"; "From $x_0=0$, the steps"
- D24 (pass 8) (ch20): Lead: "total energy of about −76.3636 E_h" → "about −76.4 E_h" (`s204-lead-pct` unchanged)
- D23 (pass 2) (ch20): "In Møller–Plesset perturbation theory, the Hartree–Fock problem"; "In the cc-pVTZ basis, MP2 recovers"; "From cc-pVTZ to aug-cc-pVQZ, the CCSD(T) correlation energy"; "In the cc-pVTZ basis, the B3LYP energy"; "In Table 20.6, we compare"; "For B3LYP/cc-pVTZ, the factor is"; "In the small bases, a fixed overhead"; "At the largest basis, CCSD(T) took"
- D24 (pass 8) (ch20): B3LYP and CCSD(T) totals in prose to four decimals, the precision the 127.6 mE_h difference needs: −76.459841 → −76.4598, −76.332216 → −76.3322 E_h (the unused keys `s204-t1-hf-e`, `s204-t1-mp2-e`, and `s204-t1-ccsd-e` follow the same format)
- D23 (pass 2) (ch20): `prc-ch20-cor-total`: "In the aug-cc-pVQZ basis, the CCCBDB gives"
- D23 (pass 2) (ch20): "In the small basis, the two correlated methods"; "in cc-pVTZ, the deviations"; "By Eq. 20.14, the slope"; "In the smaller basis, a fixed overhead"; "By Eq. 20.14, the time grows"
- D23 (style flag ST7) (ch20): Commas missed in the first pass: "With the nine larger sets, our runs give"; `prc-ch20-har-psi4` "With 6-31G, the run gives"; `chl-ch20-har-dilute` "with $
- D52 (ch21): "The angle 2π/n is the fraction 1/n of a full turn, in the radians of Section 16.x." → "The angle 2π/n, in radians, is the fraction 1/n of a full turn." (back-reference that carries no step)
- D23 (pass 2) (ch21): "and for molecules with the symmetry of water, this book uses …"
- NEW-ch21-2 (ch21): Fig. 21.2: the stopgap `\setlength{\columnwidth}{465.43bp}` + `\figimage` → `\figimagewide` (same natural width in print; the HTML figure gets the wide-figure class)
- D52 (ch21): "A dipole moment is a vector fixed in the molecule (Section 19.x)" → pointer dropped (the section's first paragraph already points there)
- D23 (pass 2) (ch21): "In the groups C_n and C_nv, the principal axis …; in C_s, it may lie …, and in C_1, it may point anywhere."
- D23 (pass 2) (ch21): Example 21.1: "With more than one rotation axis, allene cannot be polar"
- D47 (ch21): New conceptual item `prc-ch21-pgr-concept`: why *meso*-tartaric acid, with two carbon atoms that each carry four different groups, is not chiral. Written answer of about 55 words, shortened after style flag ST3 (chirality belongs to the whole molecule; a mirror plane in the eclipsed conformation, a center of inversion in one staggered conformation). No script function. Practice items of 21.1 renumber by one (P21.1 → P21.2 …); all references are `\ref`
- D23 (pass 2) (ch21): P21.2 (now P21.3): "In the staggered form, that plane …"; "In the staggered form, a hydrogen atom sits there"
- D23 (pass 2) (ch21): P21.6 (now P21.7): "In the 1,2 isomer, a twofold axis …"; "In the 1,4 isomer, the line …"
- D52 (ch21): "the letters of the names in Section 20.x" → "the letters of water's orbital names" (the paragraph's first sentence already points there)
- D52 (ch21): Math note: "the unit matrix 1 of Section 20.x" → "the unit matrix 1"
- D23 (pass 2) (ch21): "In C₃v, the three reflections form one class"
- D23 (pass 2) (ch21): "For water's 2p orbitals, we take …"
- D23 (pass 2) (ch21): "and for A₁, the reduction formula gives"
- D23 (pass 2) (ch21): "and in C₂v, they cover every species"
- D23 (pass 2) (ch21): "In its point group T_d, the three coordinates cannot be separated"
- D23 (pass 2) (ch21): "In the simplest picture, they are …"; "With species of one dimension, the test is short"
- D52 (ch21): "as for the even and odd functions of Section 15.x" → "as for even and odd functions" (the section's first subsection already points there)
- D47 (ch21): New conceptual item `prc-ch21-sel-concept`: why the overlap integral of a hydrogen 1s orbital of water and oxygen's out-of-plane 2p_x is exactly zero although the orbitals overlap in space. Written answer of about 60 words, first sentence reworded after style flag ST4 (reflection in the molecular plane; signed contributions cancel). No script function. With the new item of 21.1, the practice items of 21.3 renumber by two (P21.13 → P21.15 …)
- D23 (pass 2) (ch21): C21.7: "In the reduction formula, each class counts once"
- D23 (pass 2) (ch22): "From the first region to the second, the photon energy rises"
- D23 (pass 2) (ch22): "In a sum of two stationary states, the density"; "For a single electron at the position $\vect{r}$, the operator"
- D23 (pass 2) (ch22): "In the microwave region, stimulated emission"; "For the line from $J=0$ to $J=1$, that excess"; "For a gap far below $k_\mathrm{B}T$, the excess"
- D23 (pass 2) (ch22): "In a gas at low pressure, two effects"; "For one molecule at one temperature, the width"; "At 298 K, the Doppler width"; "Accordingly, in a gas at room temperature and low pressure, the Doppler width"
- D47 (ch22): New conceptual item `prc-ch22-lig-concept`, first in the 22.1 group: why a sample at equilibrium always absorbs on balance, and what populations would make the beam grow; written answer (62 words) in ch22_01_solutions.tex:5 (new); the following items renumber (P22.1 → P22.2 …; all references are `\ref`)
- D23 (pass 2) (ch22): "By Eq. 22.6, the fractional width"; "In one gas mixture, both molecules"; `chl-ch22-lig-net`: "By Eq. 22.4, each upper state" and "For the rotational line, it falls"; "In the ratio …, the factor"; "With … = 0.41, the numerator" (line numbers after flags N5, S10, B2)
- D52 (ch22): "the reasoning of Section 16.3 answers the second question" → "the same reasoning answers the second question"
- D52 (ch22): "the virial coefficient $B$ of Section 1.3" → "the virial coefficient $B$ of real gases"
- D23 (pass 2) (ch22): "In its lowest vibrational level, the molecule samples"
- D52 (ch22): "the unevenly spaced ladder of Section 16.3" → "… ladder of rotational levels"; "with $\nu=c\tilde{\nu}$ (Section 13.1)" → pointer dropped
- D23 (pass 2) (ch22): Example 22.2 (`ex-ch22-rot-co`): "By Eq. 22.8, the spacing"; Your turn "In $^{13}$C$^{16}$O, the electrons"
- D52 (ch22): Example 22.2: "the gap that Section 16.3 traced to the vibration …" → "the gap that comes from the vibration …"
- D52 (ch22): "the factor $2J+1$ counts its states (Section 16.3)" → pointer dropped (22.1 states it)
- D24 (pass 8) (ch22): CO₂ mole fraction "425.62 ppm" → "426 ppm" (new key `s223-air-co2p`; `s223-air-co2` no longer in the text)
- D23 (pass 2) (ch22): "For H³⁵Cl, the harmonic wavenumber is"
- D52 (ch22): "so nearly every molecule starts in $v=0$ (Table 15.x), and" → pointer dropped (the same table is cited two lines earlier)
- D23 (pass 2) (ch22): "From $v=0$, the molecule"; "On the compressed side, the wall"; "For a Morse well, $x_\mathrm{e}=…$"
- D23 (pass 2) (ch22): "In $v=10$, the outer turning point"; "At 298 K, the hot band"
- D52 (ch22): Example 22.3: "No band lies at the harmonic wavenumber of Section 15.3;" → "No band lies at the harmonic wavenumber;"
- D23 (pass 2) (ch22): "In the hydrogen halides, the light hydrogen atom"
- D52 (ch22): "The dissociation energy $D_0$ of Section 19.2 is" → "The dissociation energy $D_0$ is" (the lead points there)
- D52 (ch22): Math note: "A straight line … (Section 10.4) with a negative slope" → pointer dropped
- D23 (pass 2) (ch22): "At 298 K, the text gives"; "At $v+\frac12=0$, it starts"
- D23 (pass 2) (ch22): "For HCl in its ground state, the rule"; "Between R(0) and P(1), a gap"; "In its lowest level, the molecule"; "In $v=1$, it reaches"; "In the R branch, it reduces"
- D23 (pass 2) (ch22): Math note: "In the same way, R(J) and P(J) start from one level"
- D23 (pass 2) (ch22): "Along the R branch, this widens"; "Along the P branch, it narrows"; "At $J=1$, the distortion lowers"; "In the same way, $\tilde{B}_1$ gives"; "In $v=1$, the average bond is"
- D23 (pass 2) (ch22): "In the quantum description, the rotational quantum number"
- D23 (pass 2) (ch22): "In a molecule with a center of inversion, the two kinds"; "near the strongest lines, each line"
- D23 (pass 2) (ch22): "Near $x=0$, the function"; "In ¹⁶O₂, the two nuclei"; "In ¹⁶O¹⁸O, the two nuclei differ"; "(c) At 298 K, the ratio"
- D23 (pass 2) (ch22): "In the harmonic picture of Section 15.3, the normal modes"
- D23 (pass 2) (ch22): "In the bend and the antisymmetric stretch, every arrow"
- D23 (pass 2) (ch22): "At 667 cm⁻¹, a blackbody at that temperature"
- D24 (pass 8) (ch22): In practice "The greenhouse effect in numbers": "425.62 ppm … 278.3 ppm" → "426 ppm … 278 ppm" (new keys `s225-ip-nowp`, `s225-ip-prep`; ratio 1.53 unchanged, computed from the full values)
- D47 (ch22): New conceptual item `prc-ch22-nor-concept`, first in the 22.5 group: what a band at the same wavenumber in the infrared and the Raman spectrum says about the structure, and why it is not certain; written answer (59 words) in ch22_05_solutions.tex (new, before `prc-ch22-nor-count`); the following items renumber
- D23 (pass 2) (ch22): C22.12 key (`chl-ch22-nor-stretch`): "At 2349 cm⁻¹, the exponent"
- D23 (pass 2), style S2 (ch22): Commas the first pass missed: "For a linear molecule, the lines"; "For a diatomic molecule, a single condition"; "For H³⁵Cl, it is the fundamental"; "In the symmetric stretch, both"; Fig. 22.8 caption "In a normal mode, the atoms"; "In the symmetric stretch, the pattern"; "In the symmetric stretch, the molecule"; "For (b) to (e), the count"; "At the same wavenumber, the factor"
- D52 (ch23): "like the lines of atoms in Section 13.x" → "like the lines of atoms" (pointer that carries no step)
- D52 (ch23): "peaks at 451.0 nm, the maximum that Section 20.x quoted, yet" → "peaks at 451.0 nm, yet"
- D52 (ch23): "…of the electrons (Section 18.x)." → pointer dropped (Eq. 18.x in the same sentence points there)
- D52 (ch23): "with S the total spin quantum number of Section 18.x" → "… quantum number"
- D52 (ch23): "That of N₂, with the filled orbitals of Section 19.x, is" → "That of N₂, with only filled orbitals, is"
- D52 (ch23): "the italic absorbance A of Section 22.x" → "the italic absorbance A"
- D52, D23 (pass 2) (ch23): "transition dipole moment of Section 22.x between them" → "transition dipole moment between them"; "For a diatomic molecule, the result …"; "before parity removes Δl = 0 (Section 17.x)" → pointer dropped (the parity rule two sentences later keeps its pointer); "the spin rule of Section 18.x" → "the spin rule of atoms" (its reason follows in the sentence)
- D52 (ch23): "as Section 17.x found for atomic d orbitals" → "as atomic d orbitals do"
- D23 (pass 2) (ch23): "In molecules that contain heavy atoms, the spin rule …"
- D52 (ch23): "the faint symmetry-forbidden bands that Section 21.x mentions. Benzene's weakest band (Section 16.x) is" → "faint symmetry-forbidden bands. Benzene's weakest band is"
- D23 (pass 2) (ch23): "On a plot of potential-energy curves (Section 19.x), the jump is …"
- D23 (pass 2) (ch23): Example 23.1 (`ex-ch23-ele-fc`): "With the magnitude of ΔRe equal to 4.2 pm, the exponent …" (comma added); "For I₂, the same steps give …"
- D52 (ch23): "broaden each line (Section 22.x)" → pointer dropped
- D52, D23 (pass 2) (ch23): "…rather than the wavelengths, as Section 22.x found for β-carotene and benzene." → "…rather than the wavelengths."; "For these polyatomic groups, the general-chemistry names …"; "the numbered symmetry names of Section 19.x" → "… of diatomic molecules"
- D52 (ch23): "move to longer wavelengths (Sections 15.x and 20.x)" → pointer dropped (the lead already points to 20.x)
- D52 (ch23): "nearly forbidden by the local symmetry (Section 21.x)." → pointer dropped
- D23 (pass 2) (ch23): "In a d–d transition, an electron …"; "In a charge-transfer transition, an electron …"
- D47 (ch23): New conceptual item `prc-ch23-ele-concept`: why the argument "the electron jumps faster than the nuclei move, so the molecule arrives at rest in the lowest vibrational level" is wrong, and when it holds. Written answer of about 60 words (the nuclei keep their positions, not their vibrational state; landing in the upper levels that overlap; v′ = 0 only for curves with minima at nearly the same bond length and of nearly the same shape, after flag S1). No script function. Practice items of the chapter renumber by one from P23.1 (and by two from P23.17); all references are `\ref`
- D23 (pass 2) (ch23): `prc-ch23-ele-energy` (P23.5, now P23.6): "At 319 nm, this gives …"; "At 446 nm, the same steps give …"; `chl-ch23-ele-progression` (C23.3): "In a parabola of that frequency, the vertical transition …"
- D23 (pass 2) (ch23): "From the lowest level of T₁, the molecule returns …"
- D24 (pass 8), D52 (ch23): "in water at 298.15 K, the diffusion-controlled rate constant of Eq. 12.x is k_d = 7.43 × 10⁹ L mol⁻¹ s⁻¹, as Section 12.x found." → "in water at 25 °C (`s232-kd-tc`), … is k_d = 7.43 × 10⁹ L mol⁻¹ s⁻¹." (the standard temperature is not meant; the Eq. pointer stays)
- D23 (pass 2) (ch23): "At r = R₀, the efficiency is one half"
- D24 (pass 8) (ch23): `prc-ch23-flu-spectrin` (P23.12, now P23.13): "diffusion-controlled rate constant in water at 298.15 K" → "at 25 °C"
- D23 (pass 2) (ch23): "In the limit k_p ≫ k₁₀, it approaches one"; "In the steady state, the last equation alone gives"
- D23 (pass 2) (ch23): Example 23.3: "In 10.0 s, the lamp delivers …"
- D47 (ch23): New conceptual item `prc-ch23-las-concept`: why a four-level laser runs continuously on a modest pump while ruby needs an intense flash, in terms of the lower laser level. Written answer of about 55 words. No script function
- D23 (pass 2) (ch23): `prc-ch23-las-column`: "At 253.65 nm, ozone has …"
- D23 (pass 2; flags ST1, ST2) (ch23): Commas after 17 more introductory phrases ("In a linear molecule, the …"; "With ΔRe = 35.84 pm, the exponent …" in `ex-ch23-ele-fc`; "In a gas at low pressure, …"; "In an octahedral complex, …"; "At wavelengths beyond about 630 nm, …"; `prc-ch23-ele-nimn` "In a tetrahedral complex, …" and its solution "In the octahedral complex, …"; `chl-ch23-ele-progression` "With s = 25.9, they grow"; "From the lowest level of S₁, …"; "Toward both ends of that band, …"; `prc-ch23-flu-heavy` "Without the heavy atom, …"; `chl-ch23-flu-steady` "In the steady state, …"; "In an ordinary sample, …"; "With dN₁/dt = 0, we find"; "In the steady state, each level …"; "In the helium–neon laser, each red photon …"; `prc-ch23-las-oatom` "At 220 K, the factor …"), and one in the new concept solution `prc-ch23-ele-concept`
- D23 (pass 2) (ch24): "For $I=\tfrac12$, there are two levels"
- D23 (pass 2) (ch24): "For $I=1$, the three levels"
- D23 (pass 2) (ch24): "For a moment μ in a field $B_0$, the torque"
- D23 (pass 2) (ch24): "In the classical picture, we write"
- D23 (pass 2) (ch24): "At any other frequency, the field drifts"
- D23 (pass 2) (ch24): "in the 9.40 T magnet, its error reaches"
- D23 (pass 2) (ch24): Example 24.1: "In the 9.40 T magnet, the excess is larger"
- D23 (pass 2) (ch24): "In the same way, the three methyl protons"
- D23 (pass 2) (ch24): "For a real pair of lines, we take"; "On a 400 MHz spectrometer, the two lines lie"
- D47 (ch24): New conceptual item `prc-ch24-shi-concept`: why ethanol's OH signal is a triplet in some samples and a single line in others, and what a trace of acid does; written answer of about 55 words (residence time against 1/J; acid speeds the exchange and averages the coupling away). No script function. Practice items of 24.2 renumber by one (P24.7 → P24.8 …) and those of 24.3 by two; all references are `\ref`
- D23 (pass 2) (ch24): P24.7 (now P24.8): "At 600 MHz, they lie at"
- D23 (pass 2) (ch24): C24.5: "On a 400 MHz spectrometer, one ppm is"; "(b) At 800 MHz, the same"; "from Eq. 11.x, the entropy factor cancels"
- D23 (pass 2) (ch24): "In a 3 T scanner, the water protons"; "For one kind of proton, it is"; "In the human liver at body temperature, the protons"; "For an exponential decay, the full width"; "In liquids and in tissue, T₂ is"; "In a real magnet, the field also varies"
- D23 (pass 2) (ch24): (Eq. 24.13 keeps its v1 two-line form: set on one line it was 368 px wide at 320 px, build flag B1) "After a 90° pulse, $M_z(0)=0$ …; after a 180° pulse, …"; "At $t=0$, the equation …, and for times much longer than $T_1$, the exponential vanishes"
- pass 1, D23 (pass 2) (ch24): "…, and 0.xx for the fluid"; "In this "T₂-weighted" image, the fluid appears"
- D23 (pass 2) (ch24): "in a field B, its two spin states"; "with h = 2πħ, the ratio is"; "By Eq. 24.15, the resonance lies"; "With n equivalent protons, the line splits"
- D47 (ch24): New conceptual item `prc-ch24-pul-concept`: why the 180° pulse of a spin echo undoes the loss from an uneven magnet but not transverse relaxation; written answer of about 55 words (static offsets reverse and catch up; fluctuating local fields change a moment's frequency at random). No script function
- D23 (pass 2) (ch24): P24.15 (now P24.17): "For an exponential decay with time constant T₂, the full width"
- D24 (fix step, style S11) (ch24): "differ only in the third" → "first differ in the third"
- D23 (pass 2; fix step, style S4–S8) (ch24): "On the semi-log plot of the Math note, its logarithm"; Fig. 24.6 caption "for lines of equal width, the derivative swings"; "when the protein holds it rigid, they broaden"; "In an ordinary sample, the OH proton"; P24.16 (now P24.18) "After a 90° pulse, $M_z(0)=0$"; P24.17 (now P24.19) "(b) By Eq. 24.14, the frequency changes"; P24.7 (now P24.8) "On the δ scale, the multiplets"; C24.2 "(c) At $t=0$, the vector lies"
- D23 (pass 2; fix step, style S8, build B3) (ch24): P24.17 (now P24.19, prc-ch24-pul-head): "(b) By Eq. 24.14, the frequency changes by"
- D23 (pass 2; fix step, style S8, build B3) (ch24): P24.16 (now P24.18, prc-ch24-pul-recover): "After a 90° pulse, $M_z(0)=0$"
- D24 (fix step, numbers N2, N3) (ch24): `s243-f2-tmax` now derived from TSHOW (60, unchanged), `s243-ex-ln2` from math.log(2) (0.69315, unchanged); stale RT comments updated. Output unchanged
- D8 (ch25): Before you start: "partial derivatives (Section 0.2)" added after Stirling's approximation (the new Derivation uses them)
- D8 (ch25): "the Derivation" (now ambiguous, two Derivations in 25.1) → "Derivation~\ref{der-ch25-bol-ratio}"; at 342 and in the P25.6 solution "The argument of Derivation 25.2 …", so that no sentence opens with a cross-reference
- D23 (pass 2) (ch25): Commas after "For fixed fractions $N_i/N$", "As $T\to\infty$", and "In $S=k\log W$" (caption)
- D47 (ch25): Conceptual item `prc-ch25-bol-concept`: why the single most probable configuration, which holds only a tiny share of the microstates, still gives the equilibrium populations. Written answer of about 55 words (its neighbors hold nearly all microstates, Fig. 25.2; distinguishable configurations are outweighed)
- D8 (ch25): C25.2 gains part (e): repeat (b) with the multipliers of Derivation 25.1; solution: $N_i/N=\mathrm{e}^{-\alpha}\mathrm{e}^{-i\beta\Delta\varepsilon}$ gives $N_0N_2=N_1^2$ without eliminating a population; Answer line extended. No new numbers
- D23 (pass 2) (ch25): "For surroundings at any positive temperature, the exponent"
- D24 (pass 8) (ch25): Kept from version 1 on purpose (explicit rounding with a comment): O₂'s a-state factor follows the printed $x=38.2$ (a two-figure factor of a negligible term), and P25.9's chain from the printed $x=1.150$ (its answers, 21.6% and 1.463, are the same from the unrounded $x$)
- D23 (pass 2) (ch25): Commas after "At 298 K", "For $T\ll\Theta_\mathrm{V}$", "For $T\gg\Theta_\mathrm{V}$", "In a real molecule"
- D23 (pass 2) (ch25): Commas after "Above a few $\Theta_\mathrm{R}$", "In $\mathrm{N_2}$", "For $\mathrm{H_2}$", "Along each direction of travel", "At its boiling point", and "At higher reduced temperature" (Fig. 25.6 long description)
- D24 (pass 8) (ch25): Quick example and the equipartition sentence: "the standard temperature, 298.15 K" → "room temperature, 298 K" (new key `s254-Troom`); `s254-qe-ratio` 103.7 unchanged; `s254-eqv-x` 11.38 → 11.39 (at 298 K); `s254-eqv-frac` unchanged
- D23 (pass 2) (ch25): Commas after "Above about 1000 K", "In terms of $\beta$", "For $x\ll1$", "For $x\gg1$"
- D47 (ch25): Conceptual item `prc-ch25-ene-concept`: why chlorine's electronic heat capacity rises and falls while nitrogen's vibrational share rises toward $R$ and stays. Written answer of about 60 words (a ceiling on the energy of two levels against an endless ladder; the heat capacity is the slope)
- D8, build B2 (ch25): The display of $F$ set on two aligned lines, broken before $-\beta\sum_iN_i\varepsilon_i$, so that it fits a 320 px screen
- D8, build B1 (ch25): The display of $\partial\ln W/\partial N_i$ set on three aligned lines, broken at both equals signs (it widened the 320 px page to 396 px)
- D8, style S3 (ch25): Math note added in the Derivation: a partial derivative is the ordinary derivative taken while every other population is held fixed (first use in the chapter)
- D8, D23, style S1, S8 (ch25): "For a large sample, nearly all …"; "With the levels, and hence the volume, fixed," → "With the levels fixed, and with them the volume," (one "hence" fewer)
- D23 (pass 2), style S6 (ch25): Nineteen more commas after introductory phrases: "For a molecule in a gas,", "In Section 4.1,", "In Section 25.1,", "For an atom with two levels,", "For a ladder of levels that never ends,", "At 2100 K,", "For nitrogen in room air,", "At 50 K," (twice), "In 1927,", "For the stiff bond of nitrogen,", "In the Einstein model of Section [ref],", "For nitrogen at room temperature,", "Between 40 K and 60 K,", "For $N=100$,", "At 300 K," (P25.4), "In the same flame,", "In the sealed bulb,", "At 77.35 K,"
- NEW-ch26-1 (ch26): Before you start: "partition functions of Chapter 25 (Section 25.4)" → "(Sections 25.2–25.4)" (`sec-ch25-partition`–`sec-ch25-energy`)
- D23 (pass 2) (ch26): "In the canonical ensemble, every copy"; "For a single atom, this is"; "In the Einstein model, each atom"; "Without interactions, that factor" (the last against the misreading "interactions that factor")
- D47 (ch26): New conceptual item `prc-ch26-can-concept` (why a gas of identical atoms needs the $N!$ and an Einstein crystal does not), written answer of about 60 words (shortened after style flag S3), no script function. The items of 26.1 renumber by one (v1 P26.1 → P26.2 …); all references are `\ref`
- D23 (pass 2) (ch26): "(b) At constant $V$ and $N$, only the third term"; "for $N$ molecules, $C_V/k_\mathrm{B}$"; "(b) For $N=1$, it is"; "In the volume $2V$, each molecular partition function"; "(c) For $N=N_\mathrm{A}$, the excess"
- D23 (pass 2) (ch26): "For the same reason, $N\ln N$"; "As $T\to0$, only the lowest states"; "Over all five stable noble gases, the largest"; "As $T\to0$, the logarithm"; "When $\Theta_\mathrm{V}\gg T$, both terms"; "In 1932, Clayton and Giauque"; "In 1911 and 1912, Otto Sackur"
- D23 (pass 2) (ch26): "(a) In Eq. 26.9, only $p^\circ$"; "(b) At constant temperature, $V_\mathrm{f}/V_\mathrm{i}$"; "(a) At 20.37 K, the thermal wavelength"; "In its lowest vibrational level, hydrogen's rotational constant"
- D23 (pass 2) (ch26): "and with $G=H-TS$, the Gibbs energy"; "At the standard pressure $p^\circ=1$ bar, it is fixed"; "At 1000 K, the computed and tabulated values"; "As $T\to0$, the exponential"; "At $p=p^\circ$, this is"; "At 1000 K, the logarithm"; "By Eq. 26.17, the equilibrium constant"; "For the isotope exchange, the slope is small"
- D47 (ch26): New conceptual item `prc-ch26-equ-concept` (why a dissociation constant reaches 1 while $RT$ is far below the bond energy, read from the two parts of Eq. 26.14), written answer of about 60 words; its one number, the factor $\mathrm{e}^{-12.3}$ of iodine near 1450 K, comes from the existing keys `s263-k1-ratio` and `s263-k1-T`. The items of 26.3 renumber by one
- D23 (pass 2) (ch26): "By the chain rule, the derivative"
- D23 (pass 2) (ch27): Comma after "At 298 K", "and at 298 K", "For a doublet complex", "In the fluorine–methane complex", "Like any dimensionless equilibrium constant", "In 1935" and "In the same year" (A look back), "For F + CH₄" (C27.3 solution), "In the sense of $S=k_\mathrm{B}\ln W$" (C27.5 solution); the last three after style Y6
- D47 (ch27): New conceptual item `prc-ch27-rat-concept` (why the mass of the complex drops out of $k_\mathrm{B}T/h$, and where the masses do enter), written answer of about 55 words (style Y9), no script function. The items of 27.1 renumber by one (v1 P27.1 → P27.2 …); all references are `\ref`
- D23 (pass 2) (ch27): "For a reaction between two molecules, this ratio"; "for hydrogen and deuterium, nearly everything cancels"
- D23 (pass 2) (ch27): "For a first-order step, $K^\ddagger$ is a pure number"; "In Section 11.1, a negative entropy"; "For a first-order step, the count carries"
- D23 (pass 2) (ch27): "For a low barrier, the difference"
- D23 (pass 2) (ch27): "In the ratio $K^\ddagger(\mathrm{H})/K^\ddagger(\mathrm{D})$, only"; "In the simplest assumption, the stretch"; "In $k_\mathrm{H}/k_\mathrm{D}$, every factor"; caption "In the activated complex, the stretch"; "In the limit of high temperature, the exponent"
- D47 (ch27): New conceptual item `prc-ch27-act-concept` (why a zero-point isotope effect shrinks on heating, and what a large, temperature-independent effect suggests), written answer of about 55 words (style Y9), no script function. The items of 27.2 renumber by one (v1 P27.7 → P27.8 …)
- D23 (pass 2) (ch27): "In $\mathrm{F}+\mathrm{CH_4}$, two molecules"; "In Eq. 27.6, the factor"
- D5 (fmbm): MIT license (© 2026 Oliver Steinbock) for scripts and build files; CC BY 4.0 notice for text, figures and the data collections, with what it does not cover
- D5 (fmbm): GUST Font License and manifests beside the TeX Gyre files (copied unchanged from MiKTeX); README names the license of each font file (STIX Two Math's OFL text was already there; Inter is not in the repository)
- D1 (fmbm): GitHub "Cite this repository" file: OS as author, version 2.0, "written with Claude Opus 5.5 (Anthropic)"
- D6, NEW-fm-1 (fmbm): "…following rules written for this book, and were reviewed in part by Oliver Steinbock." → "…following rules written for this book, and Oliver Steinbock reviewed samples of them as they were written. Version 2 was revised in response to his reading of the whole of version 1 and to an independent review by ChatGPT (OpenAI); a reply letter in the repository answers every point."
- D30 (accuracy ripple) (fmbm): Colophon "Typeset … in TeX Gyre Termes and TeX Gyre Heros; cover in Inter." → "…TeX Gyre Heros, with the Greek ν from STIX Two Math; cover in Inter." (the infrastructure now embeds STIX Two Math for ν)
- D34 (fmbm): New sentence after "…computed by a short script from those values.": "Values that the book calls measured include evaluated reference data, such as the fluid properties that the NIST Chemistry WebBook computes from reference equations fitted to many experiments." (requested by the Chapter 1, 2, 5 and 9 leads)
- D7, NEW-fm-2, D6 (fmbm): TODO comment and "The agents made mistakes, and the checkers caught most of them." → "…and their checkers caught many of them."; new sentence after the nitrogen dioxide example: "Oliver Steinbock then read all of version 1, and an independent review by ChatGPT (OpenAI) found [N] errors and [M] smaller problems in its 630 pages; version 2 answers both reviews." N and M are placeholders (`\opchemreviewerrors`, `\opchemreviewproblems`) until the reply letter gives the confirmed counts. "as they do in every first edition" → "as they do in every textbook" (version 2 is not a first edition)
- D34 (fmbm): New sentence in the Data opening: "Values that the text calls measured include evaluated reference data, such as fluid properties computed from reference equations fitted to many experiments."
- D28, NEW-bm-6 (fmbm): Placeholder comment "Character tables … come here with Part IV" removed; nothing printed changes
- NEW (chapter merges) (fmbm): Curated labels for three registry entries that the Chapter 6 and 8 leads added after the infrastructure run (`species.He.lambda_point_svp`: "Lambda-point temperature (liquid helium-4, on the vapor-pressure curve)"; `species.AgCl.log_beta1_aq_wateq4f`, `log_beta2_aq_wateq4f`: "log₁₀K of formation of AgCl(aq) from Ag⁺(aq) and Cl⁻(aq) (298.15 K)" and the AgCl₂⁻ analog); short source names "WATEQ4F" and "BIPM ITS-90"; the BIPM entry's check record (page and quotation) is not printed (D51). Without the labels the generator stops (NEW-bm-1)
- D10 (images): the plate's entry replaced by the new page's (license PD-US, modification "cropped the blank top margin (425 of 2181 px) to just above the heading 'III.'"); the plate file removed from `book/`. History `carnot-plate-1824` is kept in the registry, now describing an image no longer printed
- D10 (images): source for the caption's French wording, "la chute des pluies et des autres météores" (Wikisource transcription of the 1824 text, read through the Wikisource API), and for the sense of "météore" (Dictionnaire de l'Académie française, 8th ed., read on CNRTL)
- D13 (images): format conversion only: Wikimedia's own PNG rendering of the SVG (3840 px thumbnail, fetched from thumb.wikimedia.org; it sets the labels in DejaVu Sans as the SVG asks; a local MuPDF rendering substituted a serif font, and no local renderer had DejaVu Sans), flattened on white, scaled to 2560 × 1160, grayscale. Credit: "converted from SVG to PNG; content unchanged"
- D14 (images): panels (a) and (d) of Liu et al. 2019, Figure 5 (CC BY 4.0), cropped at the panel seams found from the pixel rows (392 × 294 px each), set side by side with a 12 px white gap, both brightened by one gamma, out = 255 (in/255)^0.70 (mean gray 68.6 → 100.2 and 66.0 → 97.7); labels, data bars and scale bars kept
- D14 (images): aging temperature 750 °C and times (a) 10 min to (e) 300 min from the article's Figure 5; the metallurgy of the two sentences quoted from the article's introduction, abstract and Section 3 (read on the PMC copy, 2026-11-22). New keys `s93-igc-T` (750), `s93-igc-TK` (1023), `s93-igc-t1` (10), `s93-igc-t2` (120); no other value of `compute/out/ch09_03.tex` changed
- D14 (ripple) (images): the nerve-membrane figure, Figure 9.3 in version 1, is now Figure 9.5 (all references through `\ref`)
- D17 (images): the five sizes labeled in the photo, 2.0, 2.5, 3.0, 3.9, 4.2 nm, source the Commons file; keys `s152-qd-photo-d1` … `-d5`; no other value of `compute/out/ch15_02.tex` changed
- D17 (ripple) (images): the barrier figure becomes 15.5 and the quantum corral 15.6 (references through `\ref`); the corral's `used_in` changed to "Section 15.2, Figure 15.6". `spec/figures_and_accessibility.md` §1 still says "the quantum corral of Figure 15.5" (a rule file; left for OS)
- D19 (images): cropped to the top engraving (box 10, 26, 700, 546 of the 730 × 1030 scan), removing the printed caption, Fig. 16 and the show-through near the caption; saved as PNG (lossless); public domain
- D19 (images): the instrument of the 1860 memoir (slit tube, prism, telescope; read in Brace's 1901 translation, pp. 102–103, Internet Archive text) and the engraving's book and year (Vibert, 1907, per the file page); keys `s173-kb-year` (1860, from the existing history entry `kirchhoff-bunsen-solar-sodium-1860`) and `s173-kb-eng-year` (1907)
- D19 (ripple) (images): the Stern–Gerlach schematic becomes 17.8 and the level diagram 17.9 (references through `\ref`)
- 4 Fig. 7.6 (red blood cells) brighter (os_rc): Gamma 0.75 (midtones lifted, black and white unchanged; mean gray 105 → 124), from the kept original. images.json: modification and credit ("converted from SVG to PNG and brightened"); note that the change is a recorded exception, approved by OS, to the "unmodified only" rule for CC BY-SA (§1a), as for D17; the image stays CC BY-SA 3.0. Credits page regenerated.
- reader R1, D46 (readers): "In transition-state theory every complex crosses the top at the rate $k_\mathrm{B}T/h$, and no mass appears in it (Section 27.1)." → "In transition-state theory a heavier complex crosses the top more slowly, but proportionally more complexes sit there, so the mass cancels and the crossing contributes the same $k_\mathrm{B}T/h$ to every reaction (Section 27.1)."
- reader R2, D46 (readers): "and it lets every complex cross the top of the pass at the same universal rate, $k_\mathrm{B}T/h$" → "and it finds that the crossing of the top contributes the same universal factor, $k_\mathrm{B}T/h$, to every rate constant"
- reader R2, D46 (readers): "Its inverse, $h/(k_\mathrm{B}T)$, about 0.16 ps, suggests how briefly the activated complex lasts." → "…, is then the lifetime $1/k$ of the reactant." (value unchanged)
- reader R14, D6 (readers): "Finally, a chapter reader and a chapter editor read each chapter as a whole, looking …" → "Finally, chapter readers read the chapters as a whole, looking …" (in v2, three cross-chapter readers read every chapter)
- reader R14, R15, D6 (readers): "and a chapter reader and a chapter editor read each chapter as a whole. The briefs we used are in \path{work/prompts/}." → "and chapter readers read the chapters as a whole. The briefs we used are in \path{work/prompts/} and, for version 2, \path{work/v2/prompts/}."
- reader B C1, D25 (readers): Four-digit numbers ungrouped: 2,000 → 2000; 9,500 → 9500; 7,623 → 7623 (format only)
- reader B C1 (same issue), D25 (readers): Found by a scan of `compute/out` for grouped four-digit values: 4{,}096 → 4096; 2,073 → 2073; 1,600 → 1600; 1,024 → 1024 (format only; no hand-typed grouped four-digit number in `src/`)
- reader B C2, D24 (readers): "In water at 298.15 K" → "In water at 25 °C" (`\SI{\val{s122-T25}}{\kelvin}` → `\SI{\val{s122-c25}}{\degreeCelsius}`); RT and all values unchanged. The 37 °C item `prc-ch12-dif-body` and its solution keep 298.15 K, because they divide two kelvin temperatures
- reader B C3, D24 (readers): k_BT "at 298.15 K" → "at 298 K" (room temperature; `s201-kT` 0.0257 eV unchanged)
- reader B C4, D27 (readers): Step labels of the Lotka–Volterra and Brusselator displays: "(k_1)" … "(k_4)" → "(1)" … "(4)"
- reader B C5, D23 (readers): "At $t=0$ the …" → "At $t=0$, the …" (the third site found by the same scan)
- NEW-bm-8, WCAG 1.4.10 (readers): Full-book reflow check: Ch16.S1 324 px wide at 320 px. Inline chain split at the second equals sign, `$\Delta E=(2^2-1^2)\hbar^2/(2m_\mathrm{e}r^2)$ ${}=3\hbar^2/(2m_\mathrm{e}r^2)$`
- NEW-bm-8, WCAG 1.4.10 (readers): Chain split at the second equals sign: `$x/x_\mathrm{rms}=(4Dt\ln10/(2Dt))^{1/2}$ ${}=(2\ln10)^{1/2}$` (331 px)
- NEW-bm-8, WCAG 1.4.10 (readers): Chain split at both equals signs: `$k_\mathrm{B}T/(2hc\tilde{B}_0)$ ${}=6.950/(2\times1.9225)$ ${}=1.808$` (329 px; values through `\val` as before)
- NEW-bm-8, WCAG 1.4.10 (readers): Packet `$\psi$ ${}=N\exp(-x^2/(4\sigma^2))\,(\cos k_0x+\mathrm{i}\sin k_0x)$` split at the equals sign (Chx6.Sx15, 328 px)
- NEW-bm-8, WCAG 1.4.10 (readers): The inline $\langle x^2\rangle={}(2\pi\sigma^2)^{-1/2}\int x^2\exp(-x^2/(2\sigma^2))\,\mathrm{d}x$, which has no relation sign to split at (325 px), set as an unlabeled two-line `align*` display, broken before the integral; nothing moved across a fraction bar
