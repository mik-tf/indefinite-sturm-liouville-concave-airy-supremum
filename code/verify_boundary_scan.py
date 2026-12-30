#!/usr/bin/env python3
"""Adversarial boundary-hypothesis scan (MT-425) for symmetric concave indefinite Sturm-Liouville weights:
Tests non-sign-changing weights (w(1) >= 0), B -> 1+ boundary, flat tops,
multi-corner concave polygons, and step-weight scaling regimes eps vs a.
Zero scipy/matplotlib dependency; safe under python3 -I.
"""
import math
from pathlib import Path
import sys

import mpmath as mp
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_airy_supremum import exact_step_eigenvalues_mp, solve_half_indef_nd_dd


def main():
    mp.mp.dps = 60
    a1 = abs(mp.findroot(mp.airyai, mp.mpf("-2.33810741")))
    a1p = abs(mp.findroot(lambda z: mp.airyai(z, derivative=1), mp.mpf("-1.01879297")))
    C_Ai = float((a1 / a1p) ** 3)

    print("1. BOUNDARY w(1) >= 0 (NON-SIGN-CHANGING CONCAVE WEIGHTS ON [-1, 1]): RATIO <= 8 (FD N=400)")
    N = 400
    x = np.linspace(0.0, 1.0, N + 1)
    for name, w in [
        ("constant w=1", np.ones_like(x)),
        ("flat+ramp a=0.5, w(1)=0.2", np.where(x <= 0.5, 1.0, 1.0 - 1.6 * (x - 0.5))),
        ("parabola w=1-0.7*x^2", 1.0 - 0.7 * x**2),
        ("marginal w=1-x^2", 1.0 - x**2),
        ("marginal tent w=1-x", 1.0 - x),
    ]:
        le, lo, _, _ = solve_half_indef_nd_dd(w, L=1.0)
        rat = lo / le
        print(
            f"  {name:30s}: lam_e={le:.5f} (pi^2/4={math.pi**2/4:.5f}), "
            f"lam_o={lo:.5f} (2*pi^2={2*math.pi**2:.5f}), ratio={rat:.6f}"
        )
        assert le >= math.pi**2 / 4.0 - 1e-2
        assert lo <= 2.0 * math.pi**2 + 1e-2
        assert rat <= 8.0 + 1e-2 and rat < C_Ai

    print("\n2. NEAR-BOUNDARY B -> 1+ ON NORMALIZED [0, B] (FD N=400)")
    for B in [1.02, 1.05, 1.15, 1.5, 2.0, 3.0]:
        xb = np.linspace(0.0, B, 401)
        wb = 1.0 - xb
        le, lo, _, _ = solve_half_indef_nd_dd(wb, L=B)
        rat = lo / le
        print(f"  B={B:4.2f} (linear 1-x): lam_e={le:.5f}, lam_o={lo:.5f}, ratio={rat:.6f}")
        assert rat < C_Ai

    print("\n3. FLAT-TOP AND MULTI-CORNER CONCAVE POLYGONS ON [0, 6] (FD N=450)")
    L = 6.0
    xl = np.linspace(0.0, L, 451)
    for a in [0.1, 0.5, 0.9, 0.99]:
        wf = np.where(xl <= a, 1.0, 1.0 - (xl - a) / (1.0 - a))
        le, lo, _, _ = solve_half_indef_nd_dd(wf, L=L)
        rat = lo / le
        print(f"  flat top a={a:4.2f}: ratio={rat:.6f} < {C_Ai:.6f}")
        assert rat < C_Ai

    knots_list = [
        ("4-corner concave", [(0.0, 1.0), (0.3, 0.85), (0.7, 0.40), (1.0, 0.0), (2.0, -2.0), (6.0, -14.0)]),
        ("5-corner concave", [(0.0, 1.0), (0.2, 0.95), (0.5, 0.70), (1.0, 0.0), (1.5, -1.0), (3.0, -5.5), (6.0, -17.5)]),
    ]
    for label, pts in knots_list:
        xs_k = [p[0] for p in pts]
        ys_k = [p[1] for p in pts]
        slopes = [(ys_k[i + 1] - ys_k[i]) / (xs_k[i + 1] - xs_k[i]) for i in range(len(pts) - 1)]
        assert all(slopes[i + 1] <= slopes[i] + 1e-12 for i in range(len(slopes) - 1))
        wm = np.interp(xl, xs_k, ys_k)
        le, lo, _, _ = solve_half_indef_nd_dd(wm, L=L)
        rat = lo / le
        print(f"  {label:20s}: ratio={rat:.6f} < {C_Ai:.6f}")
        assert rat < C_Ai

    print("\n4. STEP WEIGHT SCALING SAMPLES: eps = a^2, eps = a, AND FIXED eps = 1")
    for a in [0.1, 0.04, 0.015]:
        _, _, r_sub = exact_step_eigenvalues_mp(a, a**2)
        _, _, r_lin = exact_step_eigenvalues_mp(a, a)
        _, _, r_fix = exact_step_eigenvalues_mp(a, 1.0)
        print(
            f"  a={a:.3f}: eps=a^2 -> {float(r_sub):9.4f}, "
            f"eps=a -> {float(r_lin):8.4f}, eps=1.0 -> {float(r_fix):.4f}"
        )
        assert r_sub > r_lin > r_fix and float(r_fix) < 10.0

    print("\nALL BOUNDARY CHECKS PASS")


if __name__ == "__main__":
    main()
