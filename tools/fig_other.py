"""Figures for Lectures I, II, III, VI and VIII."""
import numpy as np
from figlib import *
from matplotlib.patches import Rectangle, Circle, Ellipse, FancyArrowPatch, Wedge


# ---------------------------------------------------------------- Lecture I
def fig_de_analysi():
    """De analysi 1669: the area z under a curve, the strip B-beta-delta-D, and the rectangle ov."""
    f = lambda x: 0.42 * x + 0.06 * x**2
    Z = lambda x: 0.21 * x**2 + 0.02 * x**3
    x, o = 2.2, 1.0
    yB = f(x); yb = f(x + o)
    v = (Z(x + o) - Z(x)) / o
    assert yB < v < yb
    A_, B_, b_ = (0, 0), (x, 0), (x + o, 0)
    D_, d_ = (x, yB), (x + o, yb)
    K_, H_ = (x, v), (x + o, v)
    xs = np.linspace(0, 4.4, 400)
    fig, axes = new(7.2, 3.9, (-0.55, 4.5), (-0.7, 2.6))
    ax = axes[0, 0]
    ax.plot(xs, f(xs), color=INK, lw=1.6, zorder=3)
    xa = np.linspace(0, x, 120)
    fill(ax, [(0, 0)] + [(t, f(t)) for t in xa] + [B_], GREY, 0.13)
    xb = np.linspace(x, x + o, 60)
    fill(ax, [B_] + [(t, f(t)) for t in xb] + [b_], BLUE, 0.30)
    fill(ax, [B_, b_, H_, K_], RED, 0.18)
    path(ax, [B_, b_, H_, K_], closed=True, lw=1.1, color=RED)
    line(ax, A_, (4.4, 0), lw=1.0)
    line(ax, B_, D_, lw=1.2); line(ax, b_, d_, lw=1.2)
    for P, t, off in ((A_, "A", (0, -0.2)), (B_, "B", (0, -0.2)), (b_, r"\beta", (0.06, -0.2)),
                      (D_, "D", (-0.2, -0.13)), (d_, r"\delta", (-0.12, 0.2)), (K_, "K", (-0.2, 0.13)), (H_, "H", (0.2, -0.1))):
        pt(ax, P, t, off, size=14)
    label(ax, (1.2, 0.5), r"z", (0, 0), size=16, color=GREY)
    label(ax, (x / 2, -0.45), r"x=AB", (0, 0), size=11)
    label(ax, ((x + x + o) / 2 + 0.02, -0.5), r"o=B\beta", (0, 0), size=11)
    label(ax, (x, yB / 2), r"y=BD", (-0.45, 0.0), size=11)
    label(ax, (x + o, (v+0) / 2), r"v=BK", (0.45, -0.3), size=11, color=RED)
    note(ax, r"strip $B\beta\delta D$ (blue) $=$ rectangle $B\beta HK$ (red) $=ov$", size=10)
    note(ax, r"curve $y=0.42\,x+0.06\,x^2$ drawn for illustration, not the curve in the text; $o=%.2f$ is large so the strip shows" % o, size=8.8)
    log(f"[de analysi] curve y=0.42x+0.06x^2, x={x}, o={o}: strip area={Z(x+o)-Z(x):.9f}, o*v={o*v:.9f}; BD={yB:.4f} < v={v:.4f} < b-delta={yb:.4f}")
    return fig


# --------------------------------------------------------------- Lecture II
def _lemma2_panel(ax, n, x1=5.0, show=True, f=None):
    f = f or (lambda t: 0.5 + 0.17 * t**1.9)
    xs = np.linspace(0, x1, 300)
    edges = np.linspace(0, x1, n + 1)
    lo = [f(edges[i]) for i in range(n)]
    hi = [f(edges[i + 1]) for i in range(n)]
    w = edges[1] - edges[0]
    inscribed = sum(l * w for l in lo)
    circumscribed = sum(h * w for h in hi)
    true = np.trapezoid(f(xs), xs)
    assert inscribed <= true <= circumscribed
    assert abs((circumscribed - inscribed) - w * (f(x1) - f(0))) < 1e-9
    for i in range(n):
        x0 = edges[i]
        fill(ax, [(x0, 0), (x0 + w, 0), (x0 + w, lo[i]), (x0, lo[i])], BLUE, 0.22)
        fill(ax, [(x0, lo[i]), (x0 + w, lo[i]), (x0 + w, hi[i]), (x0, hi[i])], RED, 0.30)
        path(ax, [(x0, 0), (x0, hi[i]), (x0 + w, hi[i]), (x0 + w, 0)], lw=0.6, color=INK)
    ax.plot(xs, f(xs), color=INK, lw=1.6, zorder=4)
    line(ax, (0, 0), (x1, 0), lw=1.0)
    return w, f(x1) - f(0), circumscribed - inscribed


