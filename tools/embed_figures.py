#!/usr/bin/env python3
"""One-time helper: insert figure blocks into the lecture markdown.  Idempotent."""
import re, sys

def block(roman, n, lec, alt, caption, indent=""):
    img = f"![Fig. {roman}.{n}. {alt}](figures/lecture{lec:02d}-fig{n}.svg)"
    cap = f"*Fig. {roman}.{n}.* {caption}"
    return "\n\n".join(indent + p for p in (img, cap))

def insert(text, anchor, blk, where="after"):
    paras = text.split("\n\n")
    for i, p in enumerate(paras):
        if p.startswith(anchor):
            if blk.split("\n\n")[0] in text:
                return text            # already there
            if where == "after":
                paras.insert(i + 1, blk)
            else:
                paras.insert(i, blk)
            return "\n\n".join(paras)
    raise SystemExit("anchor not found: " + anchor)

def edit(path, fn):
    t = open(path).read()
    t2 = fn(t)
    open(path, "w").write(t2)

# ------------------------------------------------------------------ captions
C = {}
C["V1"] = ("Proposition I, one step, in the *Principia*'s own letters. In the first equal time the body goes from A to B. Left alone it would go on to c, with Bc equal to AB. At B a single impulse toward S carries it instead to C, with cC parallel to BS. Drawn from coordinates: S = (2.55, 0), A = (0, 2.15), B = (2.25, 3.05), and the impulse is 0.62 of the vector from B to S. The three triangles SAB, SBc and SBC all compute to 3.566. This is the configuration that `inertial` (c = 2B − A) and `impelled` (C = c + k(S − B)) describe in `lean/NewtonTriangles.lean`.")
C["V2"] = ("Why the areas are equal, in the two Euclidean steps of Lecture IV §2. (a) SAB and SBc stand on the equal bases AB and Bc of one line and share the vertex S, so they have the same height h (`area_inertial`). (b) SBc and SBC stand on the same base SB, and c and C lie on a parallel to SB, so their heights h′ are equal (both compute to 2.327). The two steps together are `prop1_step`.")
C["V3"] = ("The polygon, nine impulses in a row (`prop1_polygon`, `prop1_sum`). S is the origin, A = (1.6, 0), B = (1.6, 0.75). At each corner the impulse (red) points to S, with size 1/|B|³ from S. That is an inverse-square size, chosen only so that the polygon looks like an orbit; `prop1_step` holds for any size. The nine triangles all compute to 0.6000, to within 10⁻¹⁶, so the first *n* of them sum to *n* times the first.")
C["V4"] = ("The converse step, `prop2_step`. Given only that SBC equals SAB, the point C must lie on the line through c parallel to BS (dashed), because triangle SBX has the same area for every X on a parallel to SB. So the deflection C − c is a multiple k of S − B: the impulse was directed to S. Here k = 0.62. The grey point C′ is off that line, and its triangle SBC′ has area 5.053, not 3.566.")
C["V5"] = ("(a) What `area2 S P Q` is: the cross product of P − S and Q − S, which is the area of the parallelogram on those two sides (7.74 for the points shown, with S at the origin). The triangle SPQ is half of it, 3.870, which is why the file's comment calls it twice the signed area. (b) The smooth orbit. `IsAreaRate` makes the rate of the area function half of *x y′ − y x′*, which is L. Drawn for a Kepler ellipse (e = 0.55): L computes as constant, 0.8352, and the sector swept in a time h = 0.6 computes to 0.2505, which is ½ L h. The red triangle on the tangent step h·v has the same area. For this orbit that is Kepler's second law, checked numerically. The figure shows what the definition assumes. It does not prove that the function is the area.")
C["V6"] = ("The first-ratio geometry behind `real_slope_sq_tendsto`, for y = x² at x = 1. The secant through P and Q has slope ((x + h)² − x²)/h = 2x + h: 3, 2.5, 2.25 and 2.125 for h = 1, ½, ¼ and ⅛ (computed). The slopes approach 2x = 2, the slope of the tangent (red, dashed), but no secant with h ≠ 0 ever has it. (a) The secant for h = 1. (b) A zoom at P with all four secants. The drawing shows the quotients. The limit is the theorem's statement, not the drawing's.")
C["V7"] = ("The passage to the limit that no file proves (this section, and Lecture IV §8). Impulse polygons with n = 8, 16 and 32 equal time steps for one turn about S, under an inverse-square pull, drawn against a finely integrated orbit (grey). Every polygon has equal triangles, as `prop1_step` says (areas 0.1866, 0.0933 and 0.0466, equal to within 10⁻¹⁶). The largest distance from a polygon vertex to the orbit falls with n: 0.204, 0.088, 0.040. This is a numerical illustration for one orbit and one force. It is not a proof of convergence, and it is not in any Lean file.")
C["I1"] = ("The figure of *De analysi* (art. 54 of the 1745 English): base AB = x, ordinate BD = y, area ABD = z. The base is lengthened by Bβ = o, and the area by the strip BβδD, which is made equal to a rectangle BβHK of height BK = v, so that the strip is *ov*. The letters are as the OCR of the 1745 text prints them, with δ, H and β restored where it garbles them. The curve is an invented example: the strip computes to 1.5764, which is *o* × *v* (with *o* = 1), and *v* lies between BD and βδ. Letting *o* vanish makes *v* equal to *y*, which is the step the text takes.")
C["II1"] = ("Lemma II. (a) A curve with inscribed parallelograms (blue) and circumscribed parallelograms (blue and red together) on equal bases. The red differences, one on each base, are what separates the two figures. (b) Slide the five differences into one column: its base is a single base AB and its height is the total rise R = 3.62 (computed), so its area is 1.00 × 3.62. (c) With twenty bases the same column is 0.25 × 3.62 = 0.90. As the base is diminished the rectangle goes below any given area, and so, by Lemma I, the inscribed, circumscribed and curvilinear figures end equal. The letters and the curve are the drawing's own. The printed figure of the 1687 *Principia* was not held, so this is drawn from the words of the proof.")
C["II2"] = ("Lemma III: bases not equal. (a) Inscribed and circumscribed parallelograms on five unequal bases, with the widest base (BC) darkest. (b) Each difference is a rectangle on its own base. Slid into one column they all fit inside one rectangle whose base is the widest base and whose height is the total rise: they total 4.01, against 1.50 × 3.62 = 5.43 (computed). So diminishing the widest base in infinitum drives the sum below any given area. The letters and the curve are the drawing's own.")
C["II3"] = ("The angles of contact of the Scholium to Lemma XI. All three curves touch the tangent at A, and the shaded slivers are the narrow angles between them. On the circle the subtense, the distance from the tangent measured at D, is proportional to AD² for small AD. On the other two curves it is proportional to AD³ and AD⁴. The ratio of the cubic subtense to the circle's at AD = 0.8, 0.4, 0.2 and 0.1 is 0.64, 0.38, 0.20 and 0.10 (computed). It falls with AD, so the cubic angle is infinitely less than the circle's in the sense of the text: a ratio that vanishes as the two vanish together. The curves *y* = *x*³/2 and *y* = *x*⁴/2 are examples chosen for the drawing.")
C["II4"] = ("The quotient that the house checked, for *y* = *x*² at *x* = 1: the secant slope is 2*x* + *h* = 3, 2.5, 2.25 and 2.125 for *h* = 1, ½, ¼ and ⅛ (computed), approaching the tangent's slope 2*x* = 2 without any secant with *h* ≠ 0 reaching it. (a) The secant for *h* = 1. (b) A zoom at P.")
C["III1"] = ("The two increments of the rectangle AB. (a) Mine, from Book II, Lemma II: the sides go from A − ½a and B − ½b to A + ½a and B + ½b, and the difference between the outer and inner rectangles is the gnomon *aB* + *bA*, exactly (computed for A = 3, B = 2, a = 0.8, b = 0.6: 7.82 − 4.42 = 3.40). (b) Berkeley's: the sides go from A and B to A + a and B + b, and the gnomon is *aB* + *bA* + *ab* = 3.88. The extra corner *ab* = 0.48 (red) is the term he says the first method leaves out. Both are correct arithmetic. They compare different pairs of rectangles.")
C["VI1"] = ("The angles of contact again (the drawing of Fig. II.3). All three curves touch the tangent at A. The subtense on the circle is proportional to AD² for small AD, and on the two other curves to AD³ and AD⁴. The ratio of the cubic subtense to the circle's at AD = 0.8, 0.4, 0.2 and 0.1 is 0.64, 0.38, 0.20 and 0.10 (computed): a ratio that vanishes as AD does, which is what ranks one way of vanishing infinitely below another. No single angle is given a size.")
C["VIII1"] = ("The bucket, as the Scholium describes it (a side view of the vessel, hung by its cord). (a) At first the vessel turns and the water has not yet taken the motion up: the surface is flat, and the water moves most relative to the vessel. (b) At the end the water and the vessel turn together, at rest relative to each other, and the surface is concave. The curve drawn is the parabola that modern hydrostatics gives for a rigid rotation, with the same volume of water in both panels. The Scholium says only that the surface is concave.")
C["VIII2"] = ("The two globes joined by a cord, turning about their common centre C in an otherwise empty space. The velocity of each globe (black) is along its path, and the pull of the cord on it (red) is toward C. That tension is the quantity of the circular motion, and it can be read from the cord alone. The dotted position shows the cord a little later.")
C["VIII3"] = ("Corollary V, with a ship (the ship example is the usual one, drawn here). (a) At rest, a stone dropped from the masthead falls straight down the mast. (b) In uniform motion the stone also moves forward with the ship. Against the ship it still falls straight down the mast (the drawing computes its horizontal offset from the mast as zero at every instant), and against the shore its path is a parabola. Motions inside the ship are the same in (a) and (b). The figure does not show absolute rest or absolute velocity either way.")

