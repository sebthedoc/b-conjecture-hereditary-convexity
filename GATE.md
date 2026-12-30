# Independent Audit Summary: The (B)-Conjecture and Hereditary Convexity

> Correction, 30 December 2026. Question 15 was answered earlier by others: Zhen Wang, "A smooth counterexample to hereditary convexity of even log-concave measures", Zenodo, doi:10.5281/zenodo.25739671, 29 December 2026, posted about 19 hours before our release. Further results here, for which the gate found no earlier source: the necessary condition through Ball's 1-body, the failure for every linear image, and the violation by conditioned measures on convex sets. That search (arXiv, Zenodo, DataCite, GitHub, web) did not cover MathSciNet, zbMATH, journal sites or citation databases.

Date: 2026-12-30
Targets:
- `PROOF.md`
- `verify_witnesses.py`
Sources checked: D. Cordero-Erausquin and A. Eskenazis (arXiv:2506.16941v1, June 2025, LaTeX source and compiled PDF); S. Armeniakos and J. Ulivelli (arXiv:2602.23350v2, March 2026); S. Armeniakos, A. V. Kolesnikov, and J. Ulivelli (arXiv:2611.08283v1, Nov 2026); D. Cordero-Erausquin, G. V. Livshyts, and L. Rotem (arXiv:2610.34289, Oct 2026); A. V. Kolesnikov and J. Ulivelli (arXiv:2610.21669v2, Oct 2026); A. Eskenazis, A. Giannopoulos, and N. Tziotziou (arXiv:2605.02747v2, May 2026); E. Putterman (arXiv:2608.08472v1, Aug 2026); Y. Liu, Q. Sun, and G. Xiong (arXiv:2610.10152v2, Oct 2026); OpenAI Family 091 (`github.com/openai/math`, 23 Sept 2026); C. Saroglou (arXiv:1409.4346v2; Mathematika 62, 2016); A. Marsiglietti (arXiv:1411.2538v1; Pacific J. Math. 277, 2015); D. Cordero-Erausquin and L. Rotem (arXiv:2111.05110v3; Ann. Probab. 51(3), 2023); K. Ball (Studia Math. 88(1), 1988); live arXiv API, Hexagon Math catalog, Zenodo API, GitHub, and Palomar Registry through 30 December 2026.
Verdict: PASS

## 1. Executive Summary

Every mathematical statement, verbatim definition match, analytic proof step, exact rational identity, and high-precision numerical inequality for Theorem 1, Corollary 2, and Section 4 of `PROOF.md` passes independent line-by-line proof audit and 60-digit `mpmath` / exact `fractions.Fraction` verification:

1. Exact verbatim definition match:
   - Direct inspection of arXiv:2506.16941v1 (Section 4.1, Definition 8, eq. (59), label `eq:x2`, p. 15) and arXiv:2602.23350v2 (eq. (4)) confirms that hereditary convexity requires the inequality to hold for every even probability measure nu log-concave with respect to mu and every even smooth function psi with L_mu psi in L_2(nu), with no radiality, 2-homogeneity, or GL_n(R) quotient restriction.
   - Question 15 of arXiv:2506.16941v1 (Section 7.1, p. 24, label `q:ce`, cited as Question 16 in arXiv:2602.23350v2 p. 3) asks verbatim: "Let mu be an even log-concave measure supported on R^n with C^2 smooth density. Is mu hereditarily convex?"
   - Theorem 1 and Corollary 2 refute this question in full generality, even modulo GL_n(R), and even when restricted to conditioned measures d eta = mu(K)^(-1) 1_K d mu on compact origin-symmetric C^inf_+ convex bodies K.

2. Literature novelty through 30 December 2026:
   - Independent sweeps across arXiv (confirming v1, v2, v1 remain the latest versions of arXiv:2506.16941, arXiv:2602.23350, and arXiv:2611.08283, and auditing citing 2026 preprints), Hexagon Math, Zenodo API, OpenAI's math repository (`github.com/openai/math`), and Palomar Registry found, in that audit, no prior disproof of Question 15 (this was wrong, see the correction above) and no prior proof of Ball's 1-body Euclidean-ball / ellipsoid obstruction to hereditary convexity.

