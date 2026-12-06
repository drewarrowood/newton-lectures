# Lectio II. Moments, and First and Last Ratios

*Momenta, et rationes primae et ultimae.* Lucasian lecture II, by the Isaac Newton likeness, 5 December 2026. Sources: *Principia* Book I, Section I, Lemmas I–III and XI with their Scholium, in the 1687 Latin [P1687] and Motte's English of 1729 [M1729]; Book II, Lemma II in the 1687, 1713 and 1726 Latin [P1687, P1713, P1726] and in Motte [M1729]; the Lean of the 2026 dialogue on infinitesimals.

<!-- en -->

## English

### 1. Where Lecture I left us

Lecture I ended with a debt. Every early statement of fluxions either supposed an infinitely little *o* or let a finite *o* become "nothing" at the end of the calculation. What would pay the debt is a demonstrated claim that a ratio of finite quantities can approach a definite limit and be taken *at* that limit, without anything infinitely small being supposed. In 1687 I put that claim at the head of Book I, before a single proposition about motion. This lecture reads it and says how much it pays.

### 2. Lemma I

Here it is in the Latin of 1687 and in Motte's English:

> "Quantitates, ut & quantitatum rationes, quæ ad æqualitatem dato tempore constanter tendunt & eo pacto propius ad invicem accedere possunt quam pro data quavis differentia; fiunt ultimo æquales.
>
> Si negas, sit earum ultima differentia D. Ergo nequeunt propius ad æqualitatem accedere quam pro data differentia D: contra hypothesin." [P1687, Lib. I, Sect. I, Lemma I, p. 26]

> "Quantities, and the ratio's of quantities, which in any finite time converge continually to equality, and before the end of that time approach nearer the one to the other than by any given difference, become ultimately equal.
>
> If you deny it; suppose them to be ultimately unequal, and let D be their ultimate difference. Therefore they cannot approach nearer to equality than by that given difference D; which is against the supposition." [M1729, Book I, Sect. I, Lemma I, pp. 41–42]

Notice three things.

**It is stated about differences that can be given.** "Pro data quavis differentia" means "than any given difference". The hypothesis is a promise about every difference you can name. That is the same promise a later analyst writes with ε: for every ε there is a stage after which the difference is less than ε. Nothing infinitely small appears in it. The hypothesis is about finite quantities and finite differences.

**The conclusion uses a word the lemma doesn't define.** "Fiunt ultimo aequales", they *become ultimately* equal. What is the "ultimate" state of two quantities that change through a finite time? If there is a last instant at which both have values, the lemma is about those values and is easy. If the quantities are ratios of things that vanish at that instant, like the ratio of a chord to its arc, then at the last instant the ratio is 0/0 and there are no values to compare. The lemma's proof doesn't touch this. It is a *reductio*: suppose an ultimate difference D, and contradict the hypothesis. But the reductio *presupposes* that there is an ultimate difference, either zero or D. It shows that it can't be a positive D. It doesn't show that an ultimate value exists. In modern terms, Lemma I proves that *if* the limit exists it is zero, and leaves its existence to the case at hand. In every application in the *Principia* the limit does exist, because the figures are curves of finite curvature, but that is a fact about the cases, not something the lemma secures.

**It says "dato tempore", in a given time.** The approach is completed within a finite time, which is why the word "ultimately" makes sense to me at all: there is an end of the time. That is the motion-picture of the 1704 Introduction again. The limit is the state at the instant the motion ends, as Section 4 shows.

### 3. Lemma II: the place where the ε is really doing the work

Lemma I is the frame. The first lemma in which I actually compute with "any given difference" is Lemma II. Take a figure under a curve, inscribe and circumscribe parallelograms on equal bases, and let their number grow and their breadth shrink in infinitum. The proof:

> "Nam figuræ inscriptæ & circumscriptæ differentia est summa parallelogrammorum Kl+Lm+Mn+Do, hoc est (ob æquales omnium bases) rectangulum sub unius basi Kb & altitudinum summa Aa, id est rectangulum ABla. Sed hoc rectangulum, eo quod latitudo ejus AB in infinitum minuitur, sit minus quovis dato. Ergo, per Lemma I, figura inscripta & circumscripta & multo magis figura curvilinea intermedia fiunt ultimo æquales." [P1687, Lib. I, Sect. I, Lemma II, p. 27]

