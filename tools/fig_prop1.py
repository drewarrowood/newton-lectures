"""Figures for Principia I, Propositions I and II (Lectures IV and V).

Every figure is computed from coordinates, and the geometric claims it makes
(equal areas, parallels, equal lengths) are asserted in code before drawing.
"""
import numpy as np
from figlib import *

S = (2.55, 0.0)
A = (0.0, 2.15)
B = (2.25, 3.05)
K = 0.62
c = inertial(A, B)
C = impelled(A, B, S, K)


def _check():
    a1, a2, a3 = area(S, A, B), area(S, B, c), area(S, B, C)
    assert abs(a1 - a2) < 1e-12 and abs(a2 - a3) < 1e-12
    assert abs(cross((C[0] - c[0], C[1] - c[1]), (S[0] - B[0], S[1] - B[1]))) < 1e-12
    assert abs(np.hypot(B[0] - A[0], B[1] - A[1]) - np.hypot(c[0] - B[0], c[1] - B[1])) < 1e-12
    return a1


def _once(tag):
    if tag not in _once.seen:
        _once.seen.add(tag)
        return True
    return False
_once.seen = set()


def _construction(ax, shade=True):
    if shade:
        fill(ax, [S, A, B], BLUE, 0.20)
        fill(ax, [S, B, c], OCHRE, 0.20)
        fill(ax, [S, B, C], PLUM, 0.22)
    for P in (A, B, c, C):
        line(ax, S, P, lw=0.9)
    line(ax, A, B, lw=1.7)
    line(ax, B, C, lw=1.7)
    line(ax, B, c, lw=1.2, ls=(0, (5, 3)))
    arrow(ax, c, C, color=RED, lw=1.6)
    for P, t, off in ((S, "S", (0, -0.30)), (A, "A", (-0.22, 0.05)), (B, "B", (-0.05, 0.30)),
                      (c, "c", (0.2, 0.14)), (C, "C", (0.24, -0.10))):
        pt(ax, P, t, off, size=15)


def fig_construction():
    a1 = _check()
    if _once("c0"):
        log(f"[construction] S={S} A={A} B={B} c=2B-A={tuple(round(v,4) for v in c)} "
            f"C=c+{K}(S-B)={tuple(round(v,4) for v in C)}")
        log(f"  area SAB={a1:.9f}  SBc={area(S,B,c):.9f}  SBC={area(S,B,C):.9f}; "
            f"cC x BS = {cross((C[0]-c[0],C[1]-c[1]),(S[0]-B[0],S[1]-B[1])):.1e}; |AB|=|Bc|")
    fig, axes = new(6.6, 4.9, (-0.7, 5.55), (-0.6, 4.35))
    ax = axes[0, 0]
    _construction(ax)
    tick(ax, A, B)
    tick(ax, B, c)
    parallel_mark(ax, B, S, 1, color=RED)
    parallel_mark(ax, c, C, 1, color=RED)
    label(ax, ((c[0] + C[0]) / 2, (c[1] + C[1]) / 2), r"\mathrm{impulse\ at\ }B", (0.78, 0.05), size=10.5, color=RED)
    note(ax, f"computed:  $SAB$ = $SBc$ = $SBC$ = {a1:.3f}", size=10.5)
    note(ax, r"$AB=Bc$,   $cC\parallel BS$", size=10.5)
    return fig


