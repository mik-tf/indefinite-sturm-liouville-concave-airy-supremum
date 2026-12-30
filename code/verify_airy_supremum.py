#!/usr/bin/env python3
"""Pure-Python + NumPy + mpmath verification for P111 (W24-A5):
Sharp Airy supremum for symmetric concave sign-changing Sturm-Liouville weights.
Zero scipy/matplotlib dependency so it runs cleanly in the standard `math` venv.
"""
import math
import numpy as np
import mpmath as mp

mp.mp.dps = 50


def bisect_root(fn, lo, hi, tol=1e-12, max_iter=120):
    flo = fn(lo)
    fhi = fn(hi)
    if flo == 0.0:
        return lo
    if fhi == 0.0:
        return hi
    if flo * fhi > 0:
        raise ValueError(f"Root not bracketed: f({lo})={flo}, f({hi})={fhi}")
    for _ in range(max_iter):
        mid = 0.5 * (lo + hi)
        if hi - lo < tol:
            return mid
        fmid = fn(mid)
        if fmid == 0.0:
            return mid
        if flo * fmid < 0:
            hi, fhi = mid, fmid
        else:
            lo, flo = mid, fmid
    return 0.5 * (lo + hi)


def solve_half_indef_nd_dd(w_vals, L):
    """Finite-difference lowest positive eigenvalues for ND (even) and DD (odd) on [0, L]."""
    N = len(w_vals) - 1
    h = L / N
    # DD: interior nodes j=1..N-1
    M_dd = N - 1
    K_dd = (
        np.diag(np.full(M_dd, 2.0 / h**2))
        + np.diag(np.full(M_dd - 1, -1.0 / h**2), 1)
        + np.diag(np.full(M_dd - 1, -1.0 / h**2), -1)
    )
    ev_Kd, vec_Kd = np.linalg.eigh(K_dd)
    inv_d = (vec_Kd / np.sqrt(ev_Kd)) @ vec_Kd.T
    M_dd_mat = inv_d @ np.diag(w_vals[1:-1]) @ inv_d
    mu_dd_vals, vec_dd = np.linalg.eigh(M_dd_mat)
    mu_dd = float(mu_dd_vals[-1])
    uo_int = (vec_Kd / np.sqrt(ev_Kd)) @ (vec_Kd.T @ vec_dd[:, -1])
    uo = np.concatenate([[0.0], uo_int, [0.0]])
    if uo[1] < 0:
        uo = -uo
    norm_o = math.sqrt(float(np.sum(w_vals * uo**2) * h))
    uo /= norm_o

    # ND: nodes j=0..N-1 with half-weight at j=0 (symmetrized reflected BC)
    K_nd = (
        np.diag(np.full(N, 2.0 / h**2))
        + np.diag(np.full(N - 1, -1.0 / h**2), 1)
        + np.diag(np.full(N - 1, -1.0 / h**2), -1)
    )
    K_nd[0, 1] = -math.sqrt(2.0) / h**2
    K_nd[1, 0] = -math.sqrt(2.0) / h**2
    ev_Kn, vec_Kn = np.linalg.eigh(K_nd)
    inv_n = (vec_Kn / np.sqrt(ev_Kn)) @ vec_Kn.T
    M_nd_mat = inv_n @ np.diag(w_vals[:-1]) @ inv_n
    mu_nd_vals, vec_nd = np.linalg.eigh(M_nd_mat)
    mu_nd = float(mu_nd_vals[-1])
    ue_raw = (vec_Kn / np.sqrt(ev_Kn)) @ (vec_Kn.T @ vec_nd[:, -1])
    ue_raw[0] *= math.sqrt(2.0)
    ue = np.concatenate([ue_raw, [0.0]])
    if ue[0] < 0:
        ue = -ue
    norm_e = math.sqrt(float((0.5 * w_vals[0] * ue[0] ** 2 + np.sum(w_vals[1:-1] * ue[1:-1] ** 2)) * h))
    ue /= norm_e

    return 1.0 / mu_nd, 1.0 / mu_dd, ue, uo


def bisect_mp(fn, lo, hi, n_iter=120):
    flo = fn(lo)
    fhi = fn(hi)
    if flo == 0:
        return lo
    if fhi == 0:
        return hi
    assert flo * fhi < 0, f"Root not bracketed: {flo}, {fhi}"
    for _ in range(n_iter):
        mid = (lo + hi) / 2
        fmid = fn(mid)
        if fmid == 0:
            return mid
        if flo * fmid < 0:
            hi, fhi = mid, fmid
        else:
            lo, flo = mid, fmid
    return (lo + hi) / 2