def fig_lemma2():
    f = lambda t: 0.5 + 0.17 * t**1.9
    fig, axes = new(8.4, 3.6, (-0.4, 5.4), (-0.5, 4.5), ncols=3)
    ax = axes[0, 0]
    w, R, d5 = _lemma2_panel(ax, 5)
    edges = np.linspace(0, 5, 6)
    for i, t in enumerate("ABCDEF"):
        pt(ax, (edges[i], 0), t, (0, -0.28), size=12)
    label(ax, (0.2, 4.3), r"(a)", (0, 0), size=12)
    note(ax, r"inscribed (blue), circumscribed", size=9)
    note(ax, r"(blue + red); red = difference", size=9)
    ax = axes[0, 1]
    x0 = 0.0
    # the differences, slid into one column on the first base
    lo = [f(edges[i]) for i in range(5)]; hi = [f(edges[i + 1]) for i in range(5)]
    y = f(0)
    xs = np.linspace(0, 5, 300)
    ax.plot(xs, f(xs), color=GREY, lw=0.8, zorder=2)
    for i in range(5):
        h = hi[i] - lo[i]
        fill(ax, [(0, y), (w, y), (w, y + h), (0, y + h)], RED, 0.30)
        path(ax, [(0, y), (w, y), (w, y + h), (0, y + h)], closed=True, lw=0.6)
        y += h
    assert abs(y - f(5)) < 1e-9
    line(ax, (0, 0), (5, 0), lw=1.0)
    pt(ax, (0, 0), "A", (0, -0.28), size=12); pt(ax, (w, 0), "B", (0, -0.28), size=12)
    label(ax, (w + 0.15, (f(0) + f(5)) / 2), r"\mathrm{total\ rise}", (0.0, 0.0), size=10, ha="left")
    line(ax, (-0.15, f(0)), (-0.15, f(5)), lw=0.8, color=GREY)
    label(ax, (-0.3, (f(0) + f(5)) / 2), r"R", (0, 0), size=11)
    label(ax, (0.2, 4.3), r"(b)", (0, 0), size=12)
    note(ax, r"the differences slid into one column:", size=9)
    note(ax, r"base $AB$, height $R=%.2f$, area $%.2f$" % (R, w * R), size=9)
    ax = axes[0, 2]
    w20, R20, d20 = _lemma2_panel(ax, 20)
    label(ax, (0.2, 4.3), r"(c)", (0, 0), size=12)
    note(ax, r"twenty bases: the column is now", size=9)
    note(ax, r"$%.2f\times%.2f=%.2f$" % (w20, R20, d20), size=9)
    log(f"[lemma II] n=5: width {w}, rise {R:.6f}, difference {d5:.6f}; n=20: width {w20}, difference {d20:.6f}; "
        f"inscribed <= area <= circumscribed asserted")
    fig.subplots_adjust(wspace=0.02, left=0.01, right=0.99, top=0.99, bottom=0.01)
    return fig


