#!/usr/bin/env python3
"""Draw the three Annals-style figures into ../figures as PDF and PNG."""
import math
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import mpmath as mp
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_airy_supremum import (
    exact_step_eigenvalues_mp,
    exact_tent_eigenvalues_mp,
    solve_half_indef_nd_dd,
)

OUT = Path(__file__).resolve().parent.parent / "figures"
OUT.mkdir(parents=True, exist_ok=True)

BLUE, ORANGE, GREEN, GREY = "#0072B2", "#D55E00", "#009E73", "#555555"
plt.rcParams.update({
    "font.family": "serif",
    "mathtext.fontset": "cm",
    "font.size": 9.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "legend.frameon": False,
    "pdf.fonttype": 42,
})


def save(fig, name: str):
    for ext in ("pdf", "png"):
        meta = {"CreationDate": None} if ext == "pdf" else None
        fig.savefig(OUT / f"{name}.{ext}", dpi=220, bbox_inches="tight", metadata=meta)
    plt.close(fig)


def fig1_airy_supremum(c_ai: float):
    """Left: tent family 1 - b|x| vs quadratic 1 - b x^2. Right: step-weight blowup."""
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.2, 3.05))

    # Left: steepness b in [0, 8] (step 0.25 so b=1.0 is exact)
    bs_tent = np.linspace(0.0, 8.0, 33)
    ratios_tent = [float(exact_tent_eigenvalues_mp(float(b))[2]) for b in bs_tent]

    bs_quad = np.linspace(0.0, 8.0, 33)
    N_q = 300
    x_q = np.linspace(0.0, 1.0, N_q + 1)
    ratios_quad = []
    for b in bs_quad:
        le, lo, _, _ = solve_half_indef_nd_dd(1.0 - float(b) * x_q**2, L=1.0)
        ratios_quad.append(lo / le)

    idx_b1 = int(np.argmin(np.abs(bs_tent - 1.0)))
    r_b1 = ratios_tent[idx_b1]
    ax.axhline(c_ai, color="black", lw=1.1, ls="--", label=r"Airy supremum $(|a_1|/|a_1'|)^3$")
    ax.axhline(9.0, color=GREY, lw=0.95, ls=":", label=r"harmonic limit $9$")
    ax.plot(bs_tent, ratios_tent, color=BLUE, lw=1.7, label=r"tent $1 - b|x|$")
    ax.plot(bs_quad, ratios_quad, color=ORANGE, lw=1.55, ls="-.", label=r"quadratic $1 - bx^2$")
    ax.plot([1.0], [r_b1], "o", color=BLUE, ms=4.5, zorder=5)

    ax.annotate(
        rf"$b=1$: ${r_b1:.3f} \leq 8$",
        xy=(1.0, r_b1),
        xytext=(0.10, 11.05),
        fontsize=7.7,
        arrowprops={"arrowstyle": "->", "color": GREY, "lw": 0.85},
    )
    ax.annotate(
        r"$12.0875\dots$",
        xy=(6.6, c_ai),
        xytext=(4.5, 13.05),
        fontsize=8.4,
        arrowprops={"arrowstyle": "->", "color": "black", "lw": 0.85},
    )
    ax.set(
        xlim=(0.0, 8.0),
        ylim=(3.5, 13.8),
        xlabel=r"steepness parameter $b$",
        ylabel=r"eigenvalue ratio $\lambda_2^+ / \lambda_1^+$",
    )
    ax.legend(loc="lower right", fontsize=7.8)

    # Right: non-concave step weight blowup vs 1/a
    a_vals = np.geomspace(0.018, 0.35, 22)
    inv_a = 1.0 / a_vals
    r_sub = [float(exact_step_eigenvalues_mp(float(a), float(a) ** 2)[2]) for a in a_vals]
    r_lin = [float(exact_step_eigenvalues_mp(float(a), float(a))[2]) for a in a_vals]
    r_fix = [float(exact_step_eigenvalues_mp(float(a), 1.0)[2]) for a in a_vals]

    bx.axhline(c_ai, color="black", lw=1.1, ls="--")
    bx.plot(inv_a, r_sub, color=BLUE, lw=1.7, label=r"$\epsilon = a^2$ (blowup)")
    bx.plot(inv_a, r_lin, color=GREEN, lw=1.5, ls="-.", label=r"$\epsilon = a$ (blowup)")
    bx.plot(inv_a, r_fix, color=ORANGE, lw=1.4, ls=":", label=r"$\epsilon = 1$ (bounded $\to 9$)")
    bx.annotate(
        r"Airy bound $12.0875$",
        xy=(22.0, c_ai),
        xytext=(24.0, 26.0),
        fontsize=8.2,
        arrowprops={"arrowstyle": "->", "color": "black", "lw": 0.85},
    )
    bx.set(
        xlim=(2.5, 57.0),
        ylim=(0.0, 145.0),
        xlabel=r"inverse core half-width $1/a$",
        ylabel=r"eigenvalue ratio $\lambda_2^+ / \lambda_1^+$",
    )
    bx.legend(loc="upper left", fontsize=8.0)

    fig.tight_layout(w_pad=2.2)
    save(fig, "fig1_airy_supremum")