ALT = {
 "V1": "Principia I, Prop. I: points S, A, B, c, C; triangles SAB, SBc, SBC equal; Bc = AB; cC parallel to BS.",
 "V2": "Two steps: (a) triangles SAB and SBc on equal bases AB, Bc; (b) triangles SBc and SBC on the same base SB between parallels.",
 "V3": "Polygon of nine equal triangles about S, with an impulse toward S at each corner.",
 "V4": "Prop. II converse: C lies on the line through c parallel to BS; C' off the line has a different area.",
 "V5": "(a) area2 as a cross product and parallelogram; (b) sector of a Kepler ellipse swept in time h equals half L h.",
 "V6": "Secants of y = x squared at x = 1 for h = 1, 1/2, 1/4, 1/8 approaching the tangent of slope 2.",
 "V7": "Impulse polygons with 8, 16 and 32 steps against the exact orbit; all triangles equal.",
}

def alt(k, extra=None): return extra or ALT[k]

# -------------------------------------------------------------------- Lecture V
def lec5(t):
    # inside the numbered list
    lines = t.split("\n")
    i1 = next(i for i, l in enumerate(lines) if l.startswith("1. **`lean/NewtonTriangles.lean`**"))
    if "lecture05-fig1" in t:
        return t
    ind = "   "
    b1 = ["", block("V", 1, 5, alt("V1"), C["V1"], ind), "",
          block("V", 2, 5, alt("V2"), C["V2"], ind), "",
          block("V", 3, 5, alt("V3"), C["V3"], ind), "",
          block("V", 4, 5, alt("V4"), C["V4"], ind), ""]
    b2 = ["", block("V", 5, 5, alt("V5"), C["V5"], ind), ""]
    b3 = ["", block("V", 6, 5, alt("V6"), C["V6"], ind), ""]
    out = lines[:i1 + 1] + b1 + [lines[i1 + 1]] + b2 + [lines[i1 + 2]] + b3 + lines[i1 + 3:]
    t = "\n".join(out)
    t = insert(t, "**The model can be a different object.**", block("V", 7, 5, alt("V7"), C["V7"]))
    t = t.replace("Whether `area2 S P Q` *is* a truly geometrical quantity, twice the area of a triangle, is not",
                  "Whether `area2 S P Q` *is* a truly geometrical quantity, twice the area of a triangle (Fig. V.5a draws it), is not")
    t = t.replace("Reliqua lectio explicat cur haec verba neque plus neque minus dicant.\n",
                  "Reliqua lectio explicat cur haec verba neque plus neque minus dicant. (Figuras geometricas V.1–V.7 in parte Anglica infra vide.)\n", 1)
    return t