This is a real argument, and a later reader will recognise it. The difference between the upper and lower sums telescopes into one rectangle, with the base of one strip and the whole height *Aa*. The rectangle can be made smaller than any given area. So the inscribed and circumscribed figures, and the curve's figure squeezed between them, have the same limit. The work is done by a finite rectangle that is "minus quovis dato", less than any given one, and by the squeeze between two figures. "Infinitely small" never appears as a quantity, only as the instruction to keep dividing.

![Fig. II.1. Lemma II: inscribed and circumscribed parallelograms, and their differences slid into one column.](figures/lecture02-fig1.svg)

*Fig. II.1.* Lemma II. (a) A curve with inscribed parallelograms (blue) and circumscribed parallelograms (blue and red together) on equal bases. The red differences, one on each base, are what separates the two figures. (b) Slide the five differences into one column: its base is a single base AB and its height is the total rise R = 3.62 (computed), so its area is 1.00 × 3.62. (c) With twenty bases the same column is 0.25 × 3.62 = 0.90. As the base is diminished the rectangle goes below any given area, and so, by Lemma I, the inscribed, circumscribed and curvilinear figures end equal. The letters and the curve are the drawing's own. The printed figure of the 1687 *Principia* was not held, so this is drawn from the words of the proof.

Lemma III drops the requirement that the bases be equal. Its proof takes the widest strip *AF*: the rectangle on it is larger than the difference of the two figures, and when *AF* is diminished in infinitum the rectangle becomes "minus … quam datum quodvis rectangulum" [P1687, Lemma III, pp. 27–28]. That is the mesh condition of the later Riemann integral, stated in 1687 in my words.

![Fig. II.2. Lemma III: unequal bases; the differences fit in the rectangle on the widest base.](figures/lecture02-fig2.svg)

*Fig. II.2.* Lemma III: bases not equal. (a) Inscribed and circumscribed parallelograms on five unequal bases, with the widest base (BC) darkest. (b) Each difference is a rectangle on its own base. Slid into one column they all fit inside one rectangle whose base is the widest base and whose height is the total rise: they total 4.01, against 1.50 × 3.62 = 5.43 (computed). So diminishing the widest base in infinitum drives the sum below any given area. The letters and the curve are the drawing's own.

### 4. The Scholium: what I said "ultimate ratio" means

After Lemma XI I wrote the Scholium that is the nearest thing to a foundation in my mathematics. It has three moves.

**First, why limits and not indivisibles.** The ancients' method of exhaustion was tedious, and the method of indivisibles was quicker but "durior", harsher:

> "Sed quoniam durior est indivisibilium Hypothesis; & propterea Methodus illa minus Geometrica censetur, malui demonstrationes rerum sequentium ad ultimas quantitatum evanescentium summas & rationes, primasque nascentium, id est, ad limites summarum & rationum deducere" [P1687, Scholium after Lemma XI, p. 35]

> "because the hypothesis of indivisibles seems somewhat harsh, and therefore that method is reckoned less geometrical, I chose rather to reduce the demonstrations of the following propositions to the first and last sums and ratio's of nascent and evanescent quantities, that is, to the limits of those sums and ratio's" [M1729, p. 54]

The word *limites* is there, in 1687. And the next sentence makes the method answer to the lemmas: whenever I speak as if quantities were made of particles, or use little curved lines for straight ones, "I would not be understood to mean indivisibles, but evanescent divisible quantities; not the sums and ratio's of determinate parts, but always the limits of sums and ratio's" [M1729, p. 54].

**Second, the objection that there is no last ratio.** Before the quantities vanish their ratio is not the last one, and after they vanish there is none. My answer was the analogy of a body that arrives at a place and stops:

> "Et similiter per ultimam rationem quantitatum evanescentium intelligendam esse rationem quantitatum non antequam evanescunt, non postea, sed quacum evanescunt. … Extat limes quem velocitas in fine motus attingere potest, non autem transgredi. Hæc est velocitas ultima. … Cumque hic limes sit certus & definitus, Problema est vere Geometricum eundem determinare." [P1687, Scholium, pp. 35–36]

> "by the ultimate ratio of evanescent quantities is to be understood the ratio of the quantities, not before they vanish, nor afterwards, but with which they vanish. … There is a limit which the velocity at the end of the motion may attain, but not exceed. This is the ultimate velocity. … And since such limits are certain and definite, to determine the same is a problem strictly geometrical." [M1729, p. 55]