def fig_equal_areas():
    _check()
    fig, axes = new(8.4, 4.1, (-0.7, 5.55), (-0.6, 4.35), ncols=2)
    # panel (a): SAB = SBc, equal bases on one line, common apex S
    ax = axes[0, 0]
    F = foot(S, A, c)
    fill(ax, [S, A, B], BLUE, 0.22)
    fill(ax, [S, B, c], OCHRE, 0.22)
    path(ax, [A, c], lw=1.2, ls=(0, (5, 3)), color=GREY)
    line(ax, A, B, lw=1.7); line(ax, B, c, lw=1.7)
    for P in (A, B, c):
        line(ax, S, P, lw=0.9)
    line(ax, S, tuple(F), lw=1.0, color=RED, ls=(0, (2, 2)))
    right_angle(ax, F, (S[0]-F[0], S[1]-F[1]), (A[0]-c[0], A[1]-c[1]), size=0.18, color=RED)
    label(ax, ((S[0]+F[0])/2, (S[1]+F[1])/2), r"h", (0.22, -0.05), size=12, color=RED)
    tick(ax, A, B); tick(ax, B, c)
    for P, t, off in ((S, "S", (0, -0.30)), (A, "A", (-0.22, 0.05)), (B, "B", (-0.05, 0.30)), (c, "c", (0.2, 0.14))):
        pt(ax, P, t, off, size=15)
    label(ax, (0.2, 3.95), r"(a)", (0, 0), size=12)
    ha_ = area(S, A, B); hb_ = area(S, B, c)
    note(ax, r"equal bases $AB=Bc$, same height $h$", size=10)
    # panel (b): SBc = SBC, common base SB, apexes on a parallel to SB
    ax = axes[0, 1]
    fill(ax, [S, B, c], OCHRE, 0.22)
    fill(ax, [S, B, C], PLUM, 0.22)
    d = np.array([B[0]-S[0], B[1]-S[1]]); d = d/np.hypot(*d)
    far1 = (np.array(c) + d*0.9); far0 = (np.array(C) - d*0.9)
    line(ax, tuple(far0), tuple(far1), lw=1.0, color=GREY, ls=(0, (5, 3)))
    ext0 = np.array(S) - d*0.5; ext1 = np.array(B) + d*1.0
    line(ax, tuple(ext0), tuple(ext1), lw=1.0, color=GREY, ls=(0, (5, 3)))
    line(ax, S, B, lw=1.7); line(ax, B, c, lw=1.2, ls=(0, (5, 3))); line(ax, B, C, lw=1.7)
    line(ax, S, c, lw=0.9); line(ax, S, C, lw=0.9)
    G = foot(c, S, B)
    line(ax, c, tuple(G), lw=1.0, color=RED, ls=(0, (2, 2)))
    right_angle(ax, tuple(G), (c[0]-G[0], c[1]-G[1]), (B[0]-S[0], B[1]-S[1]), size=0.18, color=RED)
    label(ax, ((c[0]+G[0])/2, (c[1]+G[1])/2), r"h'", (0.0, 0.22), size=12, color=RED)
    GC = foot(C, S, B)
    line(ax, C, tuple(GC), lw=1.0, color=RED, ls=(0, (2, 2)))
    right_angle(ax, tuple(GC), (C[0]-GC[0], C[1]-GC[1]), (B[0]-S[0], B[1]-S[1]), size=0.18, color=RED)
    label(ax, ((C[0]+GC[0])/2, (C[1]+GC[1])/2), r"h'", (0.0, -0.24), size=12, color=RED)
    assert abs(np.hypot(*(np.array(c)-G)) - np.hypot(*(np.array(C)-GC))) < 1e-12
    arrow(ax, c, C, color=RED, lw=1.6)
    parallel_mark(ax, S, B, 1, color=INK); parallel_mark(ax, c, C, 1, color=INK)
    for P, t, off in ((S, "S", (0, -0.30)), (B, "B", (-0.28, 0.12)), (c, "c", (0.2, 0.14)), (C, "C", (0.26, -0.08))):
        pt(ax, P, t, off, size=15)
    label(ax, (0.2, 3.95), r"(b)", (0, 0), size=12)
    note(ax, r"same base $SB$; $c$, $C$ on a parallel to $SB$", size=10)
    if _once("c1"):
        log(f"[equal areas] (a) SAB={ha_:.9f} SBc={hb_:.9f}; (b) SBc={hb_:.9f} SBC={area(S,B,C):.9f}; "
            f"dist(c,SB)={np.hypot(*(np.array(c)-G)):.6f} = dist(C,SB)={np.hypot(*(np.array(C)-GC)):.6f}")
    fig.subplots_adjust(wspace=0.02, left=0.01, right=0.99, top=0.99, bottom=0.01)
    return fig


def _polygon_points(S, P0, P1, ks):
    P = [P0, P1]
    for k in ks:
        P.append(impelled(P[-2], P[-1], S, k))
    return P