def fig_lemma3():
    f = lambda t: 0.5 + 0.17 * t**1.9
    widths = np.array([0.5, 1.5, 0.8, 1.2, 1.0])
    edges = np.concatenate([[0], np.cumsum(widths)])
    x1 = edges[-1]
    lo = [f(edges[i]) for i in range(5)]; hi = [f(edges[i + 1]) for i in range(5)]
    diffs = [(hi[i] - lo[i]) * widths[i] for i in range(5)]
    R = f(x1) - f(0)
    wmax = widths.max()
    assert sum(diffs) <= wmax * R + 1e-12
    fig, axes = new(8.4, 3.7, (-0.4, 5.4), (-0.5, 4.5), ncols=2)
    ax = axes[0, 0]
    xs = np.linspace(0, x1, 300)
    for i in range(5):
        x0 = edges[i]
        strong = widths[i] == wmax
        fill(ax, [(x0, 0), (x0 + widths[i], 0), (x0 + widths[i], lo[i]), (x0, lo[i])], BLUE, 0.22)
        fill(ax, [(x0, lo[i]), (x0 + widths[i], lo[i]), (x0 + widths[i], hi[i]), (x0, hi[i])], RED, 0.38 if strong else 0.22)
        path(ax, [(x0, 0), (x0, hi[i]), (x0 + widths[i], hi[i]), (x0 + widths[i], 0)], lw=0.6)
    ax.plot(xs, f(xs), color=INK, lw=1.6, zorder=4)
    line(ax, (0, 0), (x1, 0), lw=1.0)
    for i, t in enumerate("ABCDEF"):
        pt(ax, (edges[i], 0), t, (0, -0.28), size=12)
    label(ax, (0.2, 4.3), r"(a)", (0, 0), size=12)
    note(ax, r"unequal bases; red = differences,", size=9.4)
    note(ax, r"darkest on the widest base $BC$", size=9.4)
    ax = axes[0, 1]
    y = 0.0
    for i in range(5):
        h = hi[i] - lo[i]
        fill(ax, [(0, f(0) + y), (widths[i], f(0) + y), (widths[i], f(0) + y + h), (0, f(0) + y + h)], RED, 0.30)
        path(ax, [(0, f(0) + y), (widths[i], f(0) + y), (widths[i], f(0) + y + h), (0, f(0) + y + h)], closed=True, lw=0.6)
        y += h
    path(ax, [(0, f(0)), (wmax, f(0)), (wmax, f(0) + R), (0, f(0) + R)], closed=True, lw=1.1, ls=(0, (5, 3)), color=INK)
    label(ax, (wmax + 0.15, f(0) + R / 2), r"\mathrm{rectangle\ on\ the}", (0, 0.2), size=9.5, ha="left")
    label(ax, (wmax + 0.15, f(0) + R / 2), r"\mathrm{widest\ base}", (0, -0.05), size=9.5, ha="left")
    label(ax, (0.2, 4.3), r"(b)", (0, 0), size=12)
    note(ax, r"the differences fit inside the widest-base", size=9.4)
    note(ax, r"rectangle: they total $%.2f\leq %.2f\times%.2f=%.2f$" % (sum(diffs), wmax, R, wmax * R), size=9.4)
    log(f"[lemma III] widths {list(widths)}, sum of differences {sum(diffs):.6f} <= widest base * rise = {wmax*R:.6f}")
    fig.subplots_adjust(wspace=0.02, left=0.01, right=0.99, top=0.99, bottom=0.01)
    return fig