def exact_tent_eigenvalues_mp(b):
    """Exact Airy-function transcendental root for w_b(x) = 1 - b*|x| on [-1, 1], b >= 0."""
    mp.mp.dps = 60
    b_mp = mp.mpf(b)
    if b == 0:
        lam_e = (mp.pi / 2) ** 2
        lam_o = mp.pi**2
        return lam_e, lam_o, lam_o / lam_e

    def f_even(s):
        # Normalize by airybi(z1) when z1 > 0 to avoid exponential growth overflow in Bi(z1).
        z0 = -s / (b_mp ** (mp.mpf(2) / 3))
        z1 = s * (b_mp ** (mp.mpf(1) / 3)) * (1 - 1 / b_mp)
        if z1 > 1:
            return mp.airyai(z0, derivative=1) - mp.airybi(z0, derivative=1) * (mp.airyai(z1) / mp.airybi(z1))
        return mp.airyai(z0, derivative=1) * mp.airybi(z1) - mp.airybi(z0, derivative=1) * mp.airyai(z1)

    def f_odd(s):
        z0 = -s / (b_mp ** (mp.mpf(2) / 3))
        z1 = s * (b_mp ** (mp.mpf(1) / 3)) * (1 - 1 / b_mp)
        if z1 > 1:
            return mp.airyai(z0) - mp.airybi(z0) * (mp.airyai(z1) / mp.airybi(z1))
        return mp.airyai(z0) * mp.airybi(z1) - mp.airybi(z0) * mp.airyai(z1)

    def first_root(fn, s_start, s_step, s_max):
        prev_s = mp.mpf(s_start)
        prev_f = fn(prev_s)
        s = prev_s + s_step
        while s <= s_max:
            cur_f = fn(s)
            if prev_f * cur_f <= 0:
                return bisect_mp(fn, prev_s, s, n_iter=150)
            prev_s, prev_f = s, cur_f
            s += s_step
        raise RuntimeError("Root not found in scan range")

    scale = b_mp ** (mp.mpf(2) / 3)
    step = mp.mpf("0.15") * (scale if b > 1 else 1)
    s_e = first_root(f_even, mp.mpf("0.2") * (scale if b > 1 else 1), step, 5 * scale + 10)
    s_o = first_root(f_odd, mp.mpf("0.5") * (scale if b > 1 else 1), step, 8 * scale + 15)
    lam_e = s_e**3
    lam_o = s_o**3
    return lam_e, lam_o, lam_o / lam_e


def exact_step_eigenvalues_mp(a, eps):
    """Exact transcendental roots for symmetric step weight w=1 on |x|<a, w=-eps on a<|x|<1."""
    mp.mp.dps = 60
    a_mp = mp.mpf(a)
    eps_mp = mp.mpf(eps)
    seps = mp.sqrt(eps_mp)

    def f_even(k):
        return mp.sin(k * a_mp) * mp.tanh(k * seps * (1 - a_mp)) - seps * mp.cos(k * a_mp)

    def f_odd(k):
        return mp.cos(k * a_mp) * mp.tanh(k * seps * (1 - a_mp)) + seps * mp.sin(k * a_mp)

    k_e_hi = mp.pi / (2 * a_mp) * mp.mpf("0.9999")
    k_e = bisect_mp(f_even, mp.mpf("1e-8"), k_e_hi, n_iter=150)
    k_o_lo = mp.pi / (2 * a_mp) * mp.mpf("1.00001")
    k_o_hi = mp.pi / a_mp * mp.mpf("0.99999")
    k_o = bisect_mp(f_odd, k_o_lo, k_o_hi, n_iter=150)
    lam_e = k_e**2
    lam_o = k_o**2
    return lam_e, lam_o, lam_o / lam_e