def fig_polygon():
    S0 = (0.0, 0.0)
    P0 = (1.6, 0.0)
    P1 = (1.6, 0.75)
    mu = 1.0
    n_tri = 9
    P = [P0, P1]
    for j in range(n_tri - 1):
        r = np.hypot(*P[-1])
        P.append(impelled(P[-2], P[-1], S0, mu / r**3))   # an inverse-square impulse, but any k would do (prop1_step)
    ar = [area(S0, P[i], P[i+1]) for i in range(n_tri)]
    assert max(ar) - min(ar) < 1e-12, ar
    log(f"[polygon] S=(0,0), A=(1.6,0), B=(1.6,0.75), impulse k_j = 1/|B_j|^3 toward S; "
        f"{n_tri} triangles, areas = {[round(a,9) for a in ar]}; spread {max(ar)-min(ar):.1e}")
    letters = "ABCDEFGHIJ"
    fig, axes = new(6.8, 6.4, (-2, 2), (-2, 2))
    ax = axes[0, 0]
    fit(ax, P + [S0], pad=0.42)
    cols = [BLUE, OCHRE, PLUM, GREEN]
    for i in range(n_tri):
        fill(ax, [S0, P[i], P[i+1]], cols[i % 4], 0.22)
    for p in P:
        line(ax, S0, p, lw=0.8)
    path(ax, P, lw=1.7)
    for j in range(1, n_tri):
        cj = inertial(P[j-1], P[j])
        arrow(ax, P[j], (P[j][0] + (P[j+1][0]-cj[0]), P[j][1] + (P[j+1][1]-cj[1])), color=RED, lw=1.5, ms=9)
    for i, p in enumerate(P):
        d = np.array(p)/np.hypot(*p)
        pt(ax, p, letters[i], tuple(d*0.24), size=14)
    pt(ax, S0, "S", (0.0, -0.24), size=15)
    note(ax, r"every triangle $=$ the first:  area $=%.4f$ (computed)" % ar[0], size=10.5)
    note(ax, r"red: the impulse at each corner, directed to $S$", color=RED, size=10.5)
    return fig


def fig_converse():
    a1 = _check()
    fig, axes = new(6.8, 5.0, (-0.7, 6.0), (-0.6, 4.65))
    ax = axes[0, 0]
    d = np.array([S[0]-B[0], S[1]-B[1]]); un = d/np.hypot(*d)
    nrm = np.array([-un[1], un[0]])
    line(ax, tuple(np.array(c) - un*1.0), tuple(np.array(c) + un*3.2), lw=1.3, color=INK, ls=(0, (6, 3)))
    Cp = (C[0] + 0.95, C[1] + 0.25)
    ap = area(S, B, Cp)
    assert abs(ap - a1) > 0.3
    fill(ax, [S, B, C], PLUM, 0.22)
    fill(ax, [S, B, Cp], GREY, 0.16)
    for P in (A, B, C):
        line(ax, S, P, lw=0.9)
    line(ax, S, Cp, lw=0.9, color=GREY)
    line(ax, A, B, lw=1.7); line(ax, B, C, lw=1.7)
    line(ax, B, Cp, lw=1.2, color=GREY, ls=(0, (5, 3)))
    line(ax, B, c, lw=1.2, ls=(0, (5, 3)))
    arrow(ax, c, C, color=RED, lw=1.6)
    arrow(ax, c, Cp, color=GREY, lw=1.3)
    for P, t, off in ((S, "S", (0, -0.30)), (A, "A", (-0.22, 0.05)), (B, "B", (-0.05, 0.30)),
                      (c, "c", (-0.3, 0.12)), (C, "C", (0.25, -0.12))):
        pt(ax, P, t, off, size=15)
    pt(ax, Cp, "C'", (0.30, 0.02), size=14, color=GREY)
    tip = np.array(c) + un*2.75
    label(ax, tuple(tip), r"\mathrm{the\ points\ }X\mathrm{\ with}", (0.14, 0.12), size=9.8, ha="left")
    label(ax, tuple(tip), r"\mathrm{area\ }SBX=SAB", (0.14, -0.1), size=9.8, ha="left")
    label(ax, ((c[0]+C[0])/2, (c[1]+C[1])/2), r"k\,(S-B)", (-0.62, 0.0), size=11, color=RED)
    note(ax, r"given $SBC=SAB=%.3f$, $C$ lies on the line through $c$ parallel to $BS$:" % a1, size=10)
    note(ax, r"$C-c=k\,(S-B)$, here $k=%.2f$. Off the line, $SBC'=%.3f$." % (K, ap), size=10)
    log(f"[converse] C on line through c parallel to BS: area SBC={area(S,B,C):.9f} = SAB={a1:.9f}; "
        f"C'={tuple(round(v,3) for v in Cp)} has area {ap:.6f} != SAB")
    return fig