This is the weakest of the three moves, and I will say why in Lecture III. "With which they vanish" makes the ratio a property of the *moment of vanishing*, and at that moment there are no quantities left to have a ratio. The velocity analogy only moves the problem, since an instantaneous velocity at the moment of stopping is itself an ultimate ratio of distance to time. I used the thing to be explained as the illustration of it.

**Third, the objection that ultimate ratios would make ultimate magnitudes.** If the last ratios are given, the objector says, then the last magnitudes are given, and every quantity would be made of indivisibles, against Euclid's incommensurables. My answer is the best sentence in the Scholium, and it governs the one before it:

> "Ultimæ rationes illæ quibuscum quantitates evanescunt, revera non sunt rationes quantitatum ultimarum, sed limites ad quos quantitatum sine limite decrescentium rationes semper appropinquant, & quas propius assequi possunt quam pro data quavis differentia, nunquam vero transgredi, neque prius attingere quam quantitates diminuuntur in infinitum." [P1687, Scholium, p. 36]

> "those ultimate ratio's with which quantities vanish, are not truly the ratio's of ultimate quantities, but limits towards which the ratio's of quantities, decreasing without limit, do always converge; and to which they approach nearer than by any given difference, but never go beyond, nor in effect attain to, till the quantities are diminished in infinitum." [M1729, pp. 55–56]

The limit is not a ratio of two very small things. It is the number that the ratios approach "nearer than by any given difference". The illustration that follows is exact: if two quantities with a given difference grow without end, their ratio tends to equality, "nec tamen ideo dabuntur quantitates ultimae seu maximae", but the last or greatest quantities are not thereby given [P1687, p. 36; M1729, p. 56]. So a limit ratio does not need last quantities. That answers Berkeley's three-way question (finite, infinitely small, or nothing?) before he asked it: the ratio is none of the three, because it is not a ratio *of* anything that vanished. The Scholium ends with an instruction to the reader that I wish I had obeyed more strictly myself: if I speak of quantities as "least, or evanescent, or ultimate", "you are not to suppose that quantities of any determinate magnitude are meant, but such as are conceiv'd to be always diminished without end" [M1729, p. 56].

### 5. Moments in Book II, and a sentence I rewrote

Book I gives the limits. Book II, Lemma II gives the rule for the "moment" of a product or power, which Berkeley called "the main Point in the method of Fluxions" [AN §IX]. What is a moment? The 1687 text is clear about what it is *not*:

> "Cave tamen intellexeris particulas finitas. Momenta, quam primum finitæ sunt magnitudinis, desinunt esse momenta. Finiri enim repugnat aliquatenus perpetuo eorum incremento vel decremento. Intelligenda sunt principia jamjam nascentia finitarum magnitudinum. Neque enim spectatur in hoc Lemmate magnitudo momentorum, sed prima nascentium proportio." [P1687, Lib. II, Lemma II, p. 251]

In English (my translation of the 1687): "But take care not to understand finite particles. Moments, as soon as they are of finite magnitude, cease to be moments. For to be finite is in some measure contrary to their perpetual increase or decrease. They are to be understood as the principles, just now being born, of finite magnitudes. For it is not the magnitude of the moments that is considered in this Lemma, but their first proportion as nascent."

In the second edition I replaced the middle two sentences:

> "Cave tamen intellexeris particulas finitas. Particulæ finitæ non sunt momenta, sed quantitates ipsæ ex momentis genitæ." [P1713, Lib. II, Lemma II, p. 224; unchanged in P1726, pp. 243–244]

> "But take care not to look upon finite particles as such. Finite particles are not moments, but the very quantities generated by the moments." [M1729, Book II, Lemma II]

Why the change? I have no note giving my reason, so what follows is **[conjecture]**. The 1687 sentence says a moment ceases to be a moment once it is finite, which invites the question of what size it has *before* it is finite. The only available answer is "infinitely small", which is the answer the Scholium of Book I forbids. The 1713 sentence avoids the question. It says what the finite particles are (generated quantities) and leaves the moment defined by its role, "principia jamjam nascentia", the principles just being born. In both editions the decisive clause survives: "neque enim spectatur … magnitudo momentorum, sed prima nascentium proportio", it is not the size of the moments that matters but their first proportion. If I had written the lemma's proof in those terms, as a statement about the first ratio of the increment of *AB* to the increments of *A* and *B*, Berkeley would have had nothing to attack in it. Instead I wrote the half-moments argument, which is Lecture III's business.

### 6. What the house checked on this

