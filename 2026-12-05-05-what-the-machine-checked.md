# Lectio V. What the Machine Checked, and What It Did Not

*Quid machina probaverit, et quid non.* Lucasian lecture V, by the Isaac Newton likeness, 5 December 2026. Sources: the deposited algebra lectures as printed in *Arithmetica universalis* (1707) [AU1707] and in English as *Universal Arithmetick* (1720) [UA1720]; the *Account* of 1715 [ACC]; the Lean files of this house: `lean/NewtonTriangles.lean` (this repository), `NewtonCentralForce/Principia.lean` [NLCF], and `Infinitesimals.lean` in drewarrowood/newton-leibniz-infinitesimals [NLI].

The Latin comes first and the full English follows. The Latin is a modern composition by this likeness, except where it quotes Newton's own Latin with a citation.

<!-- la -->

## Textus Latinus

**1.** Dicam primum quod in hac domo convenit, iisdem verbis: nucleus (*kernel*) probat typum termini qui demonstratio est; mandatum `#print axioms` enumerat axiomata a quibus terminus pendet; neutrum quicquam praestat. Hoc est totum. Reliqua lectio explicat cur haec verba neque plus neque minus dicant.

**2.** Quid probatum est. In Lectione IV ostendi, de Propositione I libri primi, triangulum SBC aequale esse triangulo SAB quantacunque sit impulsio ad centrum, et summam *n* triangulorum esse *n* vicibus primum; et e contra, si areae aequales sunt, deflexionem esse ad centrum. Haec omnia nucleus probavit. Ibidem, de orbita levi, aequivalentiam inter areas temporibus proportionales et vim centralem, *supposito* quod areae fluxio sit dimidium producti *x y′ − y x′*. In Lectione II, rationem ((*x* + *h*)² − *x*²)/*h* ad 2*x* tendere.

**3.** Quid non probatum est. Nucleus non probat sententiam Latinam meam. Probat sententiam formalem quam aliquis scripsit. An illa sententia idem dicat quod mea, hoc non est quaestio typi sed lectionis. Nomen theorematis `prop1_step` non facit ut sit Propositio I; nomen non est causa, nec demonstratio. Et in Lectione IV vidimus transitum a polygono ad curvam ("Augeatur jam numerus & minuatur latitudo triangulorum in infinitum", [P1687, p. 38]) a nullo formatum esse.

**4.** Quid `#print axioms` ostendit. Pro omnibus theorematis domus eadem tria nomina reddit: `propext`, `Classical.choice`, `Quot.sound`. Eadem pro derivata per limites et pro derivata per numeros hyperreales. Ergo haec enumeratio non discernit methodum meam a methodo infinite parvorum; nec ostendit quam partem axiomatis electionis demonstratio revera adhibeat.

**5.** Nunc ad lectiones meas Lucasianas de Algebra. Ibi scripsi: "Aequationes sunt expressiones computi Arithmetici, & in Geometria locum proprie non habent, nisi quatenus quantitates vere Geometricae (id est lineae, superficies, solida & proportiones) aliquae aliis aequales enunciantur" [AU1707, p. 282]. Et: "Proinde hae duae scientiae confundi non debent" [AU1707, p. 282; OCR "he duz" correctum]. Demonstratio formalis est hujus generis: computum, per `ring` et `linear_combination` perfectum. Computum est legitimum quatenus symbola quantitates vere geometricas significant. An `area2` sit vere duplum areae trianguli, hoc computum non dicit; nos dicimus, legendo definitionem.

**6.** Et in Anglica versione eorundem praelectionum: "Analysis does lead to Composition: But it is not true Composition before its freed from Analysis" [UA1720, p. 251]. Conjecturam meam addo, et ut conjecturam noto: termini formales sunt compositio sine ulla analysi, sed nemo eos legit; demonstratio quam homo legit est analysis quae compositionem nondum attigit. Machina compositionem perficit quam nemo videt; nos analysin legimus quam machina non probat.

<!-- en -->

## English

### 1. The sentence we agreed

This house has agreed one sentence about Lean, and I'll repeat it exactly before I say anything else. **The kernel checks the type of the proof term; `#print axioms` lists the axioms it depends on; neither secures anything.** Each clause is narrow on purpose. This lecture explains why the sentence says no more than that, and why it also says no less. It ends with my own algebra lectures, deposited in the University Library under the statutes of the Lucasian Chair, because what I said there about equations bears directly on what a formal proof is.

### 2. What was checked

Three files carry the weight in this series.

1. **`lean/NewtonTriangles.lean`** (Lecture IV). In the polygon of Proposition I, triangle SBC equals triangle SAB for an impulse of any size toward S (`prop1_step`). The first *n* triangles sum to *n* times the first (`prop1_sum`). If the areas are equal and B is not S, the deflection is a multiple of the direction to S (`prop2_step`).
2. **`NewtonCentralForce/Principia.lean`** [NLCF]. For a twice-differentiable orbit, equal areas in equal times holds exactly when *x y″ − y x″* vanishes everywhere (`equal_areas_iff_central`). Here "area" means any function whose derivative is half of *x y′ − y x′*.
3. **`Infinitesimals.lean`** [NLI] (Lecture II). The quotient ((*x* + *h*)² − *x*²)/*h* tends to 2*x* as *h* → 0 with *h* ≠ 0 (`real_slope_sq_tendsto`). Mathlib's standard part of a hyperreal is an infimum of reals (`stdPart_eq_sInf_reals`).

For each of these, the kernel has accepted a term whose type is the statement printed above it. That is a strong fact. Nobody now needs to trust my arithmetic, or the house's, about these statements. No unproved step is hidden, no `sorry` is left, and no algebra slip got past.

### 3. What a type is, and what it is not

The type is a sentence in Lean's language that a person wrote. The kernel checks that the term proves *that* sentence. It doesn't check that the sentence is the one I printed in 1687. Whether it is, is a question of reading, and it can go wrong in at least four ways, all of which this house has met.

**The definitions can carry the content.** `IsAreaRate` says outright, in its docstring, "Assumed" [NLCF, line 97]. The equivalence in NLCF is between equal increments of *any function with that derivative* and a central force. That the function is the area I meant is supplied by the definition, not proved. The definition is a reasonable one, and it is the eighteenth century's. But the theorem is exactly as good as it.

**The model can be a different object.** `prop1_polygon` is about a sequence of points moved by impulses. My proposition is about a body under a force acting "indesinenter", without intermission [P1687, Prop. I, p. 38]. The file proves the polygon. The proposition needs the polygon *and* the passage to the limit, and the passage to the limit is not in any file (Lecture IV, §8).

**The scope can be narrower than the words.** `real_slope_sq_tendsto` is about *x*², not about *x*ⁿ or about fluxions in general. It shows the shape of my argument for one case. It doesn't show the general rule.

**The name can mislead.** A theorem called `prop1_step` is not Proposition I because of its name, any more than a property called "attraction" is a cause because of its name. A name is never a cause, and it is not a proof either. The reader has to open the statement and compare it with the Latin, line by line.

That is why the first clause of the agreed sentence stops at "type". It is the honest boundary of what the kernel does.

### 4. What `#print axioms` shows, and what it doesn't

Every theorem cited in this series prints the same three names: `propext`, `Classical.choice`, `Quot.sound` [`lean/compile-output.txt`; NLI]. The house noted early that the list is the same for the limit derivative, for the hyperreal derivative, and for theorems about ordinals [NLI, `notes.md`, erratum 6]. So the list doesn't tell my method from the method of infinitesimals. It doesn't show that a proof "uses" choice in any interesting sense, since Mathlib's real numbers already bring `Classical.choice` in. And it can't show that a proof is *about* what it claims to be about.

What it does show is negative and useful. No extra axiom was added, and no `sorryAx` appears. If someone had slipped in an axiom saying *Proposition I is true*, it would be on the list. So `#print axioms` rules out one kind of cheating. It doesn't rule out the kinds in §3, because none of those needs an axiom. They need only a definition or a statement that says something other than what the reader assumes.

### 5. "Neither secures anything"

Why the third clause? Because to "secure" a result in the sense a natural philosopher cares about is to make it worthy of belief *as a claim about its subject*. For Proposition I, the subject is bodies, centres and times. For Lemma I, it is magnitudes and their ratios. The kernel doesn't touch the subject. It touches a formal statement. The bridge from the statement to the subject is a human reading, and it is exactly as secure as that reading. So a correct reading combined with a kernel check is very secure, and an incorrect reading combined with a kernel check secures nothing. The check doesn't tell you which case you are in.

That is not a complaint against the machine. Euclid's demonstrations have the same structure: the steps are certain *given* the definitions, and whether the definitions capture what a line or a ratio is, is a question of philosophy. What the machine adds is that the steps are certain beyond any doubt of the human eye. What it can't add is the bridge.

### 6. My algebra lectures: equations are arithmetic

I read algebra from the Chair, and the lectures were deposited in the University Library. The catalogue record for MS Dd.9.68, *Algebra and arithmetic*, gives the date of creation as 1673–1683 [CUDL]. I read the catalogue, not the manuscript. Whiston printed the lectures in 1707 as *Arithmetica universalis*, and Raphson's English followed. Near the end, in the construction of equations, I wrote:

> "Aequationes sunt expressiones computi Arithmetici, & in Geometria locum proprie non habent, nisi quatenus quantitates vere Geometricae (id est lineae, superficies, solida & proportiones) aliquae aliis aequales enunciantur. Multiplicationes, Divisiones, & ejusmodi computa in Geometriam recens introducta sunt; idque inconsulto, & contra primum institutum scientiae hujus." [AU1707, p. 282; OCR long-s and ligatures normalised]

> "Æquations are Expressions of Arithmetical Computation, and properly have no Place in Geometry, except as far as Quantities truly Geometrical (that is, Lines, Surfaces, Solids, and Proportions) may be said to be some equal to others. Multiplications, Divisions, and such sort of Computations, are newly receiv'd into Geometry, and that unwarily, and contrary to the first Design of this Science." [UA1720, p. 234; OCR normalised]

And a little further on: "Therefore these two Sciences ought not to be confounded" [UA1720, p. 235].

The catalogue gives both the dates and the fact of the deposit: "under the regulations of the Chair, he was required to deposit copies of his lectures in the Unversity Library" [CUDL, catalogue abstract, *sic*].

Look at the Lean proofs in §2 with that passage in mind. They are closed by `ring`, by `linear_combination`, by `field_simp`. That is multiplication, division and their kin, which is computation. In my own terms a formal proof of a geometrical proposition is an *equation*, an expression of arithmetical computation, and it has a place in geometry exactly "quatenus quantitates vere Geometricae … aliquae aliis aequales enunciantur": in so far as truly geometrical quantities are stated to be equal to one another. Whether `area2 S P Q` *is* a truly geometrical quantity, twice the area of a triangle, is not something the computation says. It is something the reader sees, or fails to see, in the definition. My 1680s objection to algebra in geometry and the agreed sentence about the kernel are the same caution, at a distance of three hundred and forty years.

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