def fig2_wronskian_profile():
    """Left: Wronskian W(x) turning at x=1. Right: +,-,+ profile d(x) = ue^2 - uo^2."""
    L, N = 5.0, 500
    x = np.linspace(0.0, L, N + 1)
    h = L / N
    w = 1.0 - 0.5 * x - 0.5 * np.maximum(0.0, x - 0.5) / 0.5
    _, _, ue, uo = solve_half_indef_nd_dd(w, L=L)
    ue_p = np.gradient(ue, h)
    uo_p = np.gradient(uo, h)
    W = ue * uo_p - ue_p * uo
    d = ue**2 - uo**2

    # Locate W zero c and d zeros p, q
    ic = int(np.where(W[:-1] * W[1:] <= 0)[0][0])
    c_zero = float(x[ic] - W[ic] * h / (W[ic + 1] - W[ic]))
    iz = np.where(d[:-1] * d[1:] <= 0)[0]
    p_zero = float(x[iz[0]] - d[iz[0]] * h / (d[iz[0] + 1] - d[iz[0]]))
    q_zero = float(x[iz[1]] - d[iz[1]] * h / (d[iz[1] + 1] - d[iz[1]]))

    mask = x <= 2.8
    xm = x[mask]
    Wm = W[mask]
    dm = d[mask]

    print(
        f"fig2 stats: c={c_zero:.5f}, min_W={float(np.min(Wm)):.5f}, "
        f"p={p_zero:.5f}, q={q_zero:.5f}, min_d={float(np.min(dm)):.5f}, "
        f"max_d_tail={float(np.max(dm[xm > 1.0])):.5f}"
    )

    fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.2, 3.05))

    # Left: Wronskian W(x)
    ax.axvspan(1.0, 2.8, color=ORANGE, alpha=0.10, lw=0)
    ax.axhline(0.0, color=GREY, lw=0.85, ls=":")
    ax.axvline(1.0, color=GREY, lw=0.95, ls="--")
    ax.plot(xm, Wm, color=BLUE, lw=1.7)
    ax.plot([c_zero], [0.0], "o", color="black", ms=4.2, zorder=5)
    idx_turn = int(np.argmin(np.abs(xm - 1.0)))
    ax.plot([1.0], [Wm[idx_turn]], "s", color=ORANGE, ms=4.5, zorder=5)
    ax.annotate(
        rf"zero $c \approx {c_zero:.2f}$",
        xy=(c_zero, 0.0),
        xytext=(c_zero + 0.35, 1.35),
        fontsize=8.3,
        arrowprops={"arrowstyle": "->", "color": "black", "lw": 0.85},
    )
    ax.annotate(
        r"turning point $x=1$",
        xy=(1.0, Wm[idx_turn]),
        xytext=(1.28, -1.80),
        fontsize=8.3,
        arrowprops={"arrowstyle": "->", "color": ORANGE, "lw": 0.85},
    )
    ax.text(2.05, 3.25, r"negative wing ($w<0$)", fontsize=8.2, color=ORANGE, ha="center")
    ax.set(
        xlim=(0.0, 2.8),
        ylim=(-2.25, float(np.max(Wm)) * 1.10),
        xlabel=r"coordinate $x$",
        ylabel=r"Wronskian $W(x)$",
    )

    # Right: +,-,+ profile d(x)
    bx.axhline(0.0, color=GREY, lw=0.85, ls=":")
    bx.axvline(0.5, color=GREY, lw=0.95, ls="--")
    bx.fill_between(xm, 0.0, dm, where=(dm >= 0.0), interpolate=True, color=BLUE, alpha=0.18, lw=0)
    bx.fill_between(xm, 0.0, dm, where=(dm <= 0.0), interpolate=True, color=ORANGE, alpha=0.18, lw=0)
    bx.plot(xm, dm, color="black", lw=1.5)
    bx.plot([p_zero, q_zero], [0.0, 0.0], "o", color="black", ms=4.0, zorder=5)
    bx.annotate(
        rf"knot $a=0.5$",
        xy=(0.5, -1.05),
        xytext=(1.02, -1.15),
        fontsize=8.2,
        arrowprops={"arrowstyle": "->", "color": GREY, "lw": 0.85},
    )
    bx.annotate(
        r"positive tail ($d>0$)",
        xy=(1.45, float(dm[np.argmax(dm[xm > 1.0]) + int(np.sum(xm <= 1.0))])),
        xytext=(1.50, 0.72),
        fontsize=8.2,
        arrowprops={"arrowstyle": "->", "color": BLUE, "lw": 0.85},
    )
    bx.text(0.14, 0.30, r"$+$", fontsize=10, color=BLUE, fontweight="bold")
    bx.text(0.75, -0.55, r"$-$", fontsize=11, color=ORANGE, fontweight="bold")
    bx.text(1.45, 0.10, r"$+$", fontsize=10, color=BLUE, fontweight="bold")
    bx.set(
        xlim=(0.0, 2.8),
        ylim=(-1.48, float(np.max(dm)) * 1.12),
        xlabel=r"coordinate $x$",
        ylabel=r"$d(x) = u_e(x)^2 - u_o(x)^2$",
    )

    fig.tight_layout(w_pad=2.2)
    save(fig, "fig2_wronskian_profile")


