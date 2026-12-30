#!/usr/bin/env python3
"""Self-contained verification of the hereditary convexity counterexample witnesses.

Verifies:
1. Exact rational degenerate line limit (eps = 0) for W(x, y) = x^p + y^p
   on x(t) = (t, m t) with m = 1/2 and psi(x, y) = 2 y^2 - x y:
   - p = 6: LHS = 254/13, RHS = 3364/169, RHS - LHS = 62/169 > 0.
   - p = 8: LHS = 5102/257, RHS = 1331716/66049, RHS - LHS = 20502/66049 > 0.
2. Smooth, full-support, strictly log-concave witness at mpmath dps = 50:
   W(x, y) = (1/200)(x^2 + y^2) + x^6 + y^6 (Hess W >= (1/100) I_2),
   tilt Psi(x, y) = (alpha/2)(y - x/2)^2 + (1/200)(x^2 + y^2) with alpha = 10000,
   test function psi(x, y) = 2 y^2 - x y:
   verifies RHS - LHS > 0.2579 > 0 via tensor-product Gauss-Legendre quadrature.
"""

from fractions import Fraction
import sys

import mpmath as mp


def exact_degenerate_limit(p: int, m: Fraction, a: Fraction, b: Fraction, c: Fraction):
    """Exact rational LHS, RHS, and gap RHS - LHS for W(x, y) = x^p + y^p on (t, m t)."""
    mpow = m ** p
    denom_factor = 1 + mpow
    # T = (1 / (1 + m^p)) * [[m^p, -m^{p-1}], [-m, 1]], tr(T) = 1.
    tr_AT = (a * mpow - c * (m ** (p - 1) + m) + b) / denom_factor
    rhs = tr_AT * tr_AT
    hess_term = (
        Fraction(p - 1, 1)
        / denom_factor
        * ((a + c * m) ** 2 + (m ** (p - 2)) * (c + b * m) ** 2)
    )
    lhs = a * a + 2 * c * c + b * b + hess_term
    gap = rhs - lhs
    return lhs, rhs, gap


def gauss_legendre(n: int):
    """Compute n-point Gauss-Legendre nodes and weights on [-1, 1] at current mp.dps."""
    nodes = []
    weights = []
    m = (n + 1) // 2
    for i in range(1, m + 1):
        # Asymptotic initial guess for the i-th root of P_n.
        x = mp.cos(mp.pi * (mp.mpf(i) - mp.mpf("0.25")) / (mp.mpf(n) + mp.mpf("0.5")))
        for _ in range(100):
            p0 = mp.mpf(1)
            p1 = x
            for k in range(2, n + 1):
                pk = ((2 * k - 1) * x * p1 - (k - 1) * p0) / k
                p0, p1 = p1, pk
            dp = n * (x * p1 - p0) / (x * x - 1)
            dx = -p1 / dp
            x += dx
            if abs(dx) < mp.mpf(10) ** (-(mp.mp.dps - 2)):
                break
        # Final derivative evaluation for weight.
        p0 = mp.mpf(1)
        p1 = x
        for k in range(2, n + 1):
            pk = ((2 * k - 1) * x * p1 - (k - 1) * p0) / k
            p0, p1 = p1, pk
        dp = n * (x * p1 - p0) / (x * x - 1)
        w = 2 / ((1 - x * x) * dp * dp)
        nodes.append(-x)
        weights.append(w)
        if i != n - i + 1:
            nodes.append(x)
            weights.append(w)
    pairs = sorted(zip(nodes, weights), key=lambda t: t[0])
    return [p[0] for p in pairs], [p[1] for p in pairs]


