# Provenance

Author model family: Gemini (Google)
Referee model family: ChatGPT (OpenAI), Grok (xAI), Qwen (Alibaba)
Priority auditor model family: ChatGPT (OpenAI)

This file records how the paper was made. The numerical checks and figures can be reproduced from `code/`, and the formal verification from `lean/`.

## Timeline

| Date | Step |
|:--|:--|
| 30 December 2026 | Formulated and proved the sharp Airy supremum theorem for symmetric concave sign-changing Sturm-Liouville weights via N-corner closure, uniform core-mass compactness, negative-wing Wronskian reversal, vanishing tail moments, wall extension, and polygonal approximation, together with the step-weight necessity theorem. |
| 30 December 2026 | Formalized six core lemmas in Lean 4 (`lean/IndefiniteSLAiry/Core.lean`, statement file `lean/Challenge.lean`) verified with `leanchecker`, and ran 60-digit working-precision Python verification and boundary scans (`code/verify_airy_supremum.py`, `code/verify_boundary_scan.py`). |
| 30 December 2026 | Completed Round 1 through Round 6 cross-family ChatGPT (OpenAI) referee audits (`Mathematics accepted` in Round 5, `9.6/10` in Round 6), repaired Lemma 4 weak integration-by-parts signs, Figure 1 label placement, Lemma 5 scaling, `[Hua99]` theorem attribution, and notation/documentation details, and finalized version 1.0. |

## Not done

- No human referee has examined the proof.
- The numerical checks in `code/` cover finite parameter grids only and are not part of any proof.
- OpenAlex returned HTTP 429 rate-limit errors during the automated API check, while subscription MathSciNet and zbMATH Open were not queried directly (Google web search, arXiv, Crossref, Zenodo, GitHub, Hexagon, and the Lean Zulip archive were searched with no prior proof found).
- Independent local kernel replay on a workstation requires fetching `lean/.lake` (`results/lean_build.txt` records kernel verification from a remote build server).
- The Lean 4 project formalizes the chord envelope, non-sign-changing ratio bound, finite and unbounded Wronskian turning-point lemmas, tail-moment obstruction, and wall-extension positivity inequality; the Hilbert-space spectral compactness, variational perturbation, and Airy ODE identifications are proved analytically in `paper.md`.

## Authorship

- Idea and mathematical direction: Michaël Perreault.
- AI assistance: disclosed in the paper's `Use of AI` section using canonical product-family names.

## Unformalized-Prose Lemma Inventory

| Lemma / Result | Status (new or cited) | Why not in Lean/C99 | Checked by independent referee family |
|---|---|---|---|
| Lemma 1 (Even-odd parity ordering and `w(1) >= 0` spectral comparison) | new (uses cited [AM87]) | Hilbert-space `H_0^1` variational decomposition and Sturm-Picone comparison outside Lean | ChatGPT (OpenAI) |
| Lemma 2 (Fixed-weight attainment, core-mass compactness, and `B_* = 1` exclusion) | new | Half-line Sturm-Liouville compactness, `H^1_loc` weak compactness, and cubic/Barta integral bounds outside Lean | ChatGPT (OpenAI) |
| Lemma 3 (Wronskian ODE reversal and conditional `+,-,+` profile of `d`) | new (uses cited [OLBC10] for Airy tail decay) | Sturm-Liouville Wronskian differentiation and Airy tail asymptotics outside Lean | ChatGPT (OpenAI) |
| Lemma 4 (Variational squeeze on unbounded walls and interior corner elimination) | new | `H^1([0,B])` compactness, uniform exponential tail majorants, moving-knot `L^1_loc` continuity, and corner perturbations outside Lean | ChatGPT (OpenAI) |
| Lemma 5 (Wall extension, implicit-function monotonicity, and Airy identification) | new (uses cited [OLBC10] for Airy zeros) | Simple-eigenvalue perturbation, implicit function theorem, and Airy rescaling outside Lean | ChatGPT (OpenAI) |
| Theorem 1 completion (Polygonal interpolation, Radon-measure strictness, and quadratic limit 9) | new (uses cited [AM87], [OLBC10]) | Concave second-derivative Radon representation, uniform spectral continuity, and Hellmann-Feynman exhaustion outside Lean | ChatGPT (OpenAI) |
| Theorem 2 (Step-weight dispersion divergence and continuous ramp smoothing) | new | Explicit trigonometric/hyperbolic matching brackets and Rayleigh quotient diagonal smoothing outside Lean | ChatGPT (OpenAI) |

## Cross-Family Adversarial Priority Audit

- Auditor model family: ChatGPT (OpenAI)
- Adjacent works audited (proof bodies and intermediate estimates of main theorems checked beyond title/abstract keyword searches):
  - `[Hua99]` (`doi:10.1090/S0002-9939-99-05015-7`, Theorem 4.1 & Theorem 3.1): proves the sharp lower bound `lambda_2 / lambda_1 >= 4` for fixed-end strings with nonnegative concave mass densities (Theorem 4.1) and an upper bound for symmetric nonnegative single-well densities (Theorem 3.1), crediting Keller in Section 2 for eigenvalue differentiation; addresses only nonnegative definite weights rather than sign-changing concave weights.
  - `[HL96]` (`doi:10.1090/S0002-9939-96-03396-5`, Main Theorem) and `[AB89]` (`doi:10.1007/BF01219657`, Theorem 1.1): use modified Prufer phase functions to obtain optimal ratio bounds for definite nonnegative weights or potentials; their oscillation estimates fail when `w` turns negative near the endpoints.
  - `[AM87]` (J. Reine Angew. Math. 375/376, 1987, Theorem 2.1): proves high-eigenvalue two-sided asymptotics for indefinite Sturm-Liouville problems without sharp first-pair bounds under concavity.
  - `[BV96]` (`doi:10.1137/1038002`, Section 3) and `[HKWZ04]` (`doi:10.1090/S0002-9947-03-03028-9`, Section 4): classify eigencurves and left-definite boundary spaces for indefinite problems without optimizing `lambda_2^+ / lambda_1^+` over concave weights.
  - `[OLBC10]` (DLMF, Chapter 9, Sections 9.2 & 9.7): supplies standard Airy function definitions, negative zeros (`a_1`, `a_1'`), and positive-argument tail asymptotics.
- Coverage note: Searches completed on arXiv, Crossref, Zenodo, GitHub, Hexagon, the Lean Zulip archive, and Google web search; OpenAlex returned HTTP 429 rate-limit errors, and MathSciNet (subscription) / zbMATH Open were not queried directly.
- Verdict: CLEAR within the searched public sources and cited Sturm-Liouville literature (subject to the OpenAlex HTTP 429 and unqueried MathSciNet/zbMATH Open caveats noted above: no counterexample or prior proof of `(|a_1| / |a_1'|)^3 = 12.087474...` was found).