def main():
    mp.mp.dps = 60
    a1 = abs(mp.findroot(mp.airyai, mp.mpf("-2.33810741")))
    a1p = abs(mp.findroot(lambda z: mp.airyai(z, derivative=1), mp.mpf("-1.01879297")))
    C_Ai = (a1 / a1p) ** 3

    print("1. 60-DIGIT WORKING-PRECISION AIRY CONSTANTS")
    print(f"  |a_1|              = {mp.nstr(a1, 40)}")
    print(f"  |a_1'|             = {mp.nstr(a1p, 40)}")
    print(f"  (|a_1|/|a_1'|)^3   = {mp.nstr(C_Ai, 40)}")
    assert abs(float(C_Ai) - 12.087474040854078) < 1e-12

    print("\n2. EXACT AIRY TENT FAMILY w_b(x) = 1 - b|x| ON [-1, 1]")
    prev_rat = mp.mpf(0)
    for b in [0, 0.5, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 8.0, 10.0]:
        le, lo, rat = exact_tent_eigenvalues_mp(b)
        gap = C_Ai - rat
        print(f"  b={b:5.1f}: lam1+={float(le):11.6f}, lam2+={float(lo):12.6f}, ratio={mp.nstr(rat, 16)}, gap={mp.nstr(gap, 4)}")
        assert rat < C_Ai
        assert rat > prev_rat
        prev_rat = rat
    assert prev_rat > mp.mpf("12.0874")

    print("\n3. QUADRATIC WEIGHTS w_b(x) = 1 - b*x^2 ON [-1, 1] -> LIMIT 9")
    N_q = 450
    x_q = np.linspace(0.0, 1.0, N_q + 1)
    for b in [0.0, 0.5, 1.0, 2.0, 5.0, 10.0, 25.0, 50.0, 100.0, 200.0]:
        w_q = 1.0 - b * x_q**2
        le, lo, _, _ = solve_half_indef_nd_dd(w_q, L=1.0)
        rat = lo / le
        print(f"  b={b:6.1f}: lam1+={le:11.6f}, lam2+={lo:12.6f}, ratio={rat:.8f}")
        assert rat < 9.01
    assert abs(rat - 9.0) < 0.03

    print("\n4. NORMALIZED TWO-PARAMETER CONCAVE POLYGONS w_{a,r} ON [0, 6]")
    N_p = 450
    L_p = 6.0
    x_p = np.linspace(0.0, L_p, N_p + 1)
    for a, r in [(0.0, 1.0), (0.5, 0.0), (0.95, 0.0), (0.5, 0.5), (0.95, 0.95), (0.2, 0.8)]:
        if a == 0.0 and r == 1.0:
            w_p = 1.0 - x_p
        else:
            w_p = 1.0 - r * x_p - (1.0 - r) * np.maximum(0.0, x_p - a) / (1.0 - a)
        le, lo, _, _ = solve_half_indef_nd_dd(w_p, L=L_p)
        rat = lo / le
        print(f"  (a={a:.2f}, r={r:.2f}): lam_e={le:.6f}, lam_o={lo:.6f}, ratio={rat:.6f}")
        assert rat < float(C_Ai)

    print("\n5. WRONSKIAN REVERSAL, +,-,+ PROFILE OF d = ue^2 - uo^2, AND WALL GAIN")
    N_w = 500
    L_w = 5.0
    x_w = np.linspace(0.0, L_w, N_w + 1)
    h_w = L_w / N_w
    w_w = 1.0 - 0.5 * x_w - 0.5 * np.maximum(0.0, x_w - 0.5) / 0.5
    le_w, lo_w, ue, uo = solve_half_indef_nd_dd(w_w, L=L_w)
    ue_p = np.gradient(ue, h_w)
    uo_p = np.gradient(uo, h_w)
    W = ue * uo_p - ue_p * uo
    idx_min = int(np.argmin(W[1:-1])) + 1
    d_prof = ue**2 - uo**2
    sign_changes = int(np.sum(d_prof[:-1] * d_prof[1:] < 0))
    se = abs(float((ue[-1] - ue[-2]) / h_w))
    so = abs(float((uo[-1] - uo[-2]) / h_w))
    gain = se**2 / le_w - so**2 / lo_w
    print(f"  W(0)={W[0]:.6f} > 0, min W at x={x_w[idx_min]:.3f} (turning point x=1.000), W(L)={W[-1]:.2e}")
    print(f"  d(0)={d_prof[0]:.6f} > 0, sign changes={sign_changes} (+,-,+), d(L-h)={d_prof[-2]:.3e} > 0")
    print(f"  |ue'(L)|={se:.6e} >= |uo'(L)|={so:.6e}, wall gain={gain:.6e} > 0")
    assert W[0] > 0
    assert abs(x_w[idx_min] - 1.0) <= 2 * h_w
    assert d_prof[0] > 0 and sign_changes == 2 and d_prof[-2] > 0
    assert se >= so and gain > 0

    print("\n6. NON-CONCAVE STEP COUNTEREXAMPLE (THEOREM 2): eps = a^2")
    prev_step = mp.mpf(0)
    for a in [0.3, 0.15, 0.08, 0.04, 0.02]:
        eps = a**2
        le_s, lo_s, rat_s = exact_step_eigenvalues_mp(a, eps)
        asymp = (math.pi**2 * (1.0 - a)) / (4.0 * a)
        print(
            f"  a={a:.2f}, eps={eps:.4f}: lam1+={float(le_s):8.4f}, lam2+={float(lo_s):11.4f}, "
            f"ratio={float(rat_s):9.4f} (asymp ~ {asymp:8.4f})"
        )
        assert rat_s > prev_step
        prev_step = rat_s
    assert prev_step > 100

    print("\nALL PASS")


if __name__ == "__main__":
    main()