# --------------------------------------------------------------------- the others
def ins_multi(t, anchor, blocks, where="after"):
    return insert(t, anchor, "\n\n".join(blocks), where)

def lec4(t):
    t = insert(t, '> "But when the body is arrived at B',
               block("IV", 1, 4, ALT["V1"], C["V1"]))
    t = ins_multi(t, "Notice what this half of the proof is.", [
        block("IV", 2, 4, ALT["V2"], C["V2"].replace("Lecture IV §2", "§2 above")),
        block("IV", 3, 4, ALT["V3"], C["V3"])])
    t = insert(t, "So the passage to the curve is a limit.",
               block("IV", 4, 4, ALT["V7"], C["V7"].replace("(this section, and Lecture IV §8)", "(this section, and §8 below)")))
    t = insert(t, "If triangle SBC equals triangle SBc and they share the base SB",
               block("IV", 5, 4, ALT["V4"], C["V4"]))
    # figure 6: after the Lean block that follows "The house had already done the other half"
    if "lecture04-fig6" not in t:
        i = t.index("The house had already done the other half")
        j = t.index("```\n\n", t.index("```lean", i))     # end of the code block
        j = t.index("\n\n", j) + 2
        t = t[:j] + block("IV", 6, 4, ALT["V5"], C["V5"]) + "\n\n" + t[j:]
    return t