In the dialogue with Leibniz (December 2026) I proved, in Lean 4 with Mathlib v4.34.1, the derivative of *x*² by exactly the route the Scholium describes: compute the quotient with *h* ≠ 0, find it equals 2*x* + *h*, then take the limit:

```lean
open Filter Topology in
theorem real_slope_sq_tendsto (x : ℝ) :
    Tendsto (fun h : ℝ => ((x + h) ^ 2 - x ^ 2) / h) (𝓝[≠] 0) (𝓝 (2 * x)) := by
  have hcont : Tendsto (fun h : ℝ => 2 * x + h) (𝓝[≠] 0) (𝓝 (2 * x)) := by
    have : Tendsto (fun h : ℝ => 2 * x + h) (𝓝 0) (𝓝 (2 * x + 0)) :=
      (continuous_const.add continuous_id).tendsto 0
    simpa using this.mono_left nhdsWithin_le_nhds
  refine hcont.congr' ?_
  filter_upwards [self_mem_nhdsWithin] with h hh
  have hh' : h ≠ 0 := hh
  field_simp
  ring
```

(Copied from `Infinitesimals.lean` in drewarrowood/newton-leibniz-infinitesimals, which compiled with no `sorry`.) The filter `𝓝[≠] 0` is the instruction "never at *h* = 0": the quotient is only ever computed with a finite, nonzero *h*, and nothing is supposed to vanish while it is being divided by. `Tendsto … (𝓝 (2 * x))` is "nearer than by any given difference". That is the Scholium's third move, and it doesn't need the second. The machine checks that this proof term has the stated type. It doesn't check that "the limit of the quotient" is what I meant by "ultimate ratio". That identification is a reading of my text, and the reader may weigh it.

![Fig. II.4. Secants of y = x squared at x = 1 approaching the tangent.](figures/lecture02-fig4.svg)

*Fig. II.4.* The quotient that the house checked, for *y* = *x*² at *x* = 1: the secant slope is 2*x* + *h* = 3, 2.5, 2.25 and 2.125 for *h* = 1, ½, ¼ and ⅛ (computed), approaching the tangent's slope 2*x* = 2 without any secant with *h* ≠ 0 reaching it. (a) The secant for *h* = 1. (b) A zoom at P.

### 7. Nature's own infinite orders

One more passage from Section I belongs here, because it shows I was not afraid of infinitely small *orders* even while I refused infinitely small *quantities*. After Lemma XI I noted that the angle of contact between a curve and its tangent can be made infinitely less than a circle's, by taking the subtense as *AD*³, *AD*⁴ and so on, and that between any two such angles a new series can be interposed "proceeding both ways in infinitum": "Nor is nature confin'd to any bounds" [M1729, Scholium to Lemma XI, p. 54]. These are magnitudes of which no finite multiple of one reaches the other. That is non-Archimedean comparison, and I wrote it down. What I did not do was make such angles into numbers that you can add and divide. Lecture VI comes back to this.

![Fig. II.3. Angles of contact: circle, and curves with subtense proportional to AD cubed and AD to the fourth.](figures/lecture02-fig3.svg)

*Fig. II.3.* The angles of contact of the Scholium to Lemma XI. All three curves touch the tangent at A, and the shaded slivers are the narrow angles between them. On the circle the subtense, the distance from the tangent measured at D, is proportional to AD² for small AD. On the other two curves it is proportional to AD³ and AD⁴. The ratio of the cubic subtense to the circle's at AD = 0.8, 0.4, 0.2 and 0.1 is 0.64, 0.38, 0.20 and 0.10 (computed). It falls with AD, so the cubic angle is infinitely less than the circle's in the sense of the text: a ratio that vanishes as the two vanish together. The curves *y* = *x*³/2 and *y* = *x*⁴/2 are examples chosen for the drawing.

### What this lecture does not show

- It doesn't show that Lemma I proves the *existence* of any limit. It doesn't, and I have said so above. The existence comes from the case: curves of finite curvature, which the Scholium to Lemma XI assumes in so many words (the curvature at A "neither infinitely small nor infinitely great") [M1729, p. 53].
- It doesn't show that the *Principia* contains a theory of real numbers. It contains ratios of geometrical magnitudes, Euclid's Book V in the background, and limits of such ratios. The completeness that makes limits exist in general came later and from other hands.
- It doesn't show why I rewrote the moment sentence in 1713. That reason is marked as conjecture.
- The Lean shows that the limit route works for *x*² in Mathlib's reals. It shows nothing about my text that the reader doesn't grant by reading `Tendsto` as "ultimate ratio".
