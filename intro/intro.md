---
title: "Turning points and Airy tails: an introduction to sharp Dirichlet eigenvalue ratios for symmetric concave weights"
description: "A plain-language introduction to the paper: how a continuous even concave weight that is positive at the center forces the ratio of the first two positive Dirichlet eigenvalues below an Airy root cube near 12.0875, while non-concave steps can push the ratio to infinity."
author: "Michaël Perreault"
date: "2026-12-31"
format: "article"
mainfont: "Latin Modern Roman"
mainfontoptions: "SmallCapsFont=Latin Modern Roman Caps"
sansfont: "Latin Modern Sans"
monofont: "Latin Modern Mono"
greekfont: "cmunrm.otf"
greekfontoptions: "BoldFont=cmunbx.otf,ItalicFont=cmunti.otf,BoldItalicFont=cmunbi.otf"
toc: false
header_footer_policy: "all"
footer: "© 2026 Michaël Perreault · CC BY 4.0"
pageof: true
date_footer: "YYYY-MM-DD"
header-includes:
  - \usepackage{float}
  - \floatplacement{figure}{H}
header_title: "Turning points and Dirichlet Airy tails"
---

**Abstract.** A stretched string pinned at both ends vibrates in pure modes whose eigenvalues depend on the local mass density. When that weight is uniform and positive, the ratio of the second eigenvalue to the first is 4. If the weight is allowed to become negative near the ends (an indefinite Sturm-Liouville problem arising in stability and wave propagation), the negative wings can shift the fundamental even mode relative to the odd mode, allowing the ratio of the first two positive eigenvalues to climb above 4. What happens when a symmetric continuous weight is constrained to be concave and positive at the midpoint? Even though negative wings can raise the eigenvalue ratio, concavity prevents it from reaching the Airy root cube $(|a_1|/|a_1'|)^3 = 12.087474\dots$ (where $a_1$ and $a_1'$ are the first negative zeros of the Airy function $\mathrm{Ai}$ and its derivative $\mathrm{Ai}'$), a ceiling approached asymptotically by steep linear tents, whereas non-concave step weights can drive the ratio to infinity. This companion note accompanies the research paper that contains the complete proofs.

**Keywords.** Indefinite Sturm-Liouville problem; Dirichlet eigenvalue ratio; concave weight; Airy function; turning point.

*Version 1.0.1, 2026-12-31. DOI: [10.5281/zenodo.25822272](https://doi.org/10.5281/zenodo.25822272). This text is licensed under CC BY 4.0.*

# From positive strings to sign-changing weights {#sec.intro}

Think of a vibrating string stretched across the interval $[-1, 1]$ with pinned (Dirichlet) ends $u(-1) = u(1) = 0$. Its standing modes solve $-u'' = \lambda w(x) u$, where $w(x)$ measures the local weight. For a uniform string $w(x) \equiv 1$, the first two modes are $\cos(\pi x/2)$ and $\sin(\pi x)$, with eigenvalues $\lambda_1 = \pi^2/4$ and $\lambda_2 = \pi^2$, giving a ratio of exactly $\lambda_2/\lambda_1 = 4$. For any nonnegative concave weight with pinned ends, Min-Jei Huang [Hua99] showed that $4$ is actually a floor: $\lambda_2/\lambda_1 \ge 4$.

When $w(x)$ changes sign (positive near the center $x = 0$ and negative near the ends $\pm 1$), the equation switches character at the turning point where $w$ crosses zero [AM87]. Inside the positive core, solutions oscillate like sines and cosines; inside the negative wings ($w < 0$), $-u'' = \lambda w u$ flips sign to $u'' = \lambda |w| u$, so positive solutions are convex ($u'' > 0$) and negative solutions are concave ($u'' < 0$) rather than oscillating. For concave sign-changing weights such as steep linear tents, this shifts the balance between the fundamental even mode and first odd mode so that $\lambda_2^+(w)/\lambda_1^+(w) = \lambda_o(w)/\lambda_e(w)$ climbs above $4$, yet concavity still caps the ratio below $12.0875$.

# Why concavity caps the ratio at 12.0875 {#sec.cap}

If $w$ is merely required to be even and positive at $0$ without concavity, we can concentrate $w = 1$ on a tiny core $|x| < a$ and set $w = -\epsilon$ on the outer wings with $\epsilon = o(a)$. The even mode spreads across the interval with $\lambda_1^+$ of order $1/a$, whereas the odd mode must fit a half-wavelength inside $(-a, a)$ at cost $\lambda_2^+ > \pi^2/(4a^2)$, sending $\lambda_2^+/\lambda_1^+ \to \infty$ as $a \to 0^+$.

Concavity blocks that concentration. Whenever $w$ changes sign, rescaling the first zero of $w$ to $x = 1$ with $w(0) = 1$ forces $w(x) \ge 1 - x$ on $[0, 1]$ and $w(x) \le 1 - x$ on the negative wing $x \ge 1$. For a two-slope concave polygon $w_{a,r}(x) := 1 - rx - (1-r)(x-a)_+/(1-a)$ with corner $a \in (0, 1)$ and initial downward slope $r \in [0, 1]$, Figure 1 shows how normalized concave polygons sit beneath the linear ramp $1 - x$ on the negative wing while rising above it on the core, keeping their eigenvalue ratio strictly below the Airy limit $(|a_1|/|a_1'|)^3 \approx 12.0875$.

![Left: normalized concave weights with $w(0)=1$, $w(1)=0$ on $0 \le x \le 2$ (linear $1-x$, two-slope $w_{0.5,0.5}$, flat-top $w_{0.5,0}$, and quadratic $1-x^2$). Right: finite-difference ($M=320$ subdivisions) eigenvalue ratio $\lambda_o/\lambda_e$ on $0 \le x \le 6$ across $w_{a,r}$ as the initial slope $r$ increases from $0$ to $1$, staying strictly below the dashed Airy ceiling $12.0875$.](../figures/fig3_polygon_landscape.png){width=94%}

<!-- audio-description
Figure 1 has two panels. Left panel shows normalized concave weights w(x) passing through (0, 1) and (1, 0): linear 1 - x (solid blue), w_{0.5,0.5} (dash-dotted green), flat-top w_{0.5,0} (dashed orange), and quadratic 1 - x^2 reaching -3.0 at x = 2.0 (dotted black) over a blue-tinted positive core [0, 1]. Right panel shows eigenvalue ratios lambda_o/lambda_e versus initial slope r from 0 to 1 for a = 0.2 (solid blue), a = 0.5 (dash-dotted green), and a = 0.8 (dashed orange); all three curves increase monotonically toward the B = 6 value 12.0863 just below the dashed black Airy limit at 12.0875.
-->

To prove that $1 - x$ pushed to infinity is the universal ceiling, the paper replaces classical monotone phase comparison, which fails once $w$ becomes negative, with a Wronskian turning-point argument. Normalizing the half-interval eigenfunctions by $\int_0^B w u_e^2\,dx = \int_0^B w u_o^2\,dx = 1$, the Wronskian $W = u_e u_o' - u_e' u_o$ turns at $x = 1$ for any $N$-corner concave polygon and under the stationary zero-integral condition forces $d = u_e^2 - u_o^2$ to follow a $+,-,+$ sign pattern. Perturbing any movable corner or flat top demands that both the zeroth and first tail moments of $d$ (the integrals of $d(x)$ and $(x-a)d(x)$ over $[a, B]$) vanish past that corner, which is impossible for a $+,-,+$ profile. Only a pure straight line $w(x) = 1 - x$ on $[0, B]$ survives. If a finite wall were stationary, the endpoint derivatives would force the ratio to increase there; this contradiction excludes stationary finite walls, so the ratio increases monotonically toward its $B = \infty$ Airy limit, where the equation becomes the Airy differential equation $U''(z) = z U(z)$ and yields $\lambda_e = |a_1'|^3$, $\lambda_o = |a_1|^3$.

# Scope {#sec.scope}

The theorem proves strict inequality $\lambda_2^+(w)/\lambda_1^+(w) < (|a_1|/|a_1'|)^3$ for every continuous even concave weight on $[-1, 1]$ with $w(0) > 0$ under Dirichlet boundary conditions, together with asymptotic sharpness along linear tents and blowup for non-concave step weights (and sufficiently sharp continuous ramp smoothings). Asymmetric concave weights, non-Dirichlet boundary conditions, higher eigenvalue ratios, and higher-dimensional sign-changing weights lie outside the scope of this work.

# How the work is checked {#sec.check}

All proofs are given in full in the accompanying research paper. Six core structural lemmas of the argument (the concave chord bounds, the $B = 1$ arithmetic exclusion $\lambda_o/\lambda_e \le 8$, the finite and unbounded Wronskian turning-point theorems, the $+,-,+$ tail-moment obstruction, and the wall-extension positivity inequality) are formalized in Lean 4 (`lean/`, with verified library `lean/IndefiniteSLAiry/Core.lean` containing zero `sorry`, standard axioms only, independent kernel replay via `leanchecker`, and statement file `lean/Challenge.lean`). Python scripts in `code/` independently check 60-digit working-precision Airy roots (`mpmath.findroot`), Airy tent and step-weight dispersion roots (150-step bisection), finite-difference quadratic checks, two-parameter concave polygons, the Wronskian turning point, and boundary scans.

# Acknowledgements {#sec.ack .unnumbered}

We are grateful to Min-Jei Huang, whose variational analysis of eigenvalue ratios in *On the eigenvalue ratio for vibrating strings*, Proc. Amer. Math. Soc. **127**, led us to the indefinite concave supremum problem on which the paper is built.

# Use of AI {#sec.ai .unnumbered}

Gemini (Google), ChatGPT (OpenAI), Grok (xAI) and Qwen (Alibaba) were used in December 2026, under the author's direction, for drafting, figures and checks.

# Read the research paper {#sec.read .unnumbered}

*Sharp Airy Supremum for Dirichlet Eigenvalue Ratios of Symmetric Concave Sign-Changing Weights*, Michaël Perreault. Research paper, version 1.0, 2026-12-30 (in the same archive as this text). It contains the full statements, proofs, Lean 4 formalization, verification scripts, and figures.

# References {#sec.refs .unnumbered}

- **[AM87]** F. V. Atkinson, A. B. Mingarelli, *Asymptotics of the number of zeros and of the eigenvalues of general weighted Sturm-Liouville problems*, J. Reine Angew. Math. **375/376** (1987), 380-393.
- **[Hua99]** M.-J. Huang, *On the eigenvalue ratio for vibrating strings*, Proc. Amer. Math. Soc. **127** (1999), no. 6, 1805-1813, doi:10.1090/S0002-9939-99-05015-7.
