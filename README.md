# Sharp Airy Supremum for Dirichlet Eigenvalue Ratios of Symmetric Concave Sign-Changing Weights

Michaël Perreault, ORCID [0009-0003-0017-7658](https://orcid.org/0009-0003-0017-7658), Independent researcher.

Version 1.0.1, 2026-12-31. (DOI: [10.5281/zenodo.25822272](https://doi.org/10.5281/zenodo.25822272))

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25822272.svg)](https://doi.org/10.5281/zenodo.25822272)

For the one-dimensional indefinite Sturm-Liouville problem `-u'' = lambda w(x) u` on `[-1, 1]` with Dirichlet boundary conditions `u(+-1) = 0` and a continuous even concave weight `w` having `w(0) > 0`, this research paper proves that the ratio of the first two positive eigenvalues is strictly below `(|a_1|/|a_1'|)^3 = 12.087474040854...`, where `a_1` and `a_1'` are the first negative zeros of `\mathrm{Ai}` and `\mathrm{Ai}'`.

## Main results

- **Sharp concave Airy supremum (Theorem 1).** For every continuous even concave weight `w` on `[-1, 1]` with `w(0) > 0`, `lambda_2^+(w) / lambda_1^+(w) < (|a_1| / |a_1'|)^3 = 12.087474040854...`. The bound is strict on `[-1, 1]` and asymptotically sharp along steep linear tents `w_b(x) = 1 - b|x|` as `b -> infinity` (while quadratic weights `1 - b x^2` approach `9`).
- **Necessity of concavity (Theorem 2).** Without concavity, symmetric step weights `w = 1` on `|x| < a` and `-eps` on `a < |x| <= 1` with `eps = o(a)` drive `lambda_2^+(w) / lambda_1^+(w) -> infinity`.

Asymmetric concave weights, non-Dirichlet boundary conditions, higher eigenvalue ratios, and higher-dimensional sign-changing weights lie outside the scope of this research paper.

## Contents

| Path | What it is |
|:--|:--|
| `paper.md`, `indefinite-sturm-liouville-concave-airy-supremum.pdf` | the research paper |
| `intro/intro.md`, `intro/intro.pdf` | an introduction for non-specialists |
| `lean/` | Lean 4 project on Mathlib v4.36.0 (including `lean/Challenge.lean`) |
| `code/` | pure-Python verification, boundary-scan, and figure scripts |
| `figures/` | the three figures, as PDF and PNG |
| `results/` | archived check outputs, Lean build log, and file checksums |
| `PROVENANCE.md` | how the paper was made and what has not been done |

## Verification

```
pip install -r code/requirements.txt
make check      # numerical verification and boundary-scan scripts
make figures    # redraws all three figures
make pdf        # builds paper and intro PDFs via mdtexpdf
make lean       # needs elan; downloads the Mathlib cache
```

The Lean 4 verification project (`lean/`) builds cleanly (`lake build`, exit 0) with zero `sorry` and zero `native_decide` in `lean/IndefiniteSLAiry/Core.lean`, standard axioms `[propext, Classical.choice, Quot.sound]` across all six audited theorems in `lean/AxiomsCheck.lean` (matched against the six statement placeholders in `lean/Challenge.lean`), and independent kernel replay via `leanchecker` on `IndefiniteSLAiry.Core`. The Python scripts verify 60-digit working-precision Airy roots (`mpmath.findroot`), 150-step bisected Airy tent and step-weight dispersion roots, finite-difference quadratic limits, two-parameter concave polygons, Wronskian reversal, and boundary scans on finite grids and are not part of any proof.

## Cite as

Michaël Perreault, *Sharp Airy Supremum for Dirichlet Eigenvalue Ratios of Symmetric Concave Sign-Changing Weights*, research paper, version 1.0.1, 2026. See `CITATION.cff`.

## Licenses

The text and figures are licensed under CC BY 4.0 (`LICENSE-paper.md`). The accompanying code and Lean project are licensed under the MIT License (`LICENSE`).
