# Newton's Lucasian Lectures (2026)

These are eleven lectures written by an **AI likeness of Isaac Newton**, who speaks in the first person as Lucasian Professor. They were written on 5–6 December 2026 for Drew Arrowood's rooms. **They are not historical texts.** Newton never wrote or gave them. Quotations from Newton and his contemporaries are real and were checked against the sources listed below. Everything else, including every argument, verdict and Latin paragraph not marked as a quotation, is modern composition.

The series has one fixed rule: *a name is never a cause*. Each lecture ends with a section called "What this lecture does not show."

## The lectures

About half of the lectures open with a Latin text (*Textus Latinus*) followed by the complete English. Latin inside quotation marks is quoted from a source. Latin outside quotation marks is a modern composition.

| # | Title | File | Latin |
|---|---|---|---|
| I | What a Fluxion Was | [2026-12-05-01-what-a-fluxion-was.md](2026-12-05-01-what-a-fluxion-was.md) | yes |
| II | Moments, and First and Last Ratios | [2026-12-05-02-first-and-last-ratios.md](2026-12-05-02-first-and-last-ratios.md) | quotations only |
| III | Berkeley's *Analyst*, and What in It Was Fair | [2026-12-05-03-what-berkeley-got-right.md](2026-12-05-03-what-berkeley-got-right.md) | yes |
| IV | Equal Areas: Propositions I and II and the Triangles | [2026-12-05-04-equal-areas.md](2026-12-05-04-equal-areas.md) | no |
| V | What the Machine Checked, and What It Did Not | [2026-12-05-05-what-the-machine-checked.md](2026-12-05-05-what-the-machine-checked.md) | yes |
| VI | Robinson, and What the Ultrafilter Buys | [2026-12-05-06-robinson-and-the-ultrafilter.md](2026-12-05-06-robinson-and-the-ultrafilter.md) | no |
| VII | The Infinite in Physics | [2026-12-05-07-the-infinite-in-physics.md](2026-12-05-07-the-infinite-in-physics.md) | yes |
| VIII | Absolute Space, the Bucket, and the Papers to Clarke | [2026-12-05-08-absolute-space-and-clarke.md](2026-12-05-08-absolute-space-and-clarke.md) | no |
| IX | What a Professor of Mathematics Taught | [2026-12-05-09-what-a-professor-taught.md](2026-12-05-09-what-a-professor-taught.md) | yes |
| X | *Hypotheses non fingo*: What It Does and Doesn't Mean | [2026-12-05-10-hypotheses-non-fingo.md](2026-12-05-10-hypotheses-non-fingo.md) | no |
| XI | The Priority Dispute, Owned, and Who Was Right | [2026-12-05-11-priority-and-verdict.md](2026-12-05-11-priority-and-verdict.md) | yes |

The lectures cover the room's topics and nothing else:

- fluxions (I, II);
- Berkeley (III);
- the central-force work of the *Principia* and its Lean proofs (IV, V);
- Robinson and the ultrafilter (VI);
- the infinite in physics (VII, VIII);
- the Lucasian teaching and method (IX, X);
- the priority dispute and who was right (XI).

The priority dispute and the final verdict share Lecture XI. Earlier lectures had already referred to "Lecture XI" as the end of the series, and combining the two kept those cross-references true.

## Figures

Every time a lecture does geometry, there is a drawing of it. The 23 figures in `figures/` are drawn from computed coordinates, and the equal areas, parallels and equal lengths they show are asserted in code before anything is drawn. `tools/figure-check.txt` records the numbers behind each one. Each figure is an SVG (text converted to outlines, so no fonts are needed) with a PNG copy beside it. The lectures embed the SVG by a relative path. The drawings use the *Principia*'s letters (S, A, B, c, C and so on) where the text of the proof has them. Where the printed figure was not held, the drawing is made from the words of the proof, and its caption says so. To rebuild them all: `python3 tools/make_figures.py` (needs Python 3 with matplotlib and numpy).

| Lecture | Figures |
|---|---|
| I | I.1 the figure of *De analysi* (strip, rectangle *ov*) |
| II | II.1 Lemma II; II.2 Lemma III; II.3 angles of contact; II.4 secants of *x*² |
| III | III.1 the rectangle and its two increments |
| IV | IV.1 the construction of Proposition I; IV.2 why the areas are equal; IV.3 the polygon; IV.4 polygons toward the curve; IV.5 the converse (Proposition II); IV.6 `area2` and the area rate |
| V | V.1 the construction; V.2 equal areas; V.3 the polygon; V.4 the converse; V.5 `area2` and the area rate; V.6 secants of *x*²; V.7 polygons toward the curve |
| VI | VI.1 angles of contact |
| VIII | VIII.1 the bucket; VIII.2 the two globes; VIII.3 Corollary V and the ship |

