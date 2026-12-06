"""Shared drawing style for the lecture figures.

Everything is drawn from computed coordinates.  Text is converted to paths in
the SVG, so the figures need no fonts on the reader's machine.  Each figure is
written twice: figures/<name>.svg and figures/<name>.png.
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, FancyArrowPatch, Arc

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "figures")

INK = "#1c1a17"
PAPER = "#fbf9f4"
RED = "#a3341f"      # impulses and forces
BLUE = "#2d5a7b"
OCHRE = "#b8862b"
PLUM = "#7d4a7a"
GREEN = "#4f7a52"
GREY = "#8a857c"

plt.rcParams.update({
    "svg.fonttype": "path",
    "svg.hashsalt": "newton-lectures",
    "font.family": "DejaVu Serif",
    "mathtext.fontset": "dejavuserif",
    "mathtext.default": "it",
    "text.color": INK,
    "axes.edgecolor": INK,
    "figure.facecolor": PAPER,
    "savefig.facecolor": PAPER,
    "axes.facecolor": PAPER,
    "lines.solid_capstyle": "round",
})

LOG = []


def log(msg):
    import re
    msg = re.sub(r"np\.float64\(([^)]*)\)", r"\1", msg)
    if msg not in LOG:
        LOG.append(msg)


def cross(u, v):
    return u[0] * v[1] - u[1] * v[0]


def area(S, P, Q):
    """Unsigned area of triangle SPQ."""
    return abs(cross((P[0] - S[0], P[1] - S[1]), (Q[0] - S[0], Q[1] - S[1]))) / 2.0


def area2(S, P, Q):
    """Signed twice-area, as in lean/NewtonTriangles.lean."""
    return cross((P[0] - S[0], P[1] - S[1]), (Q[0] - S[0], Q[1] - S[1]))


def inertial(A, B):
    return (2 * B[0] - A[0], 2 * B[1] - A[1])


def impelled(A, B, S, k):
    c = inertial(A, B)
    return (c[0] + k * (S[0] - B[0]), c[1] + k * (S[1] - B[1]))


def new(w, h, xlim, ylim, ncols=1, nrows=1, **kw):
    fig, axes = plt.subplots(nrows, ncols, figsize=(w, h), squeeze=False, **kw)
    for ax in axes.flat:
        ax.set_aspect("equal")
        ax.set_xlim(*xlim)
        ax.set_ylim(*ylim)
        ax.axis("off")
    return fig, axes


def save(fig, name):
    os.makedirs(OUT, exist_ok=True)
    fig.canvas.draw()
    for ax in fig.axes:
        caps = getattr(ax, "_caps", [])
        if not caps:
            continue
        ax.apply_aspect()
        bb = ax.get_position()
        xc = (bb.x0 + bb.x1) / 2
        y = bb.y0 - 0.012
        for text, size, color, style in caps:
            fig.text(xc, y, text, fontsize=size, ha="center", va="top", color=color, style=style)
            y -= (size * 1.55) / (72.0 * fig.get_figheight())
    kw = dict(bbox_inches="tight", pad_inches=0.12)
    fig.savefig(os.path.join(OUT, name + ".svg"), format="svg", metadata={"Date": None, "Creator": "tools/make_figures.py"}, **kw)
    fig.savefig(os.path.join(OUT, name + ".png"), format="png", dpi=200, **kw)
    plt.close(fig)


def line(ax, P, Q, color=INK, lw=1.1, ls="-", z=3, **kw):
    ax.plot([P[0], Q[0]], [P[1], Q[1]], color=color, lw=lw, ls=ls, zorder=z, **kw)


def path(ax, pts, color=INK, lw=1.1, ls="-", z=3, closed=False, **kw):
    pts = list(pts)
    if closed:
        pts = pts + [pts[0]]
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color=color, lw=lw, ls=ls, zorder=z, **kw)


def fill(ax, pts, color, alpha=0.28, edge=None, lw=0.0, hatch=None, z=1):
    ax.add_patch(Polygon(list(pts), closed=True, facecolor=color, alpha=alpha if hatch is None else alpha,
                         edgecolor=edge if edge else "none", lw=lw, hatch=hatch, zorder=z))


def dot(ax, P, r=3.0, color=INK, z=5):
    ax.plot([P[0]], [P[1]], "o", ms=r, color=color, zorder=z, mec=PAPER, mew=0.6)


def label(ax, P, text, off=(0.12, 0.12), size=13, ha="center", va="center", color=INK, z=6, style="math"):
    t = "$" + text + "$" if style == "math" else text
    ax.text(P[0] + off[0], P[1] + off[1], t, fontsize=size, ha=ha, va=va, color=color, zorder=z)


def pt(ax, P, text, off, size=13, color=INK):
    dot(ax, P)
    label(ax, P, text, off, size=size, color=color)


def arrow(ax, P, Q, color=RED, lw=1.5, ms=11, z=4, ls="-", shrink=0):
    ax.add_patch(FancyArrowPatch(P, Q, arrowstyle="-|>", mutation_scale=ms, lw=lw, color=color, zorder=z,
                                 shrinkA=shrink, shrinkB=shrink, linestyle=ls))


def tick(ax, P, Q, n=1, size=0.09, color=INK, lw=1.0):
    """Equal-length tick marks across the midpoint of PQ."""
    M = np.array([(P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2])
    d = np.array([Q[0] - P[0], Q[1] - P[1]], float)
    d /= np.hypot(*d)
    nrm = np.array([-d[1], d[0]])
    for i in range(n):
        o = (i - (n - 1) / 2) * size * 0.9
        c = M + d * o
        a = c - nrm * size
        b = c + nrm * size
        # slant the tick so it reads as a tick, not a normal
        a = a - d * size * 0.45
        b = b + d * size * 0.45
        ax.plot([a[0], b[0]], [a[1], b[1]], color=color, lw=lw, zorder=4)


def parallel_mark(ax, P, Q, n=1, size=0.12, color=INK, lw=1.0):
    """Little chevrons (>) on PQ to mark parallels."""
    M = np.array([(P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2])
    d = np.array([Q[0] - P[0], Q[1] - P[1]], float)
    d /= np.hypot(*d)
    nrm = np.array([-d[1], d[0]])
    for i in range(n):
        o = (i - (n - 1) / 2) * size * 1.1
        c = M + d * o
        for s in (1, -1):
            e = c - d * size + s * nrm * size * 0.8
            ax.plot([c[0], e[0]], [c[1], e[1]], color=color, lw=lw, zorder=4)


def right_angle(ax, V, d1, d2, size=0.14, color=INK, lw=0.9):
    d1 = np.array(d1, float); d1 /= np.hypot(*d1)
    d2 = np.array(d2, float); d2 /= np.hypot(*d2)
    V = np.array(V, float)
    a = V + d1 * size
    b = V + d1 * size + d2 * size
    c = V + d2 * size
    ax.plot([a[0], b[0], c[0]], [a[1], b[1], c[1]], color=color, lw=lw, zorder=4)


def foot(P, A, B):
    """Foot of the perpendicular from P to line AB."""
    A = np.array(A, float); B = np.array(B, float); P = np.array(P, float)
    d = B - A
    t = np.dot(P - A, d) / np.dot(d, d)
    return A + t * d


def caption_tag(ax, text, xy, size=10.5, ha="left", color=GREY, style="italic"):
    ax.text(xy[0], xy[1], text, fontsize=size, ha=ha, va="center", color=color, style=style, zorder=6)


def write_log(path):
    with open(path, "w") as f:
        f.write("\n".join(LOG) + "\n")


def inset(ax, text, y=0.03, x=0.02, size=10, ha="left", color=GREY, style="italic"):
    """Text placed in axes coordinates, inside the drawing."""
    ax.text(x, y, text, transform=ax.transAxes, fontsize=size, ha=ha, va="center", color=color,
            style=style, zorder=6)


def note(ax, text, size=9.6, color=GREY, style="italic", **ignored):
    """Caption line printed under the panel, centred; lines stack in call order."""
    if not hasattr(ax, "_caps"):
        ax._caps = []
    ax._caps.append((text, size, color, style))


def fit(ax, pts, pad=0.3, bottom=0.0, top=0.0):
    pts = np.array(pts, float)
    x0, y0 = pts.min(axis=0) - pad
    x1, y1 = pts.max(axis=0) + pad
    ax.set_xlim(x0, x1)
    ax.set_ylim(y0 - bottom, y1 + top)