3. Line-by-line proof and numerical audit:
   - Theorem 1 and Corollary 2 are complete and gap-free. Every step was verified from scratch: automatic global linear lower bound W(x) >= a_0 |x| - b_0 from evenness, convexity, and integrability; validity of the Gaussian tilt nu_alpha and positivity of E_{nu_alpha}[L_mu(|x|^2 / 2)]; uniform dominated convergence under x = t u + alpha^(-1/2) s; 1D integration by parts giving <u, g(u)> = 1; first-order perturbation around A_0 = I_n - u u^T yielding Phi'(0) = -<g(u), q>; differentiation of Z(u) under the integral sign; (-1)-homogeneity transfer of ||x||_{K_1(f)} = 2 / Z(x) under S in GL_n(R); and D_4-symmetry non-ellipsoid proof for W(x, y) = (eps/2)(x^2 + y^2) + x^p + y^p (even p >= 4, eps >= 0), extending to B_n symmetry in all dimensions n >= 2.
   - Exact rational arithmetic (`fractions.Fraction`, cross-checked against 60-dps 1D `mpmath.quad` to 10^(-40)) confirms LHS = 254/13, RHS = 3364/169, RHS - LHS = 62/169 > 0 for p = 6 and LHS = 5102/257, RHS = 1331716/66049, RHS - LHS = 20502/66049 > 0 for p = 8 at m = 1/2, psi(x, y) = 2 y^2 - x y.
   - Independent 60-dps tensor-product Gauss-Legendre quadrature confirms the smooth, full-support, uniformly strictly log-concave witness W(x, y) = (1/200)(x^2 + y^2) + x^6 + y^6, Psi(x, y) = 5000 (y - x/2)^2 + (1/200)(x^2 + y^2), psi(x, y) = 2 y^2 - x y: at 64x48 on [0, 3.0] x [-11, 11], LHS = 19.534480392403123577..., RHS = 19.792440989495487172..., RHS - LHS = +0.257960597092363595...; on converged 96x72 ([0, 3.5] x [-14, 14]) and 120x96 ([0, 4.0] x [-16, 16]) grids (agreeing to 2 x 10^(-20)), LHS = 19.5344803924031299302..., RHS = 19.7924409894955989260..., RHS - LHS = +0.2579605970924689958... > 0.
   - Independent 60-dps checks confirm the compact slab witness ({|y - x/2| <= 0.02, |x| <= 3.0}, RHS - LHS = +0.255781302061801 > 0), the compact C^inf_+ origin-symmetric ellipse witness ({(x / 50)^2 + ((y - x/2) / 0.005)^2 <= 1}, RHS - LHS = +0.261158786514765 > 0), the GL_2(R) grid minima (+0.04097837 for p = 4, +0.08092745 for p = 6, +0.11114460 for p = 8; limits 4/3, 6/5, 8/7), and the anisotropic Gaussian check (gap +0.1926884549695660).

## 2. Publication Hygiene Notes Addressed in This Package

1. Compiled numbering in arXiv:2506.16941v1: Because the LaTeX source numbers theorem-like environments with a single global counter, `def:curvature` compiles as Definition 8 with eq. (59) (`eq:x2`), and `q:ce` (p. 24) compiles as Question 15. `README.md` and `PROOF.md` cite Definition 8, eq. (59), and Question 15 (`q:ce`) of arXiv:2506.16941v1, noting that arXiv:2602.23350v2 cites `q:ce` as Question 16.
2. Status of the general (B)-conjecture in n >= 3: `README.md` and `PROOF.md` explicitly cite OpenAI's 23 September 2026 release ("The logarithmic Brunn-Minkowski conjecture", `github.com/openai/math`, Family 091, also noted in arXiv:2611.08283v1), which derives the scalar-dilation (B)-conjecture via Saroglou's transfer theorem without touching hereditary convexity.

## 3. Verdict

Verdict: PASS.