def verify_smooth_witness(alpha_val: int, nx: int, ns: int, xmax_str: str, smax_str: str):
    """Evaluate LHS, RHS, denominator, and gap RHS - LHS for W = (1/200)(x^2+y^2) + x^6 + y^6."""
    eps = mp.mpf(1) / mp.mpf(100)
    alpha = mp.mpf(alpha_val)
    inv_sqrt_alpha = 1 / mp.sqrt(alpha)
    xmax = mp.mpf(xmax_str)
    smax = mp.mpf(smax_str)

    ux, wx = gauss_legendre(nx)
    us, ws = gauss_legendre(ns)

    # Map x from [-1, 1] to [0, xmax], s from [-1, 1] to [-smax, smax].
    xs = [mp.mpf("0.5") * xmax * (u + 1) for u in ux]
    wxs = [mp.mpf("0.5") * xmax * w for w in wx]
    ss = [smax * u for u in us]
    wss = [smax * w for w in ws]

    # psi(x, y) = 2 y^2 - x y => A = [[0, -1], [-1, 4]], ||Hess psi||_HS^2 = 18, tr(A) = 4.
    hs_norm_sq = mp.mpf(18)

    z = mp.mpf(0)
    num_lhs = mp.mpf(0)
    num_lpsi = mp.mpf(0)
    num_denom = mp.mpf(0)

    for x, wx_i in zip(xs, wxs):
        x2 = x * x
        x4 = x2 * x2
        x5 = x4 * x
        x6 = x5 * x
        half_x = mp.mpf("0.5") * x
        for s, ws_j in zip(ss, wss):
            y = half_x + s * inv_sqrt_alpha
            y2 = y * y
            y4 = y2 * y2
            y5 = y4 * y
            y6 = y5 * y

            # Total exponent V(x, y) = W(x, y) + Psi(x, y)
            # = eps * (x^2 + y^2) + x^6 + y^6 + s^2 / 2.
            exponent = eps * (x2 + y2) + x6 + y6 + mp.mpf("0.5") * s * s
            if exponent > 250:
                continue
            wt = wx_i * ws_j * mp.exp(-exponent)

            # grad W = (eps x + 6 x^5, eps y + 6 y^5)
            gwx = eps * x + 6 * x5
            gwy = eps * y + 6 * y5

            # Hess W = diag(eps + 30 x^4, eps + 30 y^4)
            hwxx = eps + 30 * x4
            hwyy = eps + 30 * y4

            # grad psi = (-y, 4 y - x)
            gpsix = -y
            gpsiy = 4 * y - x

            lhs_val = hs_norm_sq + hwxx * gpsix * gpsix + hwyy * gpsiy * gpsiy
            lpsi_val = 4 - (gwx * gpsix + gwy * gpsiy)
            denom_val = 2 - (gwx * x + gwy * y)

            z += wt
            num_lhs += wt * lhs_val
            num_lpsi += wt * lpsi_val
            num_denom += wt * denom_val

    lhs = num_lhs / z
    mean_lpsi = num_lpsi / z
    denom = num_denom / z
    rhs = (mean_lpsi * mean_lpsi) / denom
    gap = rhs - lhs
    return lhs, rhs, denom, gap


def main() -> int:
    print("=== 1. Exact Rational Degenerate Line Limit (fractions.Fraction) ===")
    m = Fraction(1, 2)
    a, b, c = Fraction(0), Fraction(4), Fraction(-1)  # psi(x, y) = 2 y^2 - x y

    lhs6, rhs6, gap6 = exact_degenerate_limit(6, m, a, b, c)
    print(f"p = 6, m = 1/2: LHS = {lhs6} ({float(lhs6):.12f}), RHS = {rhs6} ({float(rhs6):.12f}), gap = {gap6} ({float(gap6):+.12f})")
    assert lhs6 == Fraction(254, 13), f"Expected 254/13, got {lhs6}"
    assert rhs6 == Fraction(3364, 169), f"Expected 3364/169, got {rhs6}"
    assert gap6 == Fraction(62, 169) and gap6 > 0, f"Expected 62/169, got {gap6}"

    lhs8, rhs8, gap8 = exact_degenerate_limit(8, m, a, b, c)
    print(f"p = 8, m = 1/2: LHS = {lhs8} ({float(lhs8):.12f}), RHS = {rhs8} ({float(rhs8):.12f}), gap = {gap8} ({float(gap8):+.12f})")
    assert lhs8 == Fraction(5102, 257), f"Expected 5102/257, got {lhs8}"
    assert rhs8 == Fraction(1331716, 66049), f"Expected 1331716/66049, got {rhs8}"
    assert gap8 == Fraction(20502, 66049) and gap8 > 0, f"Expected 20502/66049, got {gap8}"

    print("\n=== 2. Smooth Full-Support Strictly Log-Concave Witness (mpmath dps = 50) ===")
    mp.mp.dps = 50
    lhs, rhs, denom, gap = verify_smooth_witness(10000, 64, 48, "3.0", "11.0")
    print(f"W(x, y) = (1/200)(x^2 + y^2) + x^6 + y^6, alpha = 10000 (64x48 on [0, 3.0] x [-11, 11]):")
    print(f"  LHS   = {mp.nstr(lhs, 20)}")
    print(f"  RHS   = {mp.nstr(rhs, 20)}")
    print(f"  denom = {mp.nstr(denom, 20)}")
    print(f"  gap   = {mp.nstr(gap, 20)}")
    assert denom > 0, f"Expected positive denominator, got {denom}"
    assert gap > mp.mpf("0.2579"), f"Expected gap > 0.2579, got {gap}"

    print("\nALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