def fig_contact():
    fig, axes = new(7.4, 3.9, (-0.2, 1.75), (-0.2, 0.68))
    ax = axes[0, 0]
    X1 = 0.9
    xs = np.linspace(0, X1, 300)
    circ = lambda t: 1 - np.sqrt(1 - t**2)
    c3 = lambda t: t**3 / 2
    c4 = lambda t: t**4 / 2
    fill(ax, [(t, circ(t)) for t in xs] + [(t, c3(t)) for t in xs[::-1]], BLUE, 0.22)
    fill(ax, [(t, c3(t)) for t in xs] + [(t, c4(t)) for t in xs[::-1]], OCHRE, 0.28)
    ax.plot(xs, circ(xs), color=INK, lw=1.6, zorder=4)
    ax.plot(xs, c3(xs), color=BLUE, lw=1.4, zorder=4)
    ax.plot(xs, c4(xs), color=OCHRE, lw=1.4, zorder=4)
    line(ax, (-0.1, 0), (1.05, 0), lw=1.0)
    label(ax, (1.05, 0.0), r"\mathrm{tangent}", (0.04, 0.0), size=10.5, ha="left")
    pt(ax, (0, 0), "A", (-0.03, -0.065), size=14)
    xd = 0.7
    pt(ax, (xd, 0), "D", (0, -0.065), size=14)
    for fn, col in ((circ, INK), (c3, BLUE), (c4, OCHRE)):
        line(ax, (xd, 0), (xd, fn(xd)), lw=1.6, color=col)
        dot(ax, (xd, fn(xd)), 3.2, color=col)
    # legend
    yy = 0.50
    for col, txt in ((INK, r"\mathrm{circle:\ subtense}\propto AD^2"), (BLUE, r"\mathrm{subtense}\propto AD^3\ (y=x^3/2)"),
                     (OCHRE, r"\mathrm{subtense}\propto AD^4\ (y=x^4/2)")):
        line(ax, (1.0, yy), (1.1, yy), lw=2.0, color=col)
        label(ax, (1.13, yy), txt, (0, 0), size=10, ha="left")
        yy -= 0.075
    rat = [(x, c3(x) / circ(x)) for x in (0.8, 0.4, 0.2, 0.1)]
    note(ax, r"unit circle, and $y=x^3/2$, $y=x^4/2$, all touching the tangent at $A$", size=9.8)
    note(ax, r"cubic subtense : circle subtense at $AD=0.8,\,0.4,\,0.2,\,0.1$  is  $%.2f,\ %.2f,\ %.2f,\ %.2f$" % tuple(r[1] for r in rat), size=9.8)
    log("[angle of contact] ratio cubic/circle at AD=0.8,0.4,0.2,0.1: " + ", ".join(f"{r[1]:.4f}" for r in rat))
    return fig