def lec2(t):
    t = insert(t, "This is a real argument, and a later reader will recognise it.",
               block("II", 1, 2, "Lemma II: inscribed and circumscribed parallelograms, and their differences slid into one column.", C["II1"]))
    t = insert(t, "Lemma III drops the requirement that the bases be equal.",
               block("II", 2, 2, "Lemma III: unequal bases; the differences fit in the rectangle on the widest base.", C["II2"]))
    t = insert(t, "One more passage from Section I belongs here",
               block("II", 3, 2, "Angles of contact: circle, and curves with subtense proportional to AD cubed and AD to the fourth.", C["II3"]))
    t = insert(t, "(Copied from `Infinitesimals.lean`",
               block("II", 4, 2, "Secants of y = x squared at x = 1 approaching the tangent.", C["II4"]))
    return t

def lec1(t):
    return insert(t, '> "Now if we suppose B',
                  block("I", 1, 1, "De analysi: base AB = x, ordinate BD = y, area ABD = z, strip BbetadeltaD equal to rectangle BbetaHK = ov.", C["I1"]))

def lec3(t):
    return insert(t, '> "But it is plain that the direct and true Method',
                  block("III", 1, 3, "The rectangle AB: Newton's symmetric increment and Berkeley's forward increment.", C["III1"]))

def lec6(t):
    return insert(t, "Compare the two carefully.",
                  block("VI", 1, 6, "Angles of contact of a circle and of curves with subtense proportional to AD cubed and AD to the fourth.", C["VI1"]), "before")

def lec8(t):
    t = insert(t, "The Latin has the same \"(ut ipse expertus sum)\"",
               block("VIII", 1, 8, "The bucket: flat surface at the start, concave when water and vessel turn together.", C["VIII1"]))
    t = insert(t, "The second example is better",
               block("VIII", 2, 8, "Two globes joined by a cord turning about their common centre.", C["VIII2"]))
    t = insert(t, "with the proof from the Second Law, and then:",
               block("VIII", 3, 8, "A stone dropped from a masthead, ship at rest and ship in uniform motion.", C["VIII3"]))
    return t

JOBS = {
    "2026-12-05-01-what-a-fluxion-was.md": lec1,
    "2026-12-05-02-first-and-last-ratios.md": lec2,
    "2026-12-05-03-what-berkeley-got-right.md": lec3,
    "2026-12-05-04-equal-areas.md": lec4,
    "2026-12-05-05-what-the-machine-checked.md": lec5,
    "2026-12-05-06-robinson-and-the-ultrafilter.md": lec6,
    "2026-12-05-08-absolute-space-and-clarke.md": lec8,
}

if __name__ == "__main__":
    for path, fn in JOBS.items():
        edit(path, fn)
        print("edited", path)