def fig_area2():
    # (a) area2 as a cross product, S at the origin
    Sx = (0.0, 0.0); P = (3.2, 0.9); Q = (1.0, 2.7)
    a2 = area2(Sx, P, Q)
    assert abs(a2 - (P[0]*Q[1] - P[1]*Q[0])) < 1e-12
    R = (P[0]+Q[0], P[1]+Q[1])
    fig, axes = new(8.4, 4.2, (-0.8, 5.0), (-0.7, 4.1), ncols=2)
    ax = axes[0, 0]
    ax.set_xlim(-0.8, 4.9); ax.set_ylim(-0.7, 4.0)
    fill(ax, [Sx, P, R, Q], GREY, 0.14)
    fill(ax, [Sx, P, Q], BLUE, 0.28)
    path(ax, [Sx, P, R, Q], closed=True, lw=1.0, color=GREY, ls=(0, (5, 3)))
    line(ax, P, Q, lw=1.0)
    arrow(ax, Sx, P, color=INK, lw=1.7, ms=11)
    arrow(ax, Sx, Q, color=INK, lw=1.7, ms=11)
    line(ax, (-0.5, 0), (4.8, 0), lw=0.5, color=GREY); line(ax, (0, -0.4), (0, 3.9), lw=0.5, color=GREY)
    pt(ax, Sx, "S", (-0.26, -0.26), size=15)
    pt(ax, P, "P", (0.25, -0.1), size=15)
    pt(ax, Q, "Q", (-0.2, 0.25), size=15)
    label(ax, R, r"P+Q-S", (0.0, 0.28), size=10.5, color=GREY)
    label(ax, (1.7, 0.45), r"P-S", (0.0, -0.3), size=11)
    label(ax, (0.5, 1.35), r"Q-S", (-0.4, 0.0), size=11)
    label(ax, (1.45, 1.1), r"\frac{1}{2}\mathrm{area2}", (0, 0), size=10.5)
    label(ax, (-0.55, 3.8), r"(a)", (0, 0), size=12)
    note(ax, r"$\mathrm{area2}\,S\,P\,Q=3.2\times2.7-0.9\times1.0=%.2f$" % a2, size=9.6)
    note(ax, r"the parallelogram; triangle $SPQ=%.3f$" % (a2/2), size=9.6)
    log(f"[area2] S=(0,0) P={P} Q={Q}: area2={a2:.6f}, parallelogram area={abs(cross(P,Q)):.6f}, triangle={area(Sx,P,Q):.6f}")
    # (b) smooth orbit: the area rate is half of x y' - y x'
    ax = axes[0, 1]
    ecc = 0.55
    a_ = 1.0; b_ = a_*np.sqrt(1-ecc**2)
    def pos(M):
        E = M
        for _ in range(80):
            E = M + ecc*np.sin(E)
        return np.array([a_*(np.cos(E)-ecc), b_*np.sin(E)]), E
    def vel(M):
        _, E = pos(M)
        Ed = 1.0/(1-ecc*np.cos(E))
        return np.array([-a_*np.sin(E)*Ed, b_*np.cos(E)*Ed])
    M0, h = -0.7, 0.6
    sc = 1.0
    orb = np.array([pos(m)[0] for m in np.linspace(0, 2*np.pi, 500)])
    ax.plot(orb[:, 0], orb[:, 1], color=INK, lw=1.4, zorder=3)
    p0 = pos(M0)[0]; v0 = vel(M0); p1 = pos(M0+h)[0]
    L = p0[0]*v0[1] - p0[1]*v0[0]
    sector = [tuple(pos(m)[0]) for m in np.linspace(M0, M0+h, 40)]
    fill(ax, [(0, 0)] + sector, BLUE, 0.30)
    tri_t = [(0, 0), tuple(p0), tuple(p0 + v0*h)]
    path(ax, tri_t, closed=True, lw=1.1, color=RED, ls=(0, (5, 3)))
    arrow(ax, tuple(p0), tuple(p0 + v0*h), color=RED, lw=1.5)
    line(ax, (0, 0), tuple(p0), lw=1.0); line(ax, (0, 0), tuple(p1), lw=1.0)
    ts = np.linspace(M0, M0+h, 4001)
    Ls = np.array([pos(m)[0][0]*vel(m)[1] - pos(m)[0][1]*vel(m)[0] for m in ts])
    sector_area = np.trapezoid(Ls/2, ts)
    tri_tan = abs(cross(p0, v0*h))/2
    tri_ch = area((0, 0), p0, p1)
    assert abs(Ls.max()-Ls.min()) < 1e-9
    log(f"[area rate] Kepler ellipse e={ecc}, L = x y' - y x' = {L:.9f} (constant to {Ls.max()-Ls.min():.1e}); "
        f"sector {sector_area:.9f}, tangent triangle {tri_tan:.9f}, L h/2 = {L*h/2:.9f}, chord triangle {tri_ch:.9f}")
    pt(ax, (0, 0), "S", (-0.12, 0.13), size=15)
    pt(ax, tuple(p0), "P", (-0.14, -0.1), size=14)
    pt(ax, tuple(p1), "Q", (0.14, 0.12), size=14)
    label(ax, tuple(p0 + v0*h), r"P+h\,v", (-0.0, -0.12), size=11, color=RED)
    label(ax, (-1.4, 0.95), r"(b)", (0, 0), size=12)
    ax.set_xlim(-1.62, 0.98); ax.set_ylim(-1.1, 1.0)
    note(ax, r"sector $SPQ$ in time $h$: $\frac{1}{2}L\,h=%.3f$" % (L*h/2), size=9.6)
    note(ax, r"red: the tangent step $h\,v$ has the same area", size=9.6, color=RED)
    fig.subplots_adjust(wspace=0.02, left=0.01, right=0.99, top=0.99, bottom=0.01)
    return fig