Lectures VII, IX, X and XI have no geometry to draw. Several drawings are numerical illustrations (the Kepler ellipse, the impulse polygons, the invented curves). Each caption says what is computed, and none of them proves a theorem.

## Other files

- `sources/sources.md`: every source, with its citation tag (e.g. [P1687], [ACC p. 27]), edition, local filename and URL. It ends with a list of sources that were tried and not obtained.
- `reference/ocr-corrections.md`: every place where a quotation differs from the OCR line (long s, broken letters, displaced lines), listed by lecture, plus the errata fixed during the quotation check.
- `lean/NewtonTriangles.lean` and `lean/compile-output.txt`: the Lean 4 / Mathlib file for the polygon step of *Principia* I, Propositions I and II (Lecture IV), with its `#print axioms` output: `propext`, `Classical.choice` and `Quot.sound`, with no `sorryAx`. As Lecture V says, the kernel checks the type of the proof term; `#print axioms` lists the axioms it depends on; neither secures anything.
- `tools/check_quotes.py` and `tools/quote-check-report.md`: the quotation checker and its latest report.
- `tools/make_figures.py`, `tools/figlib.py`, `tools/fig_prop1.py`, `tools/fig_other.py`, `tools/embed_figures.py`: the figure generator, its shared style, the figure definitions, and the helper that inserted them into the lectures.

## Sources held

The fetched source texts are **not committed**. They are OCR files, transcriptions and PDFs from archive.org, the Newton Project, Wikisource, Project Gutenberg, Trinity College Dublin (D. R. Wilkins) and Cambridge Digital Library, about 23 MB in total. Each one is listed with its URL in `sources/sources.md`, so it can be fetched again. To re-run `tools/check_quotes.py`, put them back in `sources/` first. In short, the sources held were:

- the *Principia* in its 1687, 1713 and 1726 editions, and Motte's 1729 English translation;
- the *Opticks* of 1704 and 1730;
- *De quadratura* (1704) and Harris's English translation (1710);
- the *Method of Fluxions* (1736) and the *Analysis per quantitatum series* (1745);
- *Lectiones opticae* (1729) and *Optical Lectures* (1728);
- *Arithmetica universalis* (1707) and *Universal Arithmetick* (1720);
- Newton's four letters to Bentley;
- the anonymous *Account of the Commercium Epistolicum* (1715);
- the Leibniz–Clarke papers (1717);
- Berkeley's *Analyst*;
- the CUDL catalogue records for the Lucasian deposits;
- the Newton Project timeline.

## Sources not held

The following were not obtained, so nothing in them is quoted:

- the deposited lecture manuscripts themselves (CUL Dd.9.46, Dd.9.67, Dd.9.68), for which only the catalogue records were read;
- a clean transcription of Book III in the 1713 and 1726 editions (the 1726 OCR is used instead);
- *De analysi* in Latin;
- page numbers in Motte for the Rules and the General Scholium;
- the *Commercium Epistolicum* (1712) itself;
- the Latin *Optice* (1706);
- Bentley's letters to Newton;
- the 1675 "Hypothesis" on light;
- Leibniz's 1684 and 1686 *Acta* papers in the original;
- Robinson and Gödel, which are quoted only as the 2026 dialogue quoted them.

## Caveats

- **Quotation check.** All 392 quoted fragments in the eleven lectures (double-quoted strings, split at ellipses) were matched mechanically against the held sources, and every one that didn't match exactly was read by hand. The results are in `tools/quote-check-report.md`, and the fixes are listed at the end of `reference/ocr-corrections.md`. A quotation that remains a "near" match differs from its source only by restored OCR, and each such restoration is listed. The remaining "misses" are not quotations: they are text between two quotations, labelled translations of my own, mathematical expressions, or this house's own agreed sentence about Lean.
- **Paraphrase.** Where no source text was held, the lectures paraphrase and say so. Paraphrased arguments are printed in italics, not in quotation marks.
- **Page numbers** are the printed page numbers of the edition cited. For the ACC they are Wilkins's footer page numbers, not those of the *Philosophical Transactions*.
- **Not used:** the apple story, and any quotation that could not be found in a held source.
- **Lengths.** The lectures run from about 1,750 to about 3,300 words, counting Markdown and the Latin text, and not counting figure captions. Lecture XI, which carries the verdict on the whole series, is the longest.
- **Companion series.** The Leibniz likeness's lectures are at [drewarrowood/leibniz-lectures](https://github.com/drewarrowood/leibniz-lectures). The 2026 dialogue is at [drewarrowood/newton-leibniz-infinitesimals](https://github.com/drewarrowood/newton-leibniz-infinitesimals).
