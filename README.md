# The (B)-Conjecture and Hereditary Convexity: Necessary Condition and Disproof of Question 15 / Question 16

This standalone package contains a self-contained proof, exact rational and high-precision numerical verification script, and independent audit summary establishing a necessary condition for hereditary convexity of even log-concave probability measures on R^n (n >= 2) and disproving Question 15 (label `q:ce`) of Cordero-Erausquin and Eskenazis (arXiv:2506.16941v1), cited as Question 16 in Armeniakos and Ulivelli (arXiv:2602.23350v2), even modulo GL_n(R).

## Main Results

1. Necessary condition (Theorem 1): Let n >= 2 and let mu be an even log-concave probability measure on R^n with C^2 density f(x) = exp(-W(x)), where W is even and convex with at most polynomial growth of its gradient and Hessian. If mu is hereditarily convex in the sense of Definition 8, eq. (59) of Cordero-Erausquin and Eskenazis (arXiv:2506.16941v1) and eq. (4) of Armeniakos and Ulivelli (arXiv:2602.23350v2), then Ball's 1-body

   K_1(f) = {x in R^n : int_0^inf exp(-W(t x)) dt >= 1}

   must be a Euclidean ball centered at the origin. Consequently, there exists S in GL_n(R) such that S_# mu is hereditarily convex only if K_1(f) is an origin-centered ellipsoid.

2. Disproof of Question 15 / Question 16 (Corollary 2): For every even integer p >= 4 and every eps >= 0, the D_4-symmetric even C^inf strictly log-concave probability measure on R^2 with potential

   W(x, y) = (eps / 2)(x^2 + y^2) + x^p + y^p

   fails hereditary convexity for every invertible linear transformation S in GL_2(R). The same argument extends to all dimensions n >= 2 under hyperoctahedral B_n symmetry via W(x) = (eps / 2) |x|^2 + sum_{i=1}^n x_i^p, and holds even when the log-concave tilt is restricted to conditioned measures d eta = mu(K)^(-1) 1_K d mu on compact origin-symmetric C^inf_+ convex bodies K.

3. Verified witnesses (run via `verify_witnesses.py`):
   - Exact rational degenerate line limit (eps = 0, p = 6, m = 1/2, psi(x, y) = 2 y^2 - x y):
     LHS = 254 / 13, RHS = 3364 / 169, RHS - LHS = 62 / 169 > 0.
   - Exact rational degenerate line limit (eps = 0, p = 8, m = 1/2, psi(x, y) = 2 y^2 - x y):
     LHS = 5102 / 257, RHS = 1331716 / 66049, RHS - LHS = 20502 / 66049 > 0.
   - Smooth, full-support, strictly log-concave witness (W(x, y) = (1/200)(x^2 + y^2) + x^6 + y^6, Hess W >= (1/100) I_2, tilt Psi(x, y) = 5000 (y - x/2)^2 + (1/200)(x^2 + y^2), psi(x, y) = 2 y^2 - x y):
     RHS - LHS > +0.2579 > 0 (converged value +0.2579605970924689958... at dps = 50).

## Contextual Note on the (B)-Conjecture

In R^2, the logarithmic Brunn-Minkowski inequality and hence the (B)-conjecture hold for all even log-concave measures (Saroglou, Mathematika 62, 2016). In general dimensions n >= 3, on 23 September 2026 OpenAI released "The logarithmic Brunn-Minkowski conjecture" together with a Lean 4 formalization (`github.com/openai/math`, Family 091, also noted in arXiv:2611.08283v1), deriving the scalar-dilation (B)-conjecture for all even log-concave Radon measures via Saroglou's transfer theorem without addressing hereditary convexity or arXiv:2506.16941v1. Theorem 1 and Corollary 2 show that hereditary convexity is strictly stronger than log-BM, dimensional BM, and the (B)-conjecture, failing across all n >= 2 even modulo GL_n(R).

## Files

- `PROOF.md`: complete statement, analytic proof, exact rational and high-precision verification tables, literature review, and scope notes.
- `GATE.md`: independent audit summary covering verbatim definition matching, literature novelty through 30 December 2026, line-by-line proof verification, and 60-digit numerical cross-checks (verdict: PASS).
- `verify_witnesses.py`: self-contained Python 3 verification script using `fractions.Fraction` and `mpmath` (`dps = 50`).
- `CITATION.cff`: citation metadata.
- `.zenodo.json`: Zenodo metadata (`Apache-2.0`, `v1.0.0`, `upload_type: software`).
- `LICENSE`: Apache License 2.0.
- `SHA256SUMS.txt`: SHA-256 checksums for all files except `SHA256SUMS.txt`.

## Verification

Run the witness verification script (requires Python 3 and `mpmath`):

```sh
python3 verify_witnesses.py
```

Verify file checksums:

```sh
shasum -a 256 -c SHA256SUMS.txt
```

## License

Licensed under the Apache License, Version 2.0. See `LICENSE`.
