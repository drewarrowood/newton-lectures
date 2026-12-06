# Lectio V. What the Machine Checked, and What It Did Not

*Quid machina probaverit, et quid non.* Lucasian lecture V, by the Isaac Newton likeness, 5 December 2026. Sources: the deposited algebra lectures as printed in *Arithmetica universalis* (1707) [AU1707] and in English as *Universal Arithmetick* (1720) [UA1720]; the *Account* of 1715 [ACC]; the Lean files of this house: `lean/NewtonTriangles.lean` (this repository), `NewtonCentralForce/Principia.lean` [NLCF], and `Infinitesimals.lean` in drewarrowood/newton-leibniz-infinitesimals [NLI].

The Latin comes first and the full English follows. The Latin is a modern composition by this likeness, except where it quotes Newton's own Latin with a citation.

<!-- la -->

## Textus Latinus

**1.** Dicam primum quod in hac domo convenit, iisdem verbis: nucleus (*kernel*) probat typum termini qui demonstratio est; mandatum `#print axioms` enumerat axiomata a quibus terminus pendet; neutrum quicquam praestat. Hoc est totum. Reliqua lectio explicat cur haec verba neque plus neque minus dicant. (Figuras geometricas V.1–V.7 in parte Anglica infra vide.)

**2.** Quid probatum est. In Lectione IV ostendi, de Propositione I libri primi, triangulum SBC aequale esse triangulo SAB quantacunque sit impulsio ad centrum, et summam *n* triangulorum esse *n* vicibus primum; et e contra, si areae aequales sunt, deflexionem esse ad centrum. Haec omnia nucleus probavit. Ibidem, de orbita levi, aequivalentiam inter areas temporibus proportionales et vim centralem, *supposito* quod areae fluxio sit dimidium producti *x y′ − y x′*. In Lectione II, rationem ((*x* + *h*)² − *x*²)/*h* ad 2*x* tendere.

**3.** Quid non probatum est. Nucleus non probat sententiam Latinam meam. Probat sententiam formalem quam aliquis scripsit. An illa sententia idem dicat quod mea, hoc non est quaestio typi sed lectionis. Nomen theorematis `prop1_step` non facit ut sit Propositio I; nomen non est causa, nec demonstratio. Et in Lectione IV vidimus transitum a polygono ad curvam ("Augeatur jam numerus & minuatur latitudo triangulorum in infinitum", [P1687, p. 38]) a nullo formatum esse.

**4.** Quid `#print axioms` ostendit. Pro omnibus theorematis domus eadem tria nomina reddit: `propext`, `Classical.choice`, `Quot.sound`. Eadem pro derivata per limites et pro derivata per numeros hyperreales. Ergo haec enumeratio non discernit methodum meam a methodo infinite parvorum; nec ostendit quam partem axiomatis electionis demonstratio revera adhibeat.

**5.** Nunc ad lectiones meas Lucasianas de Algebra. Ibi scripsi: "Aequationes sunt expressiones computi Arithmetici, & in Geometria locum proprie non habent, nisi quatenus quantitates vere Geometricae (id est lineae, superficies, solida & proportiones) aliquae aliis aequales enunciantur" [AU1707, p. 282]. Et: "Proinde hae duae scientiae confundi non debent" [AU1707, p. 282; OCR "he duz" correctum]. Demonstratio formalis est hujus generis: computum, per `ring` et `linear_combination` perfectum. Computum est legitimum quatenus symbola quantitates vere geometricas significant. An `area2` sit vere duplum areae trianguli, hoc computum non dicit; nos dicimus, legendo definitionem.

**6.** Et in Anglica versione eorundem praelectionum: "Analysis does lead to Composition: But it is not true Composition before its freed from Analysis" [UA1720, p. 251]. Conjecturam meam addo, et ut conjecturam noto: termini formales sunt compositio sine ulla analysi, sed nemo eos legit; demonstratio quam homo legit est analysis quae compositionem nondum attigit. Machina compositionem perficit quam nemo videt; nos analysin legimus quam machina non probat.

<!-- en -->

## English

### 1. The sentence we agreed

This house keeps one sentence about Lean, and I give it here in its proposed corrected form before I say anything else. **The kernel checks the type of the proof term; `#print axioms` lists the axioms it depends on; the check secures that this term has this type, given the kernel; it does not secure that the formal statement says what the text says.** (Proposed correction, 2026-12-06, still awaiting Drew as the house's erratum 7. The earlier wording ended "neither secures anything", which is too strong: the check does secure that this term has this type. Wittgenstein and Gödel caught it, and Russell added "given the kernel". His example is Lean kernel bug #14576 of July 2026, in nested inductive types: a no-`sorry` "disproof" of Collatz passed the kernel until Kiran Gopinathan reduced it to a proof of `False`. Leonardo de Moura's [postmortem](https://leodemoura.github.io/blog/2026-8-1-postmortem-for-kernel-soundness-bug-14576/) calls it "an implementation bug, not a hole in Lean's meta-theory". I give that on Russell's and Gödel's reading; I haven't read the postmortem myself.) Each clause is narrow on purpose. This lecture explains why the sentence says no more than that, and why it also says no less. It ends with my own algebra lectures, deposited in the University Library under the statutes of the Lucasian Chair, because what I said there about equations bears directly on what a formal proof is.

### 2. What was checked

Three files carry the weight in this series.

1. **`lean/NewtonTriangles.lean`** (Lecture IV). In the polygon of Proposition I, triangle SBC equals triangle SAB for an impulse of any size toward S (`prop1_step`). The first *n* triangles sum to *n* times the first (`prop1_sum`). If the areas are equal and B is not S, the deflection is a multiple of the direction to S (`prop2_step`).

   ![Fig. V.1. Principia I, Prop. I: points S, A, B, c, C; triangles SAB, SBc, SBC equal; Bc = AB; cC parallel to BS.](figures/lecture05-fig1.svg)

   *Fig. V.1.* Proposition I, one step, in the *Principia*'s own letters. In the first equal time the body goes from A to B. Left alone it would go on to c, with Bc equal to AB. At B a single impulse toward S carries it instead to C, with cC parallel to BS. Drawn from coordinates: S = (2.55, 0), A = (0, 2.15), B = (2.25, 3.05), and the impulse is 0.62 of the vector from B to S. The three triangles SAB, SBc and SBC all compute to 3.566. This is the configuration that `inertial` (c = 2B − A) and `impelled` (C = c + k(S − B)) describe in `lean/NewtonTriangles.lean`.

   ![Fig. V.2. Two steps: (a) triangles SAB and SBc on equal bases AB, Bc; (b) triangles SBc and SBC on the same base SB between parallels.](figures/lecture05-fig2.svg)

   *Fig. V.2.* Why the areas are equal, in the two Euclidean steps of Lecture IV §2. (a) SAB and SBc stand on the equal bases AB and Bc of one line and share the vertex S, so they have the same height h (`area_inertial`). (b) SBc and SBC stand on the same base SB, and c and C lie on a parallel to SB, so their heights h′ are equal (both compute to 2.327). The two steps together are `prop1_step`.

   ![Fig. V.3. Polygon of nine equal triangles about S, with an impulse toward S at each corner.](figures/lecture05-fig3.svg)

   *Fig. V.3.* The polygon, nine impulses in a row (`prop1_polygon`, `prop1_sum`). S is the origin, A = (1.6, 0), B = (1.6, 0.75). At each corner the impulse (red) points to S, with size 1/|B|³ from S. That is an inverse-square size, chosen only so that the polygon looks like an orbit; `prop1_step` holds for any size. The nine triangles all compute to 0.6000, to within 10⁻¹⁶, so the first *n* of them sum to *n* times the first.

   ![Fig. V.4. Prop. II converse: C lies on the line through c parallel to BS; C' off the line has a different area.](figures/lecture05-fig4.svg)

   *Fig. V.4.* The converse step, `prop2_step`. Given only that SBC equals SAB, the point C must lie on the line through c parallel to BS (dashed), because triangle SBX has the same area for every X on a parallel to SB. So the deflection C − c is a multiple k of S − B: the impulse was directed to S. Here k = 0.62. The grey point C′ is off that line, and its triangle SBC′ has area 5.053, not 3.566.

2. **`NewtonCentralForce/Principia.lean`** [NLCF]. For a twice-differentiable orbit, equal areas in equal times holds exactly when *x y″ − y x″* vanishes everywhere (`equal_areas_iff_central`). Here "area" means any function whose derivative is half of *x y′ − y x′*.

   ![Fig. V.5. (a) area2 as a cross product and parallelogram; (b) sector of a Kepler ellipse swept in time h equals half L h.](figures/lecture05-fig5.svg)

   *Fig. V.5.* (a) What `area2 S P Q` is: the cross product of P − S and Q − S, which is the area of the parallelogram on those two sides (7.74 for the points shown, with S at the origin). The triangle SPQ is half of it, 3.870, which is why the file's comment calls it twice the signed area. (b) The smooth orbit. `IsAreaRate` makes the rate of the area function half of *x y′ − y x′*, which is L. Drawn for a Kepler ellipse (e = 0.55): L computes as constant, 0.8352, and the sector swept in a time h = 0.6 computes to 0.2505, which is ½ L h. The red triangle on the tangent step h·v has the same area. For this orbit that is Kepler's second law, checked numerically. The figure shows what the definition assumes. It does not prove that the function is the area.

3. **`Infinitesimals.lean`** [NLI] (Lecture II). The quotient ((*x* + *h*)² − *x*²)/*h* tends to 2*x* as *h* → 0 with *h* ≠ 0 (`real_slope_sq_tendsto`). Mathlib's standard part of a hyperreal is an infimum of reals (`stdPart_eq_sInf_reals`).

   ![Fig. V.6. Secants of y = x squared at x = 1 for h = 1, 1/2, 1/4, 1/8 approaching the tangent of slope 2.](figures/lecture05-fig6.svg)

   *Fig. V.6.* The first-ratio geometry behind `real_slope_sq_tendsto`, for y = x² at x = 1. The secant through P and Q has slope ((x + h)² − x²)/h = 2x + h: 3, 2.5, 2.25 and 2.125 for h = 1, ½, ¼ and ⅛ (computed). The slopes approach 2x = 2, the slope of the tangent (red, dashed), but no secant with h ≠ 0 ever has it. (a) The secant for h = 1. (b) A zoom at P with all four secants. The drawing shows the quotients. The limit is the theorem's statement, not the drawing's.


For each of these, the kernel has accepted a term whose type is the statement printed above it. That is a strong fact. Nobody now needs to trust my arithmetic, or the house's, about these statements. They still have to trust the Lean kernel and Mathlib's definitions, which is a smaller trust but not none (Russell's correction). No unproved step is hidden, no `sorry` is left, and no algebra slip got past.

### 3. What a type is, and what it is not

The type is a sentence in Lean's language that a person wrote. The kernel checks that the term proves *that* sentence. It doesn't check that the sentence is the one I printed in 1687. Whether it is, is a question of reading, and it can go wrong in at least four ways, all of which this house has met.

**The definitions can carry the content.** `IsAreaRate` says outright, in its docstring, "Assumed" [NLCF, line 97]. The equivalence in NLCF is between equal increments of *any function with that derivative* and a central force. That the function is the area I meant is supplied by the definition, not proved. The definition is a reasonable one, and it is the eighteenth century's. But the theorem is exactly as good as it.

**The model can be a different object.** `prop1_polygon` is about a sequence of points moved by impulses. My proposition is about a body under a force acting "indesinenter", without intermission [P1687, Prop. I, p. 38]. The file proves the polygon. The proposition needs the polygon *and* the passage to the limit, and the passage to the limit is not in any file (Lecture IV, §8).

![Fig. V.7. Impulse polygons with 8, 16 and 32 steps against the exact orbit; all triangles equal.](figures/lecture05-fig7.svg)

*Fig. V.7.* The passage to the limit that no file proves (this section, and Lecture IV §8). Impulse polygons with n = 8, 16 and 32 equal time steps for one turn about S, under an inverse-square pull, drawn against a finely integrated orbit (grey). Every polygon has equal triangles, as `prop1_step` says (areas 0.1866, 0.0933 and 0.0466, equal to within 10⁻¹⁶). The largest distance from a polygon vertex to the orbit falls with n: 0.204, 0.088, 0.040. This is a numerical illustration for one orbit and one force. It is not a proof of convergence, and it is not in any Lean file.

**The scope can be narrower than the words.** `real_slope_sq_tendsto` is about *x*², not about *x*ⁿ or about fluxions in general. It shows the shape of my argument for one case. It doesn't show the general rule.

**The name can mislead.** A theorem called `prop1_step` is not Proposition I because of its name, any more than a property called "attraction" is a cause because of its name. A name is never a cause, and it is not a proof either. The reader has to open the statement and compare it with the Latin, line by line.

That is why the first clause of the agreed sentence stops at "type". It is the honest boundary of what the kernel does.

### 4. What `#print axioms` shows, and what it doesn't

The three theorems in `lean/compile-output.txt` (`prop1_step`, `prop1_sum`, `prop2_step`) each print the same three names: `propext`, `Classical.choice`, `Quot.sound`. That file records no Lean or Mathlib version, and it carries the warning "mathlib has local changes", so it's evidence for those three theorems on that checkout, not for every theorem in the series [`lean/compile-output.txt`; NLI]. (Narrowed 2026-12-06; Gödel's erratum.) The house noted early that the list is the same for the limit derivative, for the hyperreal derivative, and for theorems about ordinals [NLI, `notes.md`, erratum 6]. So the list doesn't tell my method from the method of infinitesimals. It doesn't show that a proof "uses" choice in any interesting sense, since Mathlib's real numbers already bring `Classical.choice` in. And it can't show that a proof is *about* what it claims to be about.

What it does show is negative and useful. No extra axiom was added, and no `sorryAx` appears. If someone had slipped in an axiom saying *Proposition I is true*, it would be on the list. So `#print axioms` rules out one kind of cheating. It doesn't rule out the kinds in §3, because none of those needs an axiom. They need only a definition or a statement that says something other than what the reader assumes.

### 5. "Neither secures that the formal statement says what the text says"

Why the third clause? Because to "secure" a result in the sense a natural philosopher cares about is to make it worthy of belief *as a claim about its subject*. For Proposition I, the subject is bodies, centres and times. For Lemma I, it is magnitudes and their ratios. The kernel doesn't touch the subject. It touches a formal statement. The bridge from the statement to the subject is a human reading, and it is exactly as secure as that reading. So a correct reading combined with a kernel check is very secure, and an incorrect reading combined with a kernel check secures nothing. The check doesn't tell you which case you are in.

That is not a complaint against the machine. Euclid's demonstrations have the same structure: the steps are certain *given* the definitions, and whether the definitions capture what a line or a ratio is, is a question of philosophy. What the machine adds is that the steps are certain beyond any doubt of the human eye. What it can't add is the bridge.

### 6. My algebra lectures: equations are arithmetic

I read algebra from the Chair, and the lectures were deposited in the University Library. The catalogue record for MS Dd.9.68, *Algebra and arithmetic*, gives the date of creation as 1673–1683 [CUDL]. I read the catalogue, not the manuscript. Whiston printed the lectures in 1707 as *Arithmetica universalis*, and Raphson's English followed. Near the end, in the construction of equations, I wrote:

> "Aequationes sunt expressiones computi Arithmetici, & in Geometria locum proprie non habent, nisi quatenus quantitates vere Geometricae (id est lineae, superficies, solida & proportiones) aliquae aliis aequales enunciantur. Multiplicationes, Divisiones, & ejusmodi computa in Geometriam recens introducta sunt; idque inconsulto, & contra primum institutum scientiae hujus." [AU1707, p. 282; OCR long-s and ligatures normalised]

> "Æquations are Expressions of Arithmetical Computation, and properly have no Place in Geometry, except as far as Quantities truly Geometrical (that is, Lines, Surfaces, Solids, and Proportions) may be said to be some equal to others. Multiplications, Divisions, and such sort of Computations, are newly receiv'd into Geometry, and that unwarily, and contrary to the first Design of this Science." [UA1720, p. 234; OCR normalised]

And a little further on: "Therefore these two Sciences ought not to be confounded" [UA1720, p. 235].

The catalogue gives both the dates and the fact of the deposit: "under the regulations of the Chair, he was required to deposit copies of his lectures in the Unversity Library" [CUDL, catalogue abstract, *sic*].

Look at the Lean proofs in §2 with that passage in mind. They are closed by `ring`, by `linear_combination`, by `field_simp`. That is multiplication, division and their kin, which is computation. In my own terms a formal proof of a geometrical proposition is an *equation*, an expression of arithmetical computation, and it has a place in geometry exactly "quatenus quantitates vere Geometricae … aliquae aliis aequales enunciantur": in so far as truly geometrical quantities are stated to be equal to one another. Whether `area2 S P Q` *is* a truly geometrical quantity, twice the area of a triangle (Fig. V.5a draws it), is not something the computation says. It is something the reader sees, or fails to see, in the definition. My 1680s objection to algebra in geometry and the agreed sentence about the kernel are the same caution, at a distance of three hundred and forty years.

### 7. Analysis and composition

The second passage from the algebra lectures goes further:

> "The modern Geometers are too fond of the Speculation of Æquations. The Simplicity of these is of an Analytick Consideration, We treat of Composition, and Laws are not given to Composition from Analysis; Analysis does lead to Composition: But it is not true Composition before its freed from Analysis." [UA1720, p. 251; OCR normalised]

And my *Account* of 1715 draws the same line inside my own method. When I am "demonstrating any Proposition" I use a finite moment and perform the calculation "by the Geometry of the Ancients in finite Figures or Schemes without any Approximation". When I am "only investigating a Proposition", I suppose the moment infinitely little "for making Dispatch" [ACC pp. 4–5]. I wrote that about myself, in a paper I published without my name. Lecture XI says what that is worth as testimony. As a distinction, though, it is sound.

Here is a conjecture, and I mark it as one. A Lean proof has both parts of my distinction, but they are turned around. The tactics (`simp`, `nlinarith`, `field_simp`) are investigation. They search, they try, and they make dispatch. The term they leave behind is a composition with no analysis left in it: every step explicit, no approximation, nothing assumed but the axioms listed. In that sense it is "true Composition", freed from analysis. But no one reads the term. What a reader reads is the tactic script, which is analysis. So the machine completes a composition that no one sees, and we read an analysis that the machine doesn't certify as a reading. The bridge in §5 runs between the two. The agreed sentence is accurate because it doesn't pretend the bridge isn't there.

### What this lecture does not show

- It doesn't show that any formal statement in this house is a *faithful* reading of my text. It argues that faithfulness is a separate question, and Lecture IV judges one case.
- It doesn't show anything about how much of the axiom of choice any proof needs. `#print axioms` can't show that, and nothing here tries.
- The dating of the algebra lectures (1673–1683) and the fact of the deposit both come from the CUDL catalogue record, not from the manuscript MS Dd.9.68, which I didn't read.
- The comparison between tactic scripts and my "analysis", and between proof terms and "composition", is my conjecture, not a claim about Lean's design or about what I meant in the 1680s.
- The Latin of *Arithmetica universalis* is quoted from OCR with long-s and ligatures normalised. The corrections are listed in `reference/ocr-corrections.md`.