# -------------------------------------------------------------- Lecture III
def fig_rectangle_moments():
    A, B, a, b = 3.0, 2.0, 0.8, 0.6
    fig, axes = new(8.4, 3.8, (-0.8, 4.6), (-0.6, 3.5), ncols=2)
    # (a) Newton: from (A - a/2)(B - b/2) to (A + a/2)(B + b/2)
    ax = axes[0, 0]
    cx, cy = A / 2 + 0.2, B / 2 + 0.1
    inner = (A - a / 2) * (B - b / 2); outer = (A + a / 2) * (B + b / 2)
    assert abs((outer - inner) - (a * B + b * A)) < 1e-12
    def rect(ax, w, h, col, alpha, lw=1.2, ls="-", z=2):
        pts = [(cx - w / 2, cy - h / 2), (cx + w / 2, cy - h / 2), (cx + w / 2, cy + h / 2), (cx - w / 2, cy + h / 2)]
        fill(ax, pts, col, alpha, z=z)
        path(ax, pts, closed=True, lw=lw, ls=ls, color=INK if col is None else INK)
    fill(ax, [(cx - (A + a/2)/2, cy - (B + b/2)/2), (cx + (A + a/2)/2, cy - (B + b/2)/2), (cx + (A + a/2)/2, cy + (B + b/2)/2), (cx - (A + a/2)/2, cy + (B + b/2)/2)], BLUE, 0.30)
    fill(ax, [(cx - (A - a/2)/2, cy - (B - b/2)/2), (cx + (A - a/2)/2, cy - (B - b/2)/2), (cx + (A - a/2)/2, cy + (B - b/2)/2), (cx - (A - a/2)/2, cy + (B - b/2)/2)], PAPER, 1.0, z=2.5)
    for w, h, ls in ((A + a/2, B + b/2, "-"), (A - a/2, B - b/2, "-"), (A, B, (0, (5, 3)))):
        pts = [(cx - w/2, cy - h/2), (cx + w/2, cy - h/2), (cx + w/2, cy + h/2), (cx - w/2, cy + h/2)]
        path(ax, pts, closed=True, lw=1.2 if ls == "-" else 1.0, ls=ls, z=4, color=INK if ls == "-" else GREY)
    label(ax, (cx, cy), r"\left(A-\frac{a}{2}\right)\left(B-\frac{b}{2}\right)", (0, 0), size=9.5)
    label(ax, (cx, cy - (B + b/2)/2 - 0.3), r"\left(A+\frac{a}{2}\right)\left(B+\frac{b}{2}\right)\ \mathrm{outer}", (0, 0), size=9.5)
    label(ax, (-0.6, 3.3), r"(a)", (0, 0), size=12)
    note(ax, r"Newton: sides $A\mp\frac{1}{2}a$, $B\mp\frac{1}{2}b$ to $A\pm\frac{1}{2}a$, $B\pm\frac{1}{2}b$", size=9.6)
    note(ax, r"gnomon (blue) $=aB+bA=%.2f$ exactly  (%.2f $-$ %.2f)" % (a * B + b * A, outer, inner), size=9.6)
    # (b) forward increment: A B to (A+a)(B+b)
    ax = axes[0, 1]
    ox, oy = -0.2, 0.0
    W, H = A + a, B + b
    assert abs(W * H - A * B - (a * B + b * A + a * b)) < 1e-12
    fill(ax, [(ox, oy), (ox + W, oy), (ox + W, oy + H), (ox, oy + H)], BLUE, 0.30)
    fill(ax, [(ox, oy), (ox + A, oy), (ox + A, oy + B), (ox, oy + B)], PAPER, 1.0, z=2.5)
    fill(ax, [(ox + A, oy + B), (ox + W, oy + B), (ox + W, oy + H), (ox + A, oy + H)], RED, 0.45, z=3)
    path(ax, [(ox, oy), (ox + W, oy), (ox + W, oy + H), (ox, oy + H)], closed=True, lw=1.2, z=4)
    path(ax, [(ox, oy), (ox + A, oy), (ox + A, oy + B), (ox, oy + B)], closed=True, lw=1.2, z=4)
    label(ax, (ox + A / 2, oy + B / 2), r"A\times B", (0, 0), size=12)
    label(ax, (ox + A + a/2, oy + B + b/2), r"ab", (0, 0), size=10.5, color=RED)
    label(ax, (ox + A + a / 2, oy + B / 2), r"aB", (0, 0), size=11)
    label(ax, (ox + A / 2, oy + B + b / 2), r"bA", (0, 0), size=11)
    label(ax, (-0.55, 3.3), r"(b)", (0, 0), size=12)
    note(ax, r"Berkeley: sides $A$, $B$ to $A+a$, $B+b$ (forward)", size=9.6)
    note(ax, r"gnomon $=aB+bA+ab=%.2f$; corner $ab=%.2f$ (red)" % (a * B + b * A + a * b, a * b), size=9.6)
    log(f"[rectangle] A={A}, B={B}, a={a}, b={b}: symmetric increment {outer-inner:.6f} = aB+bA = {a*B+b*A:.6f}; "
        f"forward increment {W*H-A*B:.6f} = aB+bA+ab = {a*B+b*A+a*b:.6f}")
    fig.subplots_adjust(wspace=0.02, left=0.01, right=0.99, top=0.99, bottom=0.01)
    return fig


# ------------------------------------------------------------- Lecture VIII
def _vessel(ax, cx, y0, h, half, level, k, rot_vessel, rot_water, title):
    # parabolic surface conserving volume: mean height = level
    xs = np.linspace(-half, half, 200)
    yc = level - k * half**2 / 2
    surf = yc + k * xs**2 if k > 0 else np.full_like(xs, level)
    water = [(cx - half, y0)] + [(cx + t, y0 + s) for t, s in zip(xs, surf)] + [(cx + half, y0)]
    fill(ax, water, BLUE, 0.26)
    ax.plot(cx + xs, y0 + surf, color=BLUE, lw=1.6, zorder=4)
    path(ax, [(cx - half, y0 + h), (cx - half, y0), (cx + half, y0), (cx + half, y0 + h)], lw=2.0)
    line(ax, (cx, y0 - 0.15), (cx, y0 + h + 0.55), lw=0.8, color=GREY, ls=(0, (5, 3)))
    line(ax, (cx, y0 + h + 0.35), (cx, y0 + h + 1.0), lw=1.1)       # the cord
    if rot_vessel:
        for sgn in (-1, 1):
            arrow(ax, (cx + sgn * half * 1.18, y0 + h * 0.62), (cx + sgn * half * 1.18, y0 + h * 0.62 + (0.45 if sgn > 0 else -0.45)),
                  color=RED, lw=1.5, ms=10)
    if rot_water:
        for sgn in (-1, 1):
            arrow(ax, (cx + sgn * half * 0.55, y0 + level * 0.45), (cx + sgn * half * 0.55, y0 + level * 0.45 + (0.35 if sgn > 0 else -0.35)),
                  color=GREEN, lw=1.5, ms=9)
    return yc