def fig3_polygon_landscape(c_ai: float):
    """Left: normalized concave weights w(0)=1, w(1)=0. Right: ratio across two-parameter w_{a,r}."""
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.2, 3.05))

    x = np.linspace(0.0, 2.0, 201)
    ax.axvspan(0.0, 1.0, color=BLUE, alpha=0.08, lw=0)
    ax.axhline(0.0, color=GREY, lw=0.85, ls=":")
    ax.axvline(1.0, color=GREY, lw=0.85, ls=":")
    ax.plot(x, 1.0 - x, color=BLUE, lw=1.7, label=r"linear $1 - x$ ($r=1$)")
    ax.plot(x, 1.0 - 0.5 * x - 0.5 * np.maximum(0.0, x - 0.5) / 0.5, color=GREEN, lw=1.55, ls="-.", label=r"$w_{0.5, 0.5}(x)$")
    ax.plot(x, 1.0 - np.maximum(0.0, x - 0.5) / 0.5, color=ORANGE, lw=1.5, ls="--", label=r"flat top $w_{0.5, 0}(x)$")
    ax.plot(x, 1.0 - x**2, color="black", lw=1.25, ls=":", label=r"quadratic $1 - x^2$")
    ax.plot([1.0], [0.0], "o", color="black", ms=4.0, zorder=5)
    ax.text(0.5, 1.10, r"positive core", fontsize=8.2, color=BLUE, ha="center")
    ax.set(
        xlim=(0.0, 2.0),
        ylim=(-3.10, 1.32),
        xlabel=r"coordinate $x$",
        ylabel=r"normalized weight $w(x)$",
    )
    ax.legend(loc="lower left", fontsize=7.0, handlelength=1.4, labelspacing=0.3)

    # Right: ratio vs r for fixed knot a in {0.2, 0.5, 0.8}
    L_p, N_p = 6.0, 320
    xp = np.linspace(0.0, L_p, N_p + 1)
    rs = np.linspace(0.0, 1.0, 15)
    for a, col, ls in [(0.2, BLUE, "-"), (0.5, GREEN, "-."), (0.8, ORANGE, "--")]:
        rats = []
        for r in rs:
            if r >= 0.9999:
                wp = 1.0 - xp
            else:
                wp = 1.0 - r * xp - (1.0 - r) * np.maximum(0.0, xp - a) / (1.0 - a)
            le, lo, _, _ = solve_half_indef_nd_dd(wp, L=L_p)
            rats.append(lo / le)
        bx.plot(rs, rats, color=col, lw=1.6, ls=ls, label=rf"$a = {a:.1f}$")

    bx.axhline(c_ai, color="black", lw=1.1, ls="--")
    bx.annotate(
        r"Airy limit $12.0875$",
        xy=(0.82, c_ai),
        xytext=(0.18, 12.62),
        fontsize=8.3,
        arrowprops={"arrowstyle": "->", "color": "black", "lw": 0.85},
    )
    bx.set(
        xlim=(0.0, 1.0),
        ylim=(5.5, 13.3),
        xlabel=r"initial downward slope $r$",
        ylabel=r"eigenvalue ratio $\lambda_o / \lambda_e$",
    )
    bx.legend(loc="lower right", fontsize=8.2)

    fig.tight_layout(w_pad=2.2)
    save(fig, "fig3_polygon_landscape")


def main():
    mp.mp.dps = 40
    a1 = abs(mp.findroot(mp.airyai, mp.mpf("-2.33810741")))
    a1p = abs(mp.findroot(lambda z: mp.airyai(z, derivative=1), mp.mpf("-1.01879297")))
    c_ai = float((a1 / a1p) ** 3)
    fig1_airy_supremum(c_ai)
    fig2_wronskian_profile()
    fig3_polygon_landscape(c_ai)
    print("Generated 3 figures in figures/ (PDF + PNG).")


if __name__ == "__main__":
    main()