def _kepler_exact(r0, v0, mu, T, n=4000):
    # leapfrog with tiny step: reference orbit
    dt = T/n
    r = np.array(r0, float); v = np.array(v0, float)
    acc = lambda r: -mu*r/np.hypot(*r)**3
    out = [r.copy()]
    for _ in range(n):
        v += acc(r)*dt/2
        r += v*dt
        v += acc(r)*dt/2
        out.append(r.copy())
    return np.array(out)


def fig_limit():
    mu = 1.0
    r0 = (1.0, 0.0); v0 = (0.0, 0.78)
    En = 0.5*v0[1]**2 - mu/1.0
    a_ = -mu/(2*En)
    T = 2*np.pi*a_**1.5
    ref = _kepler_exact(r0, v0, mu, T)
    fig, axes = new(8.4, 3.5, (-0.85, 1.35), (-1.0, 0.85), ncols=3)
    ns = (8, 16, 32)
    for ax, n in zip(axes[0], ns):
        dt = T/n
        P = [np.array(r0), np.array(r0) + dt*np.array(v0)]
        for j in range(n):
            B_ = P[-1]
            P.append(2*B_ - P[-2] - dt**2*mu*B_/np.hypot(*B_)**3)
        P = np.array(P[:n+1])
        ar = [area((0, 0), tuple(P[i]), tuple(P[i+1])) for i in range(n)]
        assert max(ar) - min(ar) < 1e-12
        # distance from each vertex to the reference orbit
        dev = max(np.min(np.hypot(*(ref - p).T)) for p in P)
        ax.plot(ref[:, 0], ref[:, 1], color=GREY, lw=2.2, alpha=0.6, zorder=2)
        for i in range(n):
            fill(ax, [(0, 0), tuple(P[i]), tuple(P[i+1])], BLUE if i % 2 == 0 else OCHRE, 0.20)
        ax.plot(P[:, 0], P[:, 1], color=INK, lw=1.3, marker="o", ms=2.6, zorder=4, mec=INK)
        dot(ax, (0, 0), 3.4)
        label(ax, (0, 0), "S", (0.0, -0.1), size=12)
        inset(ax, r"$n=%d$" % n, y=0.93, size=12, style="normal", color=INK)
        note(ax, r"all $%d$ triangles equal: $%.4f$" % (n, ar[0]), size=9.2)
        note(ax, r"largest gap to the orbit: $%.3f$" % dev, size=9.2)
        log(f"[limit] n={n}: dt={dt:.4f}, areas equal to {max(ar)-min(ar):.1e}, area={ar[0]:.9f}, "
            f"max distance of a vertex from the fine reference orbit {dev:.4f}")
    fig.subplots_adjust(wspace=0.02, left=0.01, right=0.99, top=0.99, bottom=0.01)
    return fig