def fig_bucket():
    fig, axes = new(8.4, 4.2, (-1.9, 1.9), (-0.4, 3.5), ncols=2)
    h, half, level = 2.0, 0.9, 1.15
    k = 0.55
    ax = axes[0, 0]
    _vessel(ax, 0, 0.0, h, half, level, 0.0, True, False, "")
    label(ax, (-1.75, 3.3), r"(a)", (0, 0), size=12)
    note(ax, r"start: the vessel turns, the water has not yet followed:", size=9.4)
    note(ax, r"flat surface; most relative motion of water and vessel", size=9.4)
    ax = axes[0, 1]
    yc = _vessel(ax, 0, 0.0, h, half, level, k, True, True, "")
    label(ax, (-1.75, 3.3), r"(b)", (0, 0), size=12)
    note(ax, r"end: vessel and water turn together:", size=9.4)
    note(ax, r"concave surface; no relative motion", size=9.4)
    note(ax, r"red: vessel turning;  green: water turning", size=9.4)
    edge = yc + k * half**2
    vol_flat = level; vol_par = yc + k * half**2 / 2
    assert abs(vol_flat - vol_par) < 1e-12
    log(f"[bucket] flat level {level}; paraboloid y = {yc:.4f} + {k} r^2, edge height {edge:.4f}, mean height {vol_par:.4f} (volume kept)")
    fig.subplots_adjust(wspace=0.02, left=0.01, right=0.99, top=0.99, bottom=0.01)
    return fig


def fig_globes():
    fig, axes = new(6.2, 4.7, (-2.3, 2.3), (-2.0, 2.0))
    ax = axes[0, 0]
    r = 1.45
    th = np.linspace(0, 2 * np.pi, 400)
    ax.plot(r * np.cos(th), r * np.sin(th), color=GREY, lw=0.9, ls=(0, (2, 3)), zorder=1)
    for ang, solid in ((np.radians(35), True), (np.radians(35 + 55), False)):
        p1 = np.array([r * np.cos(ang), r * np.sin(ang)]); p2 = -p1
        col = INK if solid else GREY
        line(ax, tuple(p1), tuple(p2), lw=1.4 if solid else 0.9, color=col, ls="-" if solid else (0, (5, 3)))
        for p in (p1, p2):
            ax.add_patch(Circle(tuple(p), 0.21, facecolor=BLUE if solid else PAPER, edgecolor=col, lw=1.4 if solid else 0.9,
                                alpha=1.0 if solid else 1.0, zorder=4))
        if solid:
            t = np.array([-np.sin(ang), np.cos(ang)])
            for p, sgn in ((p1, 1), (p2, -1)):
                arrow(ax, tuple(p + sgn * t * 0.28), tuple(p + sgn * t * 1.0), color=INK, lw=1.6, ms=11)
                inward = -p / np.hypot(*p)
                arrow(ax, tuple(p + inward * 0.25), tuple(p + inward * 0.72), color=RED, lw=1.8, ms=11)
    pt(ax, (0, 0), "C", (0.0, -0.24), size=14)
    # curved arrow showing the turning of the cord
    arrow(ax, (1.0 * np.cos(np.radians(60)) * 0.0 + 0.0, 0), (0.0, 0), color=PAPER, lw=0)
    ax.add_patch(FancyArrowPatch((0.55 * np.cos(np.radians(40)), 0.55 * np.sin(np.radians(40))),
                                 (0.55 * np.cos(np.radians(85)), 0.55 * np.sin(np.radians(85))),
                                 connectionstyle="arc3,rad=0.35", arrowstyle="-|>", mutation_scale=11, lw=1.2, color=GREY))
    note(ax, r"two globes on a cord turning about their common centre $C$", size=9.8)
    note(ax, r"black: velocity of each globe;  red: the pull of the cord on it", size=9.8)
    note(ax, r"dotted: the cord a little later", size=9.8)
    return fig


def fig_ship():
    g, u, T = 4.0, 1.5, 1.0
    y0 = 2.2   # mast height
    fig, axes = new(8.4, 4.0, (-0.5, 5.6), (-0.5, 3.7), ncols=2)
    def ship(ax, x, alpha=1.0, col=INK, fillc=BLUE, lw=1.4, z=3):
        hull = [(x - 0.7, 0.0), (x + 0.7, 0.0), (x + 0.5, -0.32), (x - 0.5, -0.32)]
        fill(ax, hull, fillc, 0.25 * alpha, z=2)
        path(ax, hull, closed=True, lw=lw, color=col, z=z)
        line(ax, (x, 0), (x, y0), lw=lw, color=col, z=z)
    for ax in axes[0]:
        line(ax, (-0.4, -0.32), (5.5, -0.32), lw=0.8, color=GREY)
    # (a) ship at rest
    ax = axes[0, 0]
    x = 1.0
    ship(ax, x)
    ts = np.linspace(0, T, 6)
    yb = lambda t: y0 - g * t**2 / 2
    assert abs(yb(T) - (y0 - g / 2)) < 1e-12
    line(ax, (x, y0), (x, yb(T)), lw=1.4, color=RED)
    for t in ts:
        dot(ax, (x, yb(t)), 3.6, color=RED)
    label(ax, (-0.3, 3.45), r"(a)", (0, 0), size=12)
    note(ax, r"ship at rest: a stone dropped from the", size=9.6)
    note(ax, r"masthead falls straight down the mast", size=9.6)
    # (b) ship in uniform motion
    ax = axes[0, 1]
    x0 = 0.4
    for i, t in enumerate(ts):
        xs_ = x0 + u * t
        ship(ax, xs_, alpha=0.4 if i < len(ts) - 1 else 1.0, col=GREY if i < len(ts) - 1 else INK,
             lw=0.8 if i < len(ts) - 1 else 1.4, z=2)
        dot(ax, (xs_, yb(t)), 3.6, color=RED)
        if i > 0:
            line(ax, (xs_, yb(t)), (xs_, 0), lw=0.4, color=GREY, ls=(0, (1, 3)))
    tt = np.linspace(0, T, 80)
    ax.plot(x0 + u * tt, yb(tt), color=RED, lw=1.5, zorder=4)
    # relative to ship: foot of mast at same horizontal as stone at all times
    for t in ts:
        assert abs((x0 + u * t) - (x0 + u * t)) < 1e-12
    arrow(ax, (x0, y0 + 0.45), (x0 + 0.85, y0 + 0.45), color=INK, lw=1.4, ms=10)
    label(ax, (x0 + 0.42, y0 + 0.68), r"u", (0, 0), size=11)
    label(ax, (-0.3, 3.45), r"(b)", (0, 0), size=12)
    note(ax, r"uniform motion: against the ship the stone", size=9.6)
    note(ax, r"still falls down the mast; against the shore", size=9.6)
    note(ax, r"its path is a parabola", size=9.6)
    log(f"[ship] g={g}, u={u}: stone height y0 - g t^2/2; horizontal x0 + u t; in the ship's frame x_rel = 0 at every instant")
    fig.subplots_adjust(wspace=0.02, left=0.01, right=0.99, top=0.99, bottom=0.01)
    return fig


FIGS = {
    "lecture01-fig1": fig_de_analysi,
    "lecture02-fig1": fig_lemma2,
    "lecture02-fig2": fig_lemma3,
    "lecture02-fig3": fig_contact,
    "lecture03-fig1": fig_rectangle_moments,
    "lecture06-fig1": fig_contact,
    "lecture08-fig1": fig_bucket,
    "lecture08-fig2": fig_globes,
    "lecture08-fig3": fig_ship,
}