def fig_secant():
    x0 = 1.0
    P0 = (x0, x0**2)
    fig, axes = new(8.4, 5.2, (-0.2, 2.5), (-0.35, 5.2), ncols=2, gridspec_kw={"width_ratios": [1, 1.25]})
    ax = axes[0, 0]
    xs = np.linspace(0, 2.4, 300)
    ax.plot(xs, xs**2, color=INK, lw=1.5, zorder=3)
    line(ax, (0.3, 1 + 2*(0.3-1)), (2.0, 1 + 2*(2.0-1)), lw=1.1, color=RED, ls=(0, (6, 3)))
    Q1 = (2.0, 4.0)
    slope = (Q1[1] - P0[1])/1.0
    assert slope == 3.0
    line(ax, (0.3, 1 + 3*(0.3-1)), (2.15, 1 + 3*(2.15-1)), lw=1.1, color=BLUE)
    line(ax, P0, (2.0, 1.0), lw=0.8, color=GREY, ls=(0, (2, 2)))
    line(ax, (2.0, 1.0), Q1, lw=0.8, color=GREY, ls=(0, (2, 2)))
    label(ax, (1.5, 1.0), r"h", (0, -0.2), size=12)
    label(ax, (2.0, 2.5), r"(x+h)^2-x^2", (0.06, 0), size=10, ha="left")
    pt(ax, P0, "P", (-0.17, 0.3), size=14)
    pt(ax, Q1, "Q", (-0.2, 0.25), size=14, color=BLUE)
    dot(ax, (2.0, 1.0), 3.0, color=GREY)
    label(ax, (0.55, 4.0), r"y=x^2", (0, 0), size=12, ha="left")
    label(ax, (0.25, 4.9), r"(a)", (0, 0), size=12)
    note(ax, r"secant $PQ$, $h=1$: slope $3$", size=9.6, color=BLUE)
    note(ax, r"tangent at $P$: slope $2x=2$", size=9.6, color=RED)
    ax = axes[0, 1]
    x1, x2, y1, y2 = 0.75, 1.75, 0.3, 3.2
    ax.set_xlim(x1, x2); ax.set_ylim(y1, y2)
    xs = np.linspace(x1, x2, 300)
    ax.plot(xs, xs**2, color=INK, lw=1.5, zorder=3)
    line(ax, (x1, 1 + 2*(x1-1)), (x2, 1 + 2*(x2-1)), lw=1.2, color=RED, ls=(0, (6, 3)))
    cols = [BLUE, PLUM, GREEN, OCHRE]
    hs = [1.0, 0.5, 0.25, 0.125]
    for h, col in zip(hs, cols):
        Q = (x0 + h, (x0 + h)**2)
        sl = (Q[1] - P0[1])/h
        assert abs(sl - (2*x0 + h)) < 1e-12
        line(ax, (x1, P0[1] + sl*(x1-x0)), (x2, P0[1] + sl*(x2-x0)), lw=0.9, color=col)
        if h < 1:
            dot(ax, Q, 3.6, color=col)
        log(f"[secant] x=1, h={h}: slope ((x+h)^2-x^2)/h = {sl}")
    dot(ax, P0, 4.4)
    label(ax, P0, "P", (-0.05, 0.14), size=14)
    label(ax, (0.78, 3.07), r"(b)\ \mathrm{zoom\ at\ }P", (0, 0), size=11, ha="left")
    ty = 0.47
    inset(ax, r"slope $\frac{(x+h)^2-x^2}{h}=2x+h$ at $x=1$:", y=0.215, x=0.46, size=9.2, color=INK)
    for i, (h, col) in enumerate(zip(hs, cols)):
        inset(ax, r"$h=%s$: slope $%s$" % (("%g" % h), ("%g" % (2 + h))), y=0.165 - i*0.04, x=0.46, size=9.2, color=col, style="normal")
    fig.subplots_adjust(wspace=0.04, left=0.01, right=0.99, top=0.99, bottom=0.01)
    return fig


FIGS = {
    "lecture04-fig1": fig_construction,
    "lecture04-fig2": fig_equal_areas,
    "lecture04-fig3": fig_polygon,
    "lecture04-fig4": fig_limit,
    "lecture04-fig5": fig_converse,
    "lecture04-fig6": fig_area2,
    "lecture02-fig4": fig_secant,
    "lecture05-fig1": fig_construction,
    "lecture05-fig2": fig_equal_areas,
    "lecture05-fig3": fig_polygon,
    "lecture05-fig4": fig_converse,
    "lecture05-fig5": fig_area2,
    "lecture05-fig6": fig_secant,
    "lecture05-fig7": fig_limit,
}
