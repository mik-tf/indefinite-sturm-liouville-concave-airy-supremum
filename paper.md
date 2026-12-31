---
title: "Sharp Airy Supremum for Dirichlet Eigenvalue Ratios of Symmetric Concave Sign-Changing Weights"
description: "For the one-dimensional Dirichlet Sturm-Liouville problem with a continuous even concave weight positive at the origin, the ratio of the first two positive eigenvalues is strictly below the Airy root cube ratio and approaches it asymptotically along steep linear tents."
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
header_title: "Dirichlet Airy supremum for concave weights"
---

Michaël Perreault, ORCID 0009-0003-0017-7658, Independent researcher.

**Abstract.** Consider the one-dimensional indefinite Dirichlet Sturm-Liouville problem $-u'' = \lambda w(x) u$ on $[-1, 1]$ with $u(\pm 1) = 0$, where $w \in C([-1, 1])$ is even, concave, and satisfies $w(0) > 0$. Ordering the positive eigenvalues as $0 < \lambda_1^+(w) < \lambda_2^+(w) < \dots$, we prove the strict universal bound $\lambda_2^+(w) / \lambda_1^+(w) < (|a_1| / |a_1'|)^3 = 12.087474040854\dots$, where $a_1 < 0$ and $a_1' < 0$ denote the first negative zeros of the Airy function $\mathrm{Ai}$ and its derivative $\mathrm{Ai}'$. The bound is asymptotically sharp: steep linear tents $w_b(x) = 1 - b|x|$ drive $\lambda_2^+(w_b)/\lambda_1^+(w_b)$ to $(|a_1|/|a_1'|)^3$ as $b \to \infty$, whereas quadratic weights $1 - b x^2$ approach $9$. The proof normalizes the positive core to $[0, 1]$, closes the $N$-corner concave polygon cone with a wall $B \ge 1$, excludes $B = 1$ via $\lambda_2^+ / \lambda_1^+ \le 8 < 60/7$, uses negative-wing Wronskian reversal together with intercept stationarity to force a $+,-,+$ profile on $d = u_e^2 - u_o^2$ that contradicts the vanishing tail moments at every interior corner, and extends finite affine walls via $u_e'(B)^2/\lambda_e - u_o'(B)^2/\lambda_o > 0$ to the half-line Airy limit. Dropping concavity allows symmetric step weights to send $\lambda_2^+(w)/\lambda_1^+(w) \to \infty$.

**Keywords.** Indefinite Sturm-Liouville problem, Dirichlet eigenvalue ratio, concave weight, Airy zeros, Wronskian reversal, variational optimization.

**MSC 2020.** 34L15 (primary); 34B24, 34L40, 47E05 (secondary).

*Version 1.0.1, 2026-12-31. DOI: [10.5281/zenodo.25822272](https://doi.org/10.5281/zenodo.25822272). Research paper. The text is licensed under CC BY 4.0; the accompanying code is MIT-licensed.*

```{=latex}
\newtheorem{proposition}[theorem]{Proposition}
\theoremstyle{remark}
\newtheorem{remark}[theorem]{Remark}
```

# Introduction {#sec.intro}

## Problem and main results {#sec.problem}

Consider the regular Dirichlet Sturm-Liouville eigenvalue problem on $[-1, 1]$,
$$-u'' = \lambda w(x) u \quad \text{on } (-1, 1), \qquad u(-1) = u(1) = 0, \tag{1}$$
where the weight $w \in C([-1, 1])$ is even ($w(-x) = w(x)$), concave on $[-1, 1]$, and satisfies $w(0) > 0$. Although the Dirichlet energy form $\int_{-1}^1 (u')^2\,dx$ is positive definite, the indefinite weight $w$ creates both positive and negative spectral branches: when $w$ changes sign, the spectrum of (1) consists of two discrete sequences of simple eigenvalues accumulating at $+\infty$ and $-\infty$ [AM87]. Because $w(0) > 0$ and $w$ is continuous, $w$ is strictly positive on a neighborhood of $0$, so the positive branch always forms an infinite sequence
$$0 < \lambda_1^+(w) < \lambda_2^+(w) < \lambda_3^+(w) < \dots \to +\infty,$$
whether or not $w$ takes negative values near $\pm 1$.

For definite problems on $[-1, 1]$ with nonnegative concave weights or densities, classical comparison results keep $\lambda_2/\lambda_1$ near $4$: Min-Jei Huang [Hua99] proved via variational eigenvalue differentiation and linear-density comparison that $\lambda_2/\lambda_1 \ge 4$ for fixed Dirichlet strings with nonnegative concave mass densities, while Huang and Law [HL96] and Ashbaugh and Benguria [AB89] established optimal ratio bounds for regular Sturm-Liouville systems and Dirichlet Schrödinger operators with nonnegative potentials via modified Prüfer variables. Once $w$ is permitted to change sign, however, examples such as steep linear tents show that the negative wings can shift the ground-state balance and raise $\lambda_2^+(w)/\lambda_1^+(w)$ well above $4$. This paper determines the sharp supremum of $\lambda_2^+(w)/\lambda_1^+(w)$ across all continuous even concave weights with $w(0) > 0$, and shows that concavity is essential.

```{=latex}
\begin{theorem}[Sharp concave Airy supremum]\label{thm:main}
```

Let $w \in C([-1, 1])$ be even, concave on $[-1, 1]$, and satisfy $w(0) > 0$. Then the first two positive Dirichlet eigenvalues of (1) satisfy the strict universal bound
$$\frac{\lambda_2^+(w)}{\lambda_1^+(w)} < \left(\frac{|a_1|}{|a_1'|}\right)^3 = 12.0874740408540777\dots, \tag{2}$$
where $a_1 = -2.338107410459767\dots$ and $a_1' = -1.018792971647471\dots$ are the first negative zeros of the Airy function $\mathrm{Ai}$ and its derivative $\mathrm{Ai}'$. Moreover, the constant $(|a_1|/|a_1'|)^3$ is sharp: the linear tent family $w_b(x) = 1 - b|x|$ satisfies
$$\lim_{b \to \infty} \frac{\lambda_2^+(w_b)}{\lambda_1^+(w_b)} = \left(\frac{|a_1|}{|a_1'|}\right)^3,$$
whereas the smooth quadratic family $q_b(x) = 1 - b x^2$ satisfies $\lim_{b \to \infty} \lambda_2^+(q_b)/\lambda_1^+(q_b) = 9$.

```{=latex}
\end{theorem}
```

<!-- statement
id: thm.main
label: PROVED
-->

Equality never holds in (2) on $[-1, 1]$, because the extremal profile is a pure affine half-line ramp $1 - x$ pushed to infinity by rescaling the positive core $[0, 1/b]$ to unit length while sending the outer wall $b$ to $\infty$. Without concavity, even a symmetric piecewise-constant weight with a narrow positive core and a weakly negative outer wing violates (2) by an arbitrary factor.

```{=latex}
\begin{theorem}[Necessity of concavity]\label{thm:step}
```

For parameters $0 < a < 1$ and $\epsilon > 0$, define the symmetric step weight $w_{a,\epsilon}(x) = 1$ for $|x| < a$ and $w_{a,\epsilon}(x) = -\epsilon$ for $a \le |x| \le 1$. Whenever $\epsilon = o(a)$ as $a \to 0^+$, the first two positive Dirichlet eigenvalues of (1) satisfy $\lambda_1^+(w_{a,\epsilon}) \sim (a(1-a))^{-1}$ and $\lambda_2^+(w_{a,\epsilon}) > \pi^2/(4a^2)$, so
$$\lim_{a \to 0^+} \frac{\lambda_2^+(w_{a,\epsilon})}{\lambda_1^+(w_{a,\epsilon})} = +\infty.$$
Moreover, for every function $\epsilon = \epsilon(a) > 0$ satisfying $\epsilon = o(a)$ as $a \to 0^+$, there exists $\delta = \delta(a) \in (0, a)$ such that the symmetric continuous ramp smoothing $w_{a,\epsilon,\delta} \in C([-1, 1])$ equal to $w_{a,\epsilon}$ outside $(-a, -a + \delta) \cup (a - \delta, a)$ (linearly interpolating between $1$ and $-\epsilon$ on $(-a, -a+\delta)$ and $(a-\delta, a)$) preserves $\lim_{a \to 0^+} \lambda_2^+(w_{a,\epsilon,\delta})/\lambda_1^+(w_{a,\epsilon,\delta}) = +\infty$.

```{=latex}
\end{theorem}
```

<!-- statement
id: thm.step
label: PROVED
-->

Figure \ref{fig:supremum} contrasts the asymptotic approach of the concave linear tents $1 - b|x|$ toward the Airy supremum $(|a_1|/|a_1'|)^3$ (and of $1 - bx^2$ toward $9$) against the divergence in $1/a$ of the non-concave step weights.

![Left: eigenvalue ratio $\lambda_2^+/\lambda_1^+$ versus steepness $b$ for linear tents $w_b(x) = 1 - b|x|$ approaching $(|a_1|/|a_1'|)^3 = 12.0875\dots$ and quadratic weights $1 - bx^2$ approaching $9$ (with the $b=1$ non-sign-changing value $5.453 \le 8$ marked). Right: step-weight divergence versus $1/a$ for $\epsilon = a^2$ (Theorem \ref{thm:step}, $\epsilon = o(a)$), compared with the boundary scaling $\epsilon = a$ and the fixed-$\epsilon$ curve $\epsilon = 1$ approaching $9$.\label{fig:supremum}](figures/fig1_airy_supremum.png){width=94%}

<!-- audio-description
Figure 1 has two panels. Left panel: steepness parameter b from 0 to 8 on the horizontal axis against eigenvalue ratio lambda_2+/lambda_1+ from 3.5 to 13.8 on the vertical axis. A solid blue curve for the linear tent 1 - b|x| rises monotonically from 4.0 at b = 0, passes through a marked blue dot at b = 1 (with clean annotation b = 1: 5.453 <= 8 placed above-left in open whitespace), and flattens onto a black dashed horizontal line at the Airy supremum 12.0875. A dash-dotted orange curve for quadratic 1 - bx^2 rises from 4.0 and approaches a dotted gray horizontal line at the harmonic limit 9. Right panel: inverse core half-width 1/a from 2.5 to 57 on the horizontal axis against eigenvalue ratio from 0 to 145 on the vertical axis. Solid blue (epsilon = a^2) and dash-dotted green (epsilon = a) curves grow linearly past the dashed black Airy bound at 12.0875, reaching roughly 138 and 112 at 1/a = 55, whereas a dotted orange curve for fixed epsilon = 1 stays flat near 9.
-->

In particular, the right panel of Figure \ref{fig:supremum} shows both $\epsilon = a^2$ and the critical scaling $\epsilon = a$ exceeding the Airy ceiling at moderate $1/a$, whereas keeping $\epsilon = 1$ fixed suppresses divergence and returns the ratio to $9$.

## Prior art and proof architecture {#sec.prior}

Indefinite Sturm-Liouville problems have a substantial spectral literature. Atkinson and Mingarelli [AM87] established the two-sided high-eigenvalue Weyl asymptotics $\lambda_n^\pm \sim \pm n^2\pi^2 / (\int \sqrt{w_\pm})^2$, Binding and Volkmer [BV96] analyzed two-parameter eigencurves $(\lambda, \mu)$ for indefinite weights, and Haertzen, Kong, Wu, and Zettl [HKWZ04] classified boundary condition spaces for left-definite problems. For definite strings and Schrödinger operators, Huang and Law [HL96] and Ashbaugh and Benguria [AB89] developed modified Prüfer comparisons, while Min-Jei Huang [Hua99] proved $\lambda_2/\lambda_1 \ge 4$ for definite nonnegative concave densities (Theorem 4.1) and an upper bound for symmetric single-well densities (Theorem 3.1). None of these works establishes a sharp upper bound on $\lambda_2^+(w)/\lambda_1^+(w)$ for symmetric concave sign-changing weights or derives the Airy supremum (2).

Why does standard Prüfer-phase comparison break down here? Even inside the positive core $(0, 1)$, the ratio $u_o/u_e$ does not stay monotone once $w$ turns negative past $1$: the Wronskian $W = u_e u_o' - u_e' u_o$ vanishes at a point $c \in (0, 1)$ and reverses slope at the turning point $w(1) = 0$. The proof turns that reversal into a corner-elimination mechanism in five steps:

1. **Symmetry decomposition and core normalization (Section \ref{sec.norm}).** Splitting (1) into even (`ND`) and odd (`DD`) problems on $[0, 1]$ shows $\lambda_1^+(w) = \lambda_e(w) < \lambda_2^+(w) = \lambda_o(w)$. Non-sign-changing weights ($w(1) \ge 0$) satisfy $\lambda_o/\lambda_e \le 8$; all remaining weights rescale to $[0, B]$ ($B > 1$) with $w(0) = 1$, $w(1) = 0$, and $w \le 1$ on $[0, 1]$.
2. **Closed $N$-corner cone and analytical compactness (Section \ref{sec.compact}).** Restricting to concave piecewise-affine weights with at most $N$ corners and wall $B \in [1, \infty]$, uniform core-mass estimates yield attainment for each fixed weight and convergence of both eigenvalues along maximizing sequences, while an exact rational Hermite upper bound $\lambda_e(1-x) \le 7/6$ and an AM-GM Barta lower bound $\lambda_o(1-x) \ge 10$ give $\lambda_o/\lambda_e \ge 60/7 > 8$ on $[0, \infty)$, excluding $B = 1$ analytically.
3. **Wronskian reversal and corner elimination (Section \ref{sec.corners}).** Normalizing $u_e, u_o$ by $\int_0^B w u_e^2\,dx = \int_0^B w u_o^2\,dx = 1$, intercept variation at a maximizer on $[0, B]$ ($B > 1$) gives $\int_0^B d = 0$ for $d = u_e^2 - u_o^2$, and Wronskian reversal at $x = 1$ forces $d$ to exhibit a $+,-,+$ sign pattern. Varying the slope drop and position of any interior corner $a \in (0, B)$ gives $\int_a^B d = \int_a^B (x-a)d = 0$, which contradicts the $+,-,+$ profile and eliminates flat tops and every interior corner at once.
4. **Wall extension and Airy limit (Section \ref{sec.wall}).** For the remaining affine weight $w(x) = 1 - x$ on $[0, B]$, affine slope stationarity yields $\int_0^B d = \int_0^B x d = 0$, forcing $|u_e'(B)| \ge |u_o'(B)| > 0$. Hadamard wall extension gives $\partial_B \log(\lambda_o/\lambda_e) = u_e'(B)^2/\lambda_e - u_o'(B)^2/\lambda_o > 0$, contradicting any finite maximizer and pushing $B$ to $\infty$, where $\mathrm{Ai}(\lambda^{1/3}(x - 1))$ gives $\lambda_e = |a_1'|^3$ and $\lambda_o = |a_1|^3$.
5. **Polygonal approximation, strictness, and counterexample (Section \ref{sec.strict}).** Piecewise-linear interpolation transfers the bound to every continuous even concave $w$, applying the concave Radon-measure representation directly on a finite interval proves strict inequality $< (|a_1|/|a_1'|)^3$, and exact transcendental matching proves Theorem \ref{thm:step}.

We carry out these five steps in Sections \ref{sec.norm_cone} through \ref{sec.wall_strict}, beginning with the parity reduction and the elementary bound for non-sign-changing weights.

# Normalization and closure of the polygon cone {#sec.norm_cone}

## Even-odd reduction and non-sign-changing exclusion {#sec.norm}

Let $w \in C([-1, 1])$ be even, concave, and satisfy $w(0) > 0$. Define the quadratic forms on $H_0^1(-1, 1)$ by $\|u'\|_2^2 = \int_{-1}^1 (u')^2\,dx$ and $Q_w(u) = \int_{-1}^1 w u^2\,dx$. Because $H_0^1(-1, 1)$ embeds compactly into $L^2(-1, 1)$, the bounded symmetric bilinear form $Q_w$ defines a compact self-adjoint operator $T_w$ on $(H_0^1(-1, 1), \langle u', v'\rangle)$ via $\langle (T_w u)', v'\rangle = Q_w(u, v)$. Its positive eigenvalues $\mu_1 \ge \mu_2 \ge \dots > 0$ correspond to the positive eigenvalues $\lambda_k^+(w) = 1/\mu_k$ of (1). Since $w > 0$ on some $(-\delta, \delta)$, $Q_w$ is positive definite on $H_0^1(-\delta, \delta)$, so infinitely many positive eigenvalues exist.

Decomposing $H_0^1(-1, 1) = \mathcal{H}_{\mathrm{even}} \oplus \mathcal{H}_{\mathrm{odd}}$ orthogonally with respect to both $\langle u', v'\rangle$ and $Q_w$, restriction to $[0, 1]$ identifies $\mathcal{H}_{\mathrm{even}}$ with $H_{\mathrm{ND}}(0, 1) := \{u \in H^1(0, 1) : u(1) = 0\}$ and $\mathcal{H}_{\mathrm{odd}}$ with $H_0^1(0, 1)$ (`DD`). Denote by $\lambda_e(w) = 1/\mu_e(w)$ and $\lambda_o(w) = 1/\mu_o(w)$ the smallest positive eigenvalues on $[0, 1]$ for `ND` and `DD`, respectively.

```{=latex}
\begin{lemma}[Parity ordering and non-sign-changing exclusion]\label{lem:parity}
```

Let $w \in C([-1, 1])$ be even, concave, and satisfy $w(0) > 0$. Then:
1. The first two positive eigenvalues of (1) are $\lambda_1^+(w) = \lambda_e(w)$ and $\lambda_2^+(w) = \lambda_o(w)$, with positive half-interval eigenfunctions $u_e > 0$ on $[0, 1)$ and $u_o > 0$ on $(0, 1)$.
2. If $w(1) \ge 0$, then $w(0)(1 - x) \le w(x) \le w(0)$ on $[0, 1]$, $\lambda_e(w) \ge \pi^2 w(0)^{-1} / 4$, $\lambda_o(w) \le 2\pi^2 w(0)^{-1}$, and consequently $\lambda_2^+(w) / \lambda_1^+(w) \le 8 < (|a_1|/|a_1'|)^3$.

```{=latex}
\end{lemma}
```

<!-- statement
id: lem.parity
label: PROVED
-->

*Proof.* (1) For any maximizer $u \in H_0^1(-1, 1)$ of $Q_w(u)/\|u'\|_2^2$, replacing $u$ by $|u|$ leaves both integrals unchanged, so $|u|$ also solves (1) at $\lambda_1^+(w)$. An interior zero $x_0 \in (-1, 1)$ of $|u| \ge 0$ would force $|u|(x_0) = |u|'(x_0) = 0$, contradicting uniqueness of the linear initial value problem. Thus $\mu_1$ is simple and $u_1$ has one sign on $(-1, 1)$; by evenness of $w$, $u_1(-x)$ is also an eigenfunction, so $u_1$ is even and $\lambda_1^+(w) = \lambda_e(w)$. The same sign argument on $H_0^1(0, 1)$ shows $u_o > 0$ on $(0, 1)$ and simplicity of $\lambda_o(w)$.

Let $\lambda_e^{(2)}(w)$ be the second even positive eigenvalue on $[-1, 1]$, with even eigenfunction $v$. We claim $v$ changes sign on $(0, 1)$. Suppose for contradiction that $v > 0$ on $(0, 1)$. Then the Wronskian $W := u_e v' - u_e' v$ satisfies $W(0) = W(1) = 0$ (since $u_e'(0) = v'(0) = 0$ and $u_e(1) = v(1) = 0$) and $W' = -(\lambda_e^{(2)}(w) - \lambda_e(w)) w u_e v$. Because $w$ is concave with $w(0) > 0$, either $w \ge 0$ on $[0, 1]$ (giving $W' \le 0$ and $W' < 0$ near $0$, impossible since $W(0) = W(1) = 0$) or $w$ has a unique zero $x_0 \in (0, 1)$ with $w > 0$ on $[0, x_0)$ and $w < 0$ on $(x_0, 1]$. In the sign-changing case, $W$ strictly decreases on $[0, x_0]$ and strictly increases on $[x_0, 1]$, forcing $W < 0$ on $(0, 1)$, so $v/u_e$ is strictly decreasing on $(0, 1)$. Setting $c_0 := v(x_0)/u_e(x_0) > 0$, we obtain $w(x) u_e(x) (v(x) - c_0 u_e(x)) = w(x) u_e(x)^2 (v(x)/u_e(x) - c_0) > 0$ for every $x \in (0, 1) \setminus \{x_0\}$. Integrating over $[0, 1]$ using orthogonality $\int_0^1 w u_e v\,dx = 0$ and $\int_0^1 w u_e^2\,dx > 0$ yields $0 < \int_0^1 w u_e(v - c_0 u_e)\,dx = -c_0 \int_0^1 w u_e^2\,dx < 0$, a contradiction. Thus $v$ has a zero $y_0 \in (0, 1)$. Truncating $v$ by zero on $[0, y_0]$ produces $\tilde v \in H_0^1(0, 1) \setminus \{0\}$ satisfying
$$\int_0^1 (\tilde v')^2\,dx = \int_{y_0}^1 (v')^2\,dx = \lambda_e^{(2)}(w)\int_{y_0}^1 w v^2\,dx = \lambda_e^{(2)}(w)\int_0^1 w \tilde v^2\,dx.$$
Because $v'(y_0) \ne 0$, $\tilde v$ has a corner at $y_0$ and cannot be a $C^1$ eigenfunction of `DD` on $[0, 1]$. Hence $\mu_o(w) > 1/\lambda_e^{(2)}(w)$, giving $\lambda_e(w) < \lambda_o(w) < \lambda_e^{(2)}(w)$ and $\lambda_2^+(w) = \lambda_o(w)$.

(2) Suppose $w(1) \ge 0$. By evenness and concavity on $[-1, 1]$, $w(x) = \frac{1}{2}(w(x) + w(-x)) \le w(0)$, and on $[0, 1]$ concavity gives $w(x) \ge (1 - x)w(0) + x w(1) \ge w(0)(1 - x)$. Testing any $u \in H_{\mathrm{ND}}(0, 1)$ with $Q_w(u) > 0$ against $w \le w(0)$ gives $\lambda_e(w) \ge w(0)^{-1} \lambda_e(1) = \pi^2 / (4w(0))$. Testing $\varphi(x) = \sin(\pi x) \in H_0^1(0, 1)$ gives $\int_0^1 (\varphi')^2\,dx = \pi^2/2$ and $\int_0^1 w \varphi^2\,dx \ge w(0)\int_0^1 (1 - x)\sin^2(\pi x)\,dx = w(0)/4$, so $\lambda_o(w) \le 2\pi^2 / w(0)$. Dividing yields $\lambda_o(w)/\lambda_e(w) \le 8$. $\square$

When $w(1) < 0$, continuity and concavity with $w(0) > 0$ yield a unique zero $x_0 \in (0, 1)$ of $w$ on $[0, 1]$. Rescaling $y = x/x_0 \in [0, B]$ with $B := 1/x_0 > 1$ and $\tilde w(y) := w(x_0 y)/w(0)$ transforms $-u'' = \lambda w u$ into $-\tilde u'' = \tilde\lambda \tilde w \tilde u$ with $\tilde\lambda = x_0^2 w(0) \lambda$, leaving $\lambda_2^+/\lambda_1^+$ invariant. Writing $(x, w)$ again for the normalized weight on $[0, B]$, we have $B > 1$, $w(0) = 1$, $w(1) = 0$, $w \le 1$ on $[0, 1]$, and hence by concavity $1 - x \le w(x) \le 1$ on $[0, 1]$ and $w(x) \le 1 - x$ on $[1, B]$.

## Closed $N$-corner cone and analytical compactness {#sec.compact}

Fix $N \ge 1$. Define $\mathcal{P}_N$ to be the class of pairs $(B, w)$ where $B \in [1, \infty]$ and $w : [0, B) \to \mathbb{R}$ (continuous up to $B$ when $B < \infty$) is continuous, concave, piecewise affine with at most $N$ interior corners on $(0, B)$, and satisfies $w(0) = 1$, $w \le 1$ on $[0, 1)$, and $w(1) = 0$ when $B > 1$ (or $w \ge 1 - x$ on $[0, 1]$ when $B = 1$). When $B = \infty$, concavity and $w(x) \le 1 - x$ on $[1, \infty)$ force $w$ to be eventually affine with negative slope $-s_\infty \le -1$ for large $x$.

For $(B, w) \in \mathcal{P}_N$, let $\mathcal{H}_{\mathrm{DD}}(B)$ and $\mathcal{H}_{\mathrm{ND}}(B)$ denote the completions of $C_c^\infty((0, B))$ and $C_c^\infty([0, B))$ under $\|u\|_{\mathcal{H}}^2 := \int_0^B (u')^2\,dx + \int_0^B (1 + w_-) u^2\,dx$, where $w_+ = \max(w, 0)$ and $w_- = \max(-w, 0)$. For $B < \infty$ these coincide with $H_0^1(0, B)$ and $H_{\mathrm{ND}}(0, B)$; for $B = \infty$, $w_-(x) \ge x - 1$ for $x \ge 1$ ensures $u(x) \to 0$ as $x \to \infty$ and compact embedding into $L^2_{\mathrm{loc}}([0, \infty))$ on $[0, 1]$. Define
$$\mu_*(w) = \frac{1}{\lambda_*(w)} := \sup_{u \in \mathcal{H}_*(B) \setminus \{0\}} \frac{\int_0^B w u^2\,dx}{\int_0^B (u')^2\,dx}, \qquad * \in \{\mathrm{ND}, \mathrm{DD}\}.$$

```{=latex}
\begin{lemma}[Uniform core-mass bound, attainment, and compactness]\label{lem:compact}
```

For every $(B, w) \in \mathcal{P}_N$:
1. Every $u \in \mathcal{H}_{\mathrm{ND}}(B)$ with $\int_0^B (u')^2\,dx = 1$ and $\int_0^B w u^2\,dx \ge 0$ satisfies $\int_0^1 u^2\,dx \le 20$ and $\int_1^B w_- u^2\,dx \le 20$. Moreover, both $\mu_e(w)$ and $\mu_o(w)$ are attained by strictly positive eigenfunctions $u_e \in \mathcal{H}_{\mathrm{ND}}(B)$ and $u_o \in \mathcal{H}_{\mathrm{DD}}(B)$ satisfying $(2\pi^2)^{-1} \le \mu_o(w) < \mu_e(w) \le 20$.
2. Every maximizing sequence $(B_k, w_k) \in \mathcal{P}_N$ for $\lambda_o(w)/\lambda_e(w) = \mu_e(w)/\mu_o(w)$ admits a subsequence converging to some $(B_*, w_*) \in \mathcal{P}_N$ with $\mu_e(w_k) \to \mu_e(w_*)$ and $\mu_o(w_k) \to \mu_o(w_*)$. Moreover, $B_* > 1$ strictly.

```{=latex}
\end{lemma}
```

<!-- statement
id: lem.compact
label: PROVED
-->

*Proof.* (1) Testing $\varphi(x) = \sin(\pi x)\mathbf{1}_{[0, 1]}(x) \in \mathcal{H}_{\mathrm{DD}}(B)$ against $w \ge 1 - x$ on $[0, 1]$ gives $\mu_e(w) \ge \mu_o(w) \ge (2\pi^2)^{-1}$. Now let $u \in \mathcal{H}_{\mathrm{ND}}(B)$ satisfy $\int_0^B (u')^2\,dx = 1$ and $\int_0^B w u^2\,dx \ge 0$. Since $w_+ \le \mathbf{1}_{[0, 1]}$, we have
$$\int_1^B w_- u^2\,dx \le \int_0^1 w_+ u^2\,dx \le \int_0^1 u^2\,dx.$$
If $B < 5$, then $u(B) = 0$ gives $|u(x)| = |\int_x^B u'|\le \sqrt{5}$ for $x \in [0, 1]$, so $\int_0^1 u^2\,dx \le 5$. If $B \ge 5$, then $w_-(y) \ge y - 1 \ge 2$ on $[3, 5]$, so $\int_3^5 u^2\,dx \le \frac{1}{2}\int_3^5 w_- u^2\,dx \le \frac{1}{2}\int_0^1 u^2\,dx$. Hence there exists $y \in [3, 5]$ with $u(y)^2 \le \frac{1}{4}\int_0^1 u^2\,dx$. By Cauchy-Schwarz, for every $x \in [0, 1]$,
$$u(x)^2 \le 2 u(y)^2 + 2|x - y|\int_0^B (u')^2\,dx \le \frac{1}{2}\int_0^1 u^2\,dx + 10.$$
Integrating over $[0, 1]$ gives $\int_0^1 u^2\,dx \le \frac{1}{2}\int_0^1 u^2\,dx + 10$, whence $\int_0^1 u^2\,dx \le 20$ and $\int_1^B w_- u^2\,dx \le 20$.

To prove attainment for fixed $(B, w)$, let $\{v_j\} \subset \mathcal{H}_*(B)$ be a maximizing sequence for $\mu_*(w)$ with $\int_0^B (v_j')^2\,dx = 1$ and $\int_0^B w v_j^2\,dx > 0$. By the bounds above, $\int_0^1 v_j^2\,dx \le 20$ and $\int_1^B w_- v_j^2\,dx \le 20$; since $w_-(x) \ge x - 1 \ge 1$ on $[2, B)$, Cauchy-Schwarz on $[0, 2]$ bounds $\int_0^B (1 + w_-) v_j^2\,dx$ uniformly. Thus $\{v_j\}$ is bounded in $\mathcal{H}_*(B)$, so along a subsequence $v_j \rightharpoonup v$ weakly in $\mathcal{H}_*(B)$ and uniformly on $[0, 1]$ (preserving $v(0) = 0$ in the `DD` case). Fatou's lemma on $[1, B)$ gives $\int_1^B w_- v^2 \le \liminf \int_1^B w_- v_j^2$, and weak lower semicontinuity gives $\int_0^B (v')^2 \le 1$, so $\mu_*(w) \le \int_0^B w v^2 \le \mu_*(w) \int_0^B (v')^2 \le \mu_*(w)$. Hence $v$ attains $\mu_*(w)$, solves $-v'' = \lambda_* w v$, and replacing $v$ by $|v|$ with ODE uniqueness shows positivity and simplicity of $u_e$ and $u_o$. Because $u_o \in \mathcal{H}_{\mathrm{DD}}(B) \subset \mathcal{H}_{\mathrm{ND}}(B)$ has $u_o(0) = 0$ and $u_o'(0) > 0$, it cannot satisfy the `ND` boundary condition $u'(0) = 0$, giving strict inequality $\mu_o(w) < \mu_e(w)$.

(2) Pad each $w_k$ with redundant knots so it has ordered knots $0 = a_{k,0} \le a_{k,1} \le \dots \le a_{k,N} \le B_k$ and nonincreasing slopes $s_{k,0} \ge \dots \ge s_{k,N}$ (with $s_{k,j} \le 0$ since $w_k(0) = 1$, $w_k \le 1$ on $[0, 1)$, and $w_k$ is concave). Pass to a subsequence where $B_k \to B_\infty \in [1, \infty]$, $a_{k,j} \to a_j \in [0, \infty]$, and $s_{k,j} \to s_j \in [-\infty, 0]$. Set $B_* := \min(\{B_\infty\} \cup \{a_j : s_j = -\infty\})$. Because $w_k \ge 1 - x$ on $[0, 1]$, any knot with $a_j < 1$ has $s_{k,j} \ge -1/(1 - a_{k,j})$ bounded below, so $B_* \ge 1$. On $[0, B_*)$, $w_k$ converges locally uniformly to a concave piecewise-affine function $w_*$ with at most $N$ corners, $w_*(0) = 1$, and $w_*(1) = 0$ if $B_* > 1$ (if $B_* = 1$, set $w_*(1) := \lim_{x \uparrow 1} w_*(x) \in [0, 1]$).

Let $u_k \in \mathcal{H}_{\mathrm{ND}}(B_k)$ attain $\mu_e(w_k)$ with $\int_0^{B_k} (u_k')^2\,dx = 1$, extended by zero for $x \ge B_k$. By part (1), $\{u_k\}$ is bounded in $H^1_{\mathrm{loc}}([0, \infty))$, so after passing to a subsequence $u_k \rightharpoonup u_*$ weakly in $H^1_{\mathrm{loc}}([0, \infty))$ and locally uniformly on $[0, \infty)$. If $x > B_*$, then $u_k = 0$ on $[B_k, \infty)$ for all large $k$ whenever $B_* = B_\infty$; otherwise $B_* < B_\infty$ and a slope diverges to $-\infty$ at $B_*$, so $w_k^-(y) \to +\infty$ uniformly on every compact subset $[B_* + \delta, x] \subset (B_*, B_\infty)$, forcing $\int_{B_*+\delta}^x u_k^2\,dy \to 0$ by $\int_1^{B_k} w_k^- u_k^2 \le 20$. In both cases $u_* = 0$ on $[B_*, \infty)$, and Fatou's lemma gives $\int_1^{B_*} w_*^- u_*^2\,dx \le \liminf \int_1^{B_k} w_k^- u_k^2\,dx \le 20$ (so $\int_0^{B_*} (1 + w_*^-) u_*^2 < \infty$ via $w_*^- \ge x - 1$ on $[1, B_*)$). Thus $u_* \in \mathcal{H}_{\mathrm{ND}}(B_*)$ with $\int_0^{B_*} (u_*')^2\,dx \le 1$. By uniform convergence $u_k \to u_*$ on $[0, 1]$, pointwise convergence $w_k^+(x) \to w_*^+(x)$ on $[0, 1)$, and $0 \le w_k^+ \le 1$, dominated convergence gives $\int_0^1 w_k^+ u_k^2\,dx \to \int_0^1 w_*^+ u_*^2\,dx$, so $\limsup \mu_e(w_k) \le \mu_e(w_*)$. Conversely, testing any $\psi \in C_c^\infty([0, B_*))$ with $\int_0^{B_*} (\psi')^2\,dx = 1$ gives $\liminf \mu_e(w_k) \ge \int_0^{B_*} w_* \psi^2\,dx$, so density yields $\mu_e(w_k) \to \mu_e(w_*)$. The exact same argument with $C_c^\infty((0, B_*))$ gives $\mu_o(w_k) \to \mu_o(w_*)$.

Finally, to exclude $B_* = 1$ analytically, compare against the admissible pair $(\infty, w_{\mathrm{aff}}) \in \mathcal{P}_N$ given by $w_{\mathrm{aff}}(x) = 1 - x$. For the even mode, testing the compactly supported cubic $\varphi_e(x) = (1 - x/3)^2(1 + 2x/3)\mathbf{1}_{[0, 3]}(x) \in \mathcal{H}_{\mathrm{ND}}(\infty)$ yields $\int_0^3 (\varphi_e')^2\,dx = 2/5$ and $\int_0^3 (1 - x)\varphi_e^2\,dx = 12/35$, so $\lambda_e(w_{\mathrm{aff}}) \le 7/6$. For the odd mode, taking $\phi(x) = x \exp(-\frac{3}{2} x^{3/2})$ on $(0, \infty)$ gives $-\phi''(x)/\phi(x) = \frac{45}{8} x^{-1/2} - \frac{81}{16} x$, whence for every $x > 0$ three-term AM-GM yields
$$-\frac{\phi''(x)}{\phi(x)} - 10(1 - x) = \frac{45}{16} x^{-1/2} + \frac{45}{16} x^{-1/2} + \frac{79}{16} x - 10 \ge 3\left(\frac{45^2 \cdot 79}{16^3}\right)^{1/3} - 10 > 0,$$
because $27 \cdot 45^2 \cdot 79 = 4{,}319{,}325 > 4{,}096{,}000 = 10^3 \cdot 16^3$. Integrating by parts on $(0, \infty)$ via Barta's identity,
$$\int_0^\infty (u')^2\,dx - 10\int_0^\infty (1 - x)u^2\,dx = \int_0^\infty \phi^2\bigl((u/\phi)'\bigr)^2\,dx + \int_0^\infty \left(-\frac{\phi''}{\phi} - 10(1 - x)\right)u^2\,dx \ge 0$$
for every $u \in C_c^\infty((0, \infty))$, gives $\lambda_o(w_{\mathrm{aff}}) \ge 10$. Consequently $\lambda_o(w_{\mathrm{aff}})/\lambda_e(w_{\mathrm{aff}}) \ge 60/7 > 8$. By Lemma \ref{lem:parity}(2), any limit with $B_* = 1$ has ratio at most $8$, so $B_* > 1$ strictly. $\square$

# Wronskian reversal and corner elimination {#sec.elimination}

## Negative-wing Wronskian reversal {#sec.wronskian}

Let $w \in C([0, B])$ when $1 < B < \infty$, or $w \in C([0, \infty))$ with $w(x) = c_\infty - s_\infty x$ ($s_\infty > 0$) for large $x$ when $B = \infty$, be a normalized concave weight satisfying $w(0) = 1$, $w(1) = 0$, and $w \le 1$ on $[0, 1]$ (covering both every $(B, w) \in \mathcal{P}_N$ with $B > 1$ and arbitrary continuous normalized concave weights on finite $[0, B]$). Normalize the positive ground states $u_e, u_o$ of Lemma \ref{lem:compact}(1) so that
$$\int_0^B w(x) u_e(x)^2\,dx = \int_0^B w(x) u_o(x)^2\,dx = 1, \qquad \int_0^B (u_e')^2\,dx = \lambda_e, \qquad \int_0^B (u_o')^2\,dx = \lambda_o.$$
Set $d(x) := u_e(x)^2 - u_o(x)^2$, $W(x) := u_e(x) u_o'(x) - u_e'(x) u_o(x)$, and $R(x) := u_o(x)/u_e(x)$ on $[0, B)$.

```{=latex}
\begin{lemma}[Wronskian reversal and conditional $+,-,+$ profile]\label{lem:wronskian}
```

For any normalized concave weight $w$ as above with $1 < B \le \infty$:
1. The Wronskian satisfies $W(0) > 0$, $W'(x) < 0$ on $(0, 1)$, $W'(x) > 0$ on $(1, B)$, and $W(B) = 0$ (or $\lim_{x \to \infty} W(x) = 0$ when $B = \infty$, where moreover $R(x) \to 0$ as $x \to \infty$). Consequently, there exists a unique $c \in (0, 1)$ such that $W(c) = 0$, with $R = u_o/u_e$ strictly increasing on $(0, c)$ and strictly decreasing on $(c, B)$.
2. If in addition $\int_0^B d(x)\,dx = 0$, then $R(c) > 1$ and there exist $0 < p < c < q \le B$ such that $d(x) > 0$ on $[0, p)$, $d(x) < 0$ on $(p, q)$, and $d(x) > 0$ on $(q, B)$ (with $q < \infty$ when $B = \infty$).

```{=latex}
\end{lemma}
```

<!-- statement
id: lem.wronskian
label: PROVED
-->

*Proof.* (1) At $x = 0$, $u_e(0) > 0$, $u_e'(0) = 0$, $u_o(0) = 0$, and $u_o'(0) > 0$, so $W(0) = u_e(0) u_o'(0) > 0$. If $B < \infty$, $u_e(B) = u_o(B) = 0$ gives $W(B) = 0$; if $B = \infty$, $w(x) = c_\infty - s_\infty x$ for large $x$ ($s_\infty > 0$), so $u_e, u_o$ are constant multiples of $\mathrm{Ai}((\lambda_* s_\infty)^{1/3}(x - c_\infty/s_\infty))$ near infinity, giving $W(x) \to 0$, and the Airy tail asymptotic $\mathrm{Ai}(z) \sim \frac{1}{2\sqrt{\pi}} z^{-1/4} \exp(-\frac{2}{3} z^{3/2})$ [OLBC10, Section 9.7] with $\lambda_o > \lambda_e$ forces $R(x) \to 0$ as $x \to \infty$. Differentiating $W$ using $-u_*'' = \lambda_* w u_*$ gives
$$W'(x) = u_e(x) u_o''(x) - u_e''(x) u_o(x) = -(\lambda_o - \lambda_e) w(x) u_e(x) u_o(x).$$
Because $\lambda_o > \lambda_e$ and $u_e, u_o > 0$ on $(0, B)$, $W' < 0$ on $(0, 1)$ (where $w > 0$) and $W' > 0$ on $(1, B)$ (where $w < 0$). Since $R'(x) = W(x)/u_e(x)^2$ with $u_e(x)^2 > 0$, the existence of a unique $c \in (0, 1)$ with $W(c) = 0$ and the unimodal monotonicity of $R$ follow directly.

(2) Notice that $d(x) = u_e(x)^2 (1 - R(x)^2)$ has the same sign as $1 - R(x)$ on $[0, B)$, and $d(0) = u_e(0)^2 > 0$ since $R(0) = 0$. If $R(c) \le 1$, then $R(x) < 1$ on $[0, B) \setminus \{c\}$, so $d(x) > 0$ on $[0, B) \setminus \{c\}$, contradicting $\int_0^B d\,dx = 0$; hence $R(c) > 1$. Since $R$ strictly increases on $(0, c)$ and strictly decreases on $(c, B)$, $\{x \in (0, B) : R(x) > 1\} = (p, q)$ for unique $0 < p < c < q \le B$ (with $q < \infty$ when $B = \infty$ because $R(x) \to 0$ by part (1)), yielding the $+,-,+$ sign pattern of $d$. $\square$

To visualize this turning-point mechanism, we inspect the two-slope concave polygon family $w_{a,r}(x) := 1 - rx - (1-r)(x-a)_+/(1-a)$ for corner location $a$ between zero and one and initial slope parameter $r$ between zero and one. On a finite negative wing of length five, the representative non-maximizing polygon with midpoint corner and balanced initial slope exhibits Wronskian reversal directly at the turning point where the weight changes sign, yielding two interior sign switches in the eigenfunction difference profile even though its total integral remains slightly positive near $0.151$, as shown in Figure \ref{fig:wronskian}.

![Left: Wronskian $W(x) = u_e u_o' - u_e' u_o$ for the non-maximizing two-slope polygon $w_{0.5,0.5}$ on $0 \le x \le 5$ ($M = 500$ finite-difference subdivisions), crossing zero at $c \approx 0.69$ and attaining its minimum $-1.13$ at the turning point $x = 1$ where $w$ enters the negative wing. Right: resulting $+,-,+$ sign profile of $d(x) = u_e(x)^2 - u_o(x)^2$ across its two sign changes ($p \approx 0.36$, $q \approx 1.12$).\label{fig:wronskian}](figures/fig2_wronskian_profile.png){width=94%}

<!-- audio-description
Figure 2 has two panels plotting against coordinate x from 0 to 2.8 for the concave polygon w_{0.5,0.5}. Left panel: Wronskian W(x) from -2.25 to 8.6. A solid blue curve begins at W(0) = 7.79 with zero slope, crosses zero at c = 0.69 (marked with a black dot), reaches its global minimum -1.13 at the vertical dashed line x = 1 (marked with an orange square and arrow below the curve labeled turning point x = 1), and rises asymptotically to 0 across the orange-tinted negative wing x > 1. Right panel: d(x) = u_e(x)^2 - u_o(x)^2 from -1.48 to 2.75. A black curve starts at d(0) = 2.43 (blue-shaded + region), crosses zero at p = 0.36, dips to a minimum -1.33 (orange-shaded - region past the vertical dashed knot line at a = 0.5), crosses zero again at q = 1.12, and rises to a positive tail peak 0.28 around x = 1.44 (blue-shaded + region) before decaying to 0.
-->

This separation of $d$ into a positive core zone, an intermediate negative pocket, and a positive negative-wing tail creates the obstruction used in Section \ref{sec.corners} to rule out interior corners.

## Corner elimination via vanishing tail moments {#sec.corners}

We now justify first-order variation on $(B, w)$ (including $B = \infty$ and moving knots) and eliminate every interior corner.

```{=latex}
\begin{lemma}[Variational formula and corner elimination]\label{lem:corners}
```

Let $w$ ($1 < B \le \infty$) be any normalized concave weight as in Section \ref{sec.wronskian}.
1. For any measurable perturbation family $\{w_t\}_{|t| < t_0}$ such that $w_t - w = t h_t$ with $|h_t(x)| \le C(1 + x)$ on $[0, B)$ and $h_t \to h$ in $L^1_{\mathrm{loc}}([0, B))$ (and when $B = \infty$, $w_t \le c_0 - s_0 x$ for large $x$ with constants $c_0 \in \mathbb{R}, s_0 > 0$ independent of $t$), the eigenvalue ratio satisfies
$$\left.\frac{d}{dt}\right|_{t=0} \log\frac{\lambda_o(w_t)}{\lambda_e(w_t)} = \int_0^B h(x)\,d(x)\,dx.$$
2. If in addition $(B, w) \in \mathcal{P}_N$ ($B > 1$) maximizes $\lambda_o/\lambda_e$ over $\mathcal{P}_N$, then $\int_0^B d(x)\,dx = 0$, $d$ has the $+,-,+$ sign pattern of Lemma \ref{lem:wronskian}(2), and $w$ has no interior corner $a \in (0, B)$, forcing $w(x) = 1 - x$ on $[0, B)$.

```{=latex}
\end{lemma}
```

<!-- statement
id: lem.corners
label: PROVED
-->

*Proof.* (1) When $B < \infty$, $|h_t| \le C(1 + B)$ preserves positivity on a neighborhood of $0$ and gives uniform bounds $0 < c_- \le \lambda_*(w_t) \le c_+ < \infty$ for small $|t|$ by testing fixed functions in $C_c^\infty((0, 1))$ against $w_t$ and applying Lemma \ref{lem:compact}(1). When $B = \infty$, $w_{t,-}(x) \ge s_0 x - c_0$ for large $x$ and $w_t \le 1 + |t|C(1+x)$ on $[0, 1]$ similarly keep all $w_t$ in the same energy space $\mathcal{H}_*(\infty)$ with uniform bounds $0 < c_- \le \lambda_*(w_t) \le c_+ < \infty$ for small $|t|$ (from the core-mass estimate of Lemma \ref{lem:compact}(1) and testing in $C_c^\infty((0, 1))$). By the compactness argument of Lemma \ref{lem:compact}(1)-(2), the normalized eigenfunctions $u_*^{(t)} \in \mathcal{H}_*(B)$ satisfying $\int_0^B w_t (u_*^{(t)})^2\,dx = 1$ and $\int_0^B ((u_*^{(t)})')^2\,dx = \lambda_*(w_t)$ converge weakly in $\mathcal{H}_*(B)$ and uniformly on compact subsets of $[0, B)$ (and uniformly up to $B$ when $B < \infty$ because $\|u_*^{(t)}\|_{H^1(0, B)}$ is bounded and $u_*^{(t)}(B) = u_*(B) = 0$) to $u_*$ as $t \to 0$. In particular, for any compact $[0, K] \subset [0, B]$ ($B < \infty$) or $[0, K] \subset [0, \infty)$ ($B = \infty$), $\sup_{[0, K]} |u_*^{(t)}|$ is uniformly bounded for small $|t|$.

To obtain a uniform integrable tail majorant when $B = \infty$, choose $X \ge 1$ large enough that $-\lambda_*(w_t) w_t(x) \ge 1$ for almost every $x \ge X$ and all small $|t|$, and let $M_0 := \sup_{|t| < t_1} u_*^{(t)}(X) < \infty$. Setting $v(x) := (u_*^{(t)}(x) - M_0 e^{-(x - X)})_+ \in H^1(X, \infty)$, we have $v(X) = 0$ and $v(x) \to 0$ as $x \to \infty$. Testing the weak ODE $(u_*^{(t)})'' = (-\lambda_*(w_t) w_t) u_*^{(t)}$ against $v$ gives $\int_X^\infty (u_*^{(t)})' v'\,dx = -\int_X^\infty (-\lambda_*(w_t) w_t) u_*^{(t)} v\,dx \le -\int_X^\infty u_*^{(t)} v\,dx$, whereas $\int_X^\infty (M_0 e^{-(x-X)})' v'\,dx = -\int_X^\infty M_0 e^{-(x-X)} v\,dx$. Subtracting yields $\int_X^\infty (u_*^{(t)} - M_0 e^{-(x-X)})' v'\,dx \le -\int_X^\infty (u_*^{(t)} - M_0 e^{-(x-X)}) v\,dx$, i.e., $\int_X^\infty \bigl((v')^2 + v^2\bigr)\,dx \le 0$, so $v \equiv 0$ and $0 < u_*^{(t)}(x) \le M_0 e^{-(x - X)}$ for all $x \ge X$ and small $|t|$ (and likewise for $u_*$). Set
$$A_t := \frac{1}{\lambda_*(w)} \int_0^B h_t(x) u_*(x)^2\,dx, \qquad D_t := \frac{1}{\lambda_*(w_t)} \int_0^B h_t(x) \bigl(u_*^{(t)}(x)\bigr)^2\,dx.$$
Testing $u_*$ in the variational quotient for $\mu_*(w_t)$ and $u_*^{(t)}$ in that for $\mu_*(w)$ yields $t A_t \le \mu_*(w_t) - \mu_*(w) \le t D_t$, and therefore
$$A_t \le \frac{\mu_*(w_t) - \mu_*(w)}{t} \le D_t \quad (t > 0), \qquad D_t \le \frac{\mu_*(w_t) - \mu_*(w)}{t} \le A_t \quad (t < 0).$$
Given $\varepsilon > 0$, choose $R \in (1, B)$ close enough to $B$ that $\int_R^B C(1 + B) \bigl(\sup_{|t|<t_1,\, x \in [0, B]} (u_*^{(t)}(x))^2 + u_*(x)^2\bigr)\,dx < \varepsilon$ when $B < \infty$, or choose $R \ge X$ large enough that $\int_R^\infty C(1 + x) M_0^2 e^{-2(x-X)}\,dx < \varepsilon$ when $B = \infty$. In both cases $[0, R] \subset [0, B)$, so
$$\left|\int_0^R h_t (u_*^{(t)})^2\,dx - \int_0^R h u_*^2\,dx\right| \le \sup_{[0, R]} u_*^2 \int_0^R |h_t - h|\,dx + \sup_{[0, R]} \bigl|(u_*^{(t)})^2 - u_*^2\bigr| \int_0^R C(1 + x)\,dx \longrightarrow 0$$
because $h_t \to h$ in $L^1_{\mathrm{loc}}([0, B))$ and $u_*^{(t)} \to u_*$ uniformly on $[0, R]$. Combining $[0, R]$ with the uniform tail bound on $(R, B)$ (and doing the same for $A_t$) shows that both $A_t$ and $D_t$ converge to $\lambda_*(w)^{-1} \int_0^B h u_*^2\,dx$ as $t \to 0$. Both one-sided difference quotients squeeze to this limit; multiplying by $-\lambda_*(w) = -\mu_*(w)^{-1}$ gives $\left.\frac{d}{dt}\right|_{t=0} \log \lambda_*(w_t) = -\int_0^B h u_*^2\,dx$, and subtracting $*$ $= e$ from $*$ $= o$ yields the stated formula.

(2) For $|\varepsilon|$ small, $w_\varepsilon(x) := w(x) + \varepsilon$ remains concave on $[0, B)$ with at most $N$ corners, $w_\varepsilon(0) = 1 + \varepsilon > 0$, and its unique zero near $1$ stays below $B$ (since $B > 1$). Although amplitude scaling $w_\varepsilon \mapsto w_\varepsilon(0)^{-1} w_\varepsilon$ and horizontal scaling $x \mapsto x_0(\varepsilon) y$ map $[0, B)$ onto $[0, B/x_0(\varepsilon))$ rather than preserving $(0, 1)$, both rescalings preserve the eigenvalue ratio $\lambda_o/\lambda_e$, and the combined renormalization restores membership in $\mathcal{P}_N$. Maximality of $(B, w)$ in $\mathcal{P}_N$ and part (1) with $h \equiv 1$ therefore yield $\int_0^B d(x)\,dx = 0$. Lemma \ref{lem:wronskian}(2) then gives the $+,-,+$ sign pattern of $d$ with $0 < p < c < q \le B$.

Suppose $w$ has a genuine interior corner at $a \in (0, B)$, meaning its slope jumps by $-\Delta < 0$ at $a$. For $|\varepsilon|$ sufficiently small (smaller than $\Delta$ and smaller than the distance from $a$ to neighboring knots and to $\{0, B\}$), both of the two-sided unnormalized perturbations
$$w + \varepsilon (x - a)_+ \qquad \text{and} \qquad w - \Delta\bigl((x - (a + \varepsilon))_+ - (x - a)_+\bigr)$$
remain concave with at most $N$ corners, positive at $0$, and crossing zero strictly below $B$ (including when $w \equiv 1$ is flat on $[0, a]$, where shifting $a \mapsto a \pm \varepsilon$ and varying the downward slope drop $\Delta$ on $[a, B)$ keep $w'(0^+) = 0$ and concavity). Here the moving-knot difference quotient $h_\varepsilon(x) = -\Delta((x - (a+\varepsilon))_+ - (x - a)_+)/\varepsilon$ satisfies $|h_\varepsilon(x)| \le \Delta$ and converges in $L^1_{\mathrm{loc}}([0, B))$ to $\Delta \mathbf{1}_{(a, B)}$. Applying part (1) after renormalization gives
$$\int_a^B (x - a)\,d(x)\,dx = 0 \qquad \text{and} \qquad \int_a^B d(x)\,dx = 0.$$
Now consider the three cases for $a \in (0, B)$ relative to $0 < p < c < q \le B$: if $a \le p$, then $\int_0^a d > 0$ contradicts $\int_0^a d = \int_0^B d - \int_a^B d = 0$; if $q \le a$, then $d > 0$ on $(a, B)$ contradicts $\int_a^B d = 0$; and if $p < a < q$, then
$$\int_a^B (x - q) d(x)\,dx = \int_a^B (x - a) d(x)\,dx + (a - q)\int_a^B d(x)\,dx = 0,$$
whereas $(x - q) d(x) > 0$ on $(a, q) \cup (q, B)$ (nonempty since $a < q \le B$), a contradiction. Thus $w$ has no interior corner on $(0, B)$, forcing $w(x) = 1 - x$ on $[0, B)$. $\square$

# Wall extension, Airy limit, and concavity necessity {#sec.wall_strict}

## Wall extension to the Airy limit {#sec.wall}

By Lemmas \ref{lem:compact} and \ref{lem:corners}, for every $N \ge 1$ the supremum of $\lambda_o/\lambda_e$ over $\mathcal{P}_N$ is attained by $w(x) = 1 - x$ on $[0, B]$ for some $B \in (1, \infty]$. We now eliminate every finite $B < \infty$ and evaluate the $B = \infty$ limit.

```{=latex}
\begin{lemma}[Wall extension and Airy value]\label{lem:wall}
```

For $w(x) = 1 - x$ on $[0, B]$:
1. If $1 < B < \infty$ and $\lambda_o/\lambda_e$ is stationary under affine variations $1 - (1 + \varepsilon)x$ on $[0, B]$, then $\int_0^B x d = \int_0^B d = 0$, $0 < p < c < q < B$, and $0 < u_o'(B)^2 \le u_e'(B)^2$. Moreover, $\lambda_e(B)$ and $\lambda_o(B)$ are $C^1$ in $B \in (1, \infty)$ with
$$\frac{d}{dB}\log\frac{\lambda_o(B)}{\lambda_e(B)} = \frac{u_e'(B)^2}{\lambda_e(B)} - \frac{u_o'(B)^2}{\lambda_o(B)} > 0.$$
2. Consequently, $B = \infty$ is the unique maximizer in $\mathcal{P}_N$, with $\lambda_e(\infty) = |a_1'|^3$, $\lambda_o(\infty) = |a_1|^3$, and $\sup_{\mathcal{P}_N} \lambda_o/\lambda_e = (|a_1|/|a_1'|)^3$. Moreover, $\lambda_*(B) \downarrow \lambda_*(\infty)$ as $B \to \infty$ ($* \in \{e, o\}$).

```{=latex}
\end{lemma}
```

<!-- statement
id: lem.wall
label: PROVED
-->

*Proof.* (1) Suppose $1 < B < \infty$ is stationary for $\lambda_o/\lambda_e$ under affine variations $w_\varepsilon(x) = 1 - (1 + \varepsilon)x$. Setting $y = (1 + \varepsilon)x$ maps $w_\varepsilon$ on $[0, B]$ onto $1 - y$ on $[0, (1 + \varepsilon)B]$ while rescaling both eigenvalues identically, so $\lambda_o(w_\varepsilon)/\lambda_e(w_\varepsilon) = \lambda_o((1 + \varepsilon)B)/\lambda_e((1 + \varepsilon)B)$ for all $|\varepsilon|$ small, and differentiating at $\varepsilon = 0$ gives $\left.\partial_\varepsilon\right|_{\varepsilon=0} \log(\lambda_o(w_\varepsilon)/\lambda_e(w_\varepsilon)) = B \frac{d}{dB} \log(\lambda_o(B)/\lambda_e(B))$. By Lemma \ref{lem:corners}(1), stationarity gives $\int_0^B x d(x)\,dx = 0$. Because $\int_0^B (1 - x) d(x)\,dx = \int_0^B w u_e^2\,dx - \int_0^B w u_o^2\,dx = 0$ holds identically, adding the two yields $\int_0^B d(x)\,dx = 0$ without assuming global maximization. Lemma \ref{lem:wronskian}(2) then gives $0 < p < c < q \le B$. If $q = B$, then $d > 0$ on $(0, p)$ and $d < 0$ on $(p, B)$, whence $\int_0^B (x - p) d(x)\,dx < 0$, contradicting $\int_0^B x d - p\int_0^B d = 0$. Thus $q < B$, so $R(x) = u_o(x)/u_e(x) < 1$ on $(q, B)$. By L'Hôpital's rule at $x = B$ (since $u_e(B) = u_o(B) = 0$ and $u_e'(B), u_o'(B) \ne 0$ by ODE uniqueness), $|u_o'(B)/u_e'(B)| = \lim_{x \uparrow B} R(x) \le 1$, giving $0 < u_o'(B)^2 \le u_e'(B)^2$.

For smoothness in $B$, let $\psi_*(x; \lambda)$ solve $-\psi'' = \lambda(1 - x)\psi$ with initial data $\psi_e(0) = 1, \psi_e'(0) = 0$ or $\psi_o(0) = 0, \psi_o'(0) = 1$. Since $\psi_*(x; \lambda)$ is $C^\infty$ in $(x, \lambda)$, its Dirichlet eigenvalue $\lambda_*(B)$ solves $\psi_*(B; \lambda) = 0$. Setting $z := \partial_\lambda \psi_*$, differentiating the ODE in $\lambda$ gives $-z'' - \lambda(1 - x)z = (1 - x)\psi_*$ with $z(0) = z'(0) = 0$; integrating against $\psi_*$ on $[0, B]$ at $\lambda = \lambda_*(B)$ yields $\partial_\lambda \psi_*(B; \lambda_*(B))\,\psi_*'(B; \lambda_*(B)) = [-z'\psi_* + z\psi_*']_0^B = \int_0^B (1 - x)\psi_*^2\,dx = \lambda_*(B)^{-1}\int_0^B (\psi_*')^2\,dx > 0$. Hence $\partial_\lambda \psi_*(B; \lambda_*(B)) \ne 0$, and the implicit function theorem yields $C^1$ differentiability of $\lambda_*(B)$ and $u_*(x; B)$ in $B$. Differentiating $u_*(B; B) = 0$ gives $\dot u_*(B) = -u_*'(B)$, and integrating $(-\dot u_*'' - \lambda_* w \dot u_*) u_* = \dot\lambda_* w u_*^2$ by parts on $[0, B]$ using $-u_*'' = \lambda_* w u_*$ and $\int_0^B w u_*^2\,dx = 1$ yields
$$\dot\lambda_* = \dot\lambda_* \int_0^B w u_*^2\,dx = \bigl[-\dot u_*' u_* + \dot u_* u_*'\bigr]_0^B = \dot u_*(B) u_*'(B) = -u_*'(B)^2 < 0.$$
Subtracting gives $\frac{d}{dB}\log(\lambda_o(B)/\lambda_e(B)) = u_e'(B)^2/\lambda_e(B) - u_o'(B)^2/\lambda_o(B) > 0$ at every stationary point $B \in (1, \infty)$ since $0 < \lambda_e < \lambda_o$ and $0 < u_o'(B)^2 \le u_e'(B)^2$. Therefore $\lambda_o(B)/\lambda_e(B)$ has no stationary point in $(1, \infty)$. Moreover, since $B \mapsto \lambda_o(B)/\lambda_e(B)$ is $C^1$ on $(1, \infty)$, bounded above by $8$ as $B \downarrow 1$ (Lemma \ref{lem:parity}(2) and Lemma \ref{lem:compact}(2)), and converges to $(|a_1|/|a_1'|)^3 > 12$ as $B \to \infty$ (proved in part (2) independently of part (1)), intermediate values and the absence of stationary points imply $\frac{d}{dB}\log(\lambda_o(B)/\lambda_e(B)) > 0$ on all of $(1, \infty)$, excluding every finite maximizer $B \in (1, \infty)$.

(2) At $B = \infty$ with $w(x) = 1 - x$, substituting $z = \lambda^{1/3}(x - 1)$ transforms $-u'' = \lambda(1 - x)u$ into the Airy equation $U''(z) = z U(z)$ on $[-\lambda^{1/3}, \infty)$. Since $u \in \mathcal{H}_*(\infty)$ decays at $+\infty$, $U(z)$ is a nonzero multiple of $\mathrm{Ai}(z)$ [OLBC10, Section 9.2]. The condition $u'(0) = 0$ requires $\mathrm{Ai}'(-\lambda_e^{1/3}) = 0$, whose smallest positive root is $\lambda_e(\infty) = |a_1'|^3$; the condition $u(0) = 0$ requires $\mathrm{Ai}(-\lambda_o^{1/3}) = 0$, whose smallest positive root is $\lambda_o(\infty) = |a_1|^3$. Finally, extending functions by zero embeds $\mathcal{H}_*(B)$ monotonically into $\mathcal{H}_*(\infty)$ as $B$ increases, so $\mu_*(B)$ increases monotonically to $\mu_*(\infty)$ by density of $C_c^\infty$ in $\mathcal{H}_*(\infty)$; hence $\lambda_*(B) \downarrow \lambda_*(\infty)$ as $B \to \infty$, giving $\lim_{B \to \infty} \lambda_o(B)/\lambda_e(B) = (|a_1|/|a_1'|)^3$, and by part (1) this value equals $\sup_{\mathcal{P}_N} \lambda_o/\lambda_e$ for all $N \ge 1$. $\square$

Figure \ref{fig:landscape} illustrates the normalized concave weights and the monotonic rise of $\lambda_o/\lambda_e$ on $[0, 6]$ across the two-parameter polygon family $w_{a,r}(x) = 1 - rx - (1-r)(x-a)_+/(1-a)$ as the interior slope drop $(1 - r)/(1 - a)$ tends to zero.

![Left: normalized concave weights on $0 \le x \le 2$ with $w(0)=1$, $w(1)=0$, including the affine ramp $1 - x$ ($r=1$), two-slope $w_{0.5,0.5}$, flat-top $w_{0.5,0}$, and quadratic $1 - x^2$. Right: finite-difference ($M=320$ subdivisions) eigenvalue ratio $\lambda_o/\lambda_e$ on $0 \le x \le 6$ across $w_{a,r}$ versus initial slope $0 \le r \le 1$ for $a \in \{0.2, 0.5, 0.8\}$, rising monotonically to the $B=6$ value $12.0863 < 12.0875$ as $r \uparrow 1$.\label{fig:landscape}](figures/fig3_polygon_landscape.png){width=94%}

<!-- audio-description
Figure 3 has two panels. Left panel: normalized weight w(x) from -3.10 to 1.32 against coordinate x from 0 to 2.0, with a blue-shaded positive core on [0, 1] and a black dot at (1, 0). Four curves pass through (0, 1) and (1, 0): solid blue linear 1 - x (r = 1), dash-dotted green w_{0.5,0.5}(x), dashed orange flat top w_{0.5,0}(x), and dotted black quadratic 1 - x^2 reaching -3.0 at x = 2.0. Right panel: initial downward slope r from 0 to 1 on the horizontal axis against eigenvalue ratio lambda_o/lambda_e from 5.5 to 13.3 on the vertical axis. Three rising curves for a = 0.2 (solid blue), a = 0.5 (dash-dotted green), and a = 0.8 (dashed orange) increase monotonically toward the B = 6 value 12.0863 just below the horizontal dashed black Airy limit at 12.0875.
-->

In all three families, decreasing the interior corner drop pulls the eigenvalue ratio smoothly upward toward the finite-wall linear-ramp bound just below the Airy asymptote.

## Completion of Theorems 1 and 2 {#sec.strict}

*Proof of Theorem \ref{thm:main}.* Let $w \in C([-1, 1])$ be even, concave, and satisfy $w(0) > 0$. If $w(1) \ge 0$, Lemma \ref{lem:parity}(2) gives $\lambda_2^+(w)/\lambda_1^+(w) \le 8 < (|a_1|/|a_1'|)^3$. Suppose now that $w(1) < 0$, and rescale as in Section \ref{sec.norm} to $w \in C([0, B])$ with $1 < B < \infty$, $w(0) = 1$, $w(1) = 0$, and $w \le 1$ on $[0, 1]$. For each integer $N \ge 2$, partition $[0, B]$ by the uniform grid of mesh $B/N$ together with $x = 1$, and let $w_N$ be the continuous piecewise-linear interpolant of $w$ on this partition. By concavity of $w$, $w_N$ is concave with at most $N + 1$ corners, $w_N(0) = 1$, $w_N(1) = 0$, and $w_N \le w \le 1$ on $[0, 1]$, so $(B, w_N) \in \mathcal{P}_{N+1}$. By Lemma \ref{lem:wall}, $\lambda_o(w_N)/\lambda_e(w_N) \le (|a_1|/|a_1'|)^3$. Since $w_N \to w$ uniformly on $[0, B]$ as $N \to \infty$ and $\mu_e, \mu_o$ are continuous under $L^\infty([0, B])$ convergence (by compactness of $H^1(0, B) \hookrightarrow L^2(0, B)$), passing to the limit yields $\lambda_2^+(w)/\lambda_1^+(w) \le (|a_1|/|a_1'|)^3$.

To prove strict inequality on $[-1, 1]$, suppose for contradiction that some continuous normalized concave weight $w \in C([0, B])$ with $1 < B < \infty$ attained $\lambda_o(w)/\lambda_e(w) = (|a_1|/|a_1'|)^3$. Because $(|a_1|/|a_1'|)^3$ is the global upper bound over all continuous normalized concave weights on finite intervals, $w$ is a global maximizer. Writing the concave representation of $w$ on $[0, B]$ in terms of $s_0 := -w'(0^+) \ge 0$ and the nonnegative curvature Radon measure $\nu := -w''$ on $(0, B)$,
$$w(x) = 1 - s_0 x - \int_{(0, B)} (x - t)_+\,d\nu(t), \qquad x \in [0, B],$$
note that $w \pm \varepsilon$ and $w - \varepsilon x$ remain concave (with nonpositive right derivative at $0$) for small $\varepsilon > 0$. By the same first-variation formula as Lemma \ref{lem:corners}(1) on $[0, B]$, optimality of $w$ forces $\int_0^B d(x)\,dx = 0$ and $F(0) := \int_0^B x\,d(x)\,dx \ge 0$. Likewise, for every $t \in (0, B)$ and $\varepsilon > 0$, $w(x) - \varepsilon (x - t)_+$ remains concave, so optimality gives
$$F(t) := \int_t^B (x - t)\,d(x)\,dx \ge 0 \qquad \text{for all } t \in [0, B].$$
Since $\int_0^B w(x)\,d(x)\,dx = \int_0^B w u_e^2\,dx - \int_0^B w u_o^2\,dx = 0$, applying Fubini's theorem (justified because $\int_{(0, B)}\int_0^B (x - t)_+ |d(x)|\,dx\,d\nu(t) \le \|d\|_1 \int_{(0, B)} (B - t)\,d\nu(t) = \|d\|_1 (1 - s_0 B - w(B)) < \infty$) yields
$$0 = \int_0^B w(x)\,d(x)\,dx = \int_0^B d(x)\,dx - s_0 F(0) - \int_{(0, B)} F(t)\,d\nu(t) = -s_0 F(0) - \int_{(0, B)} F(t)\,d\nu(t).$$
Because $s_0 \ge 0$, $F(0) \ge 0$, $F \ge 0$, and $\nu \ge 0$, we must have $F(t) = 0$ for $\nu$-almost every $t \in (0, B)$. Yet $\int_0^B d = 0$ and Lemma \ref{lem:wronskian} give $0 < p < c < q \le B$ with $d = F''$ strictly positive on $(0, p)$, strictly negative on $(p, q)$, and strictly positive on $(q, B)$ when $q < B$. Since $F(0) \ge 0$ and $F'(0) = -\int_0^B d = 0$, strict convexity on $(0, p)$ yields $F(t) > 0$ on $(0, p]$; since $F(B) = F'(B) = 0$, either $q < B$ (where strict convexity on $(q, B)$ yields $F > 0$ on $[q, B)$ and strict concavity on $(p, q)$ yields $F > 0$ on $(p, q)$) or $q = B$ (where strict concavity on $(p, B)$ with $F(p) > 0$ and $F(B) = 0$ yields $F > 0$ on $(p, B)$). Hence $F(t) > 0$ on all of $(0, B)$, forcing $\nu = 0$. Therefore $w(x) = 1 - x$ on $[0, B]$ ($1 < B < \infty$), contradicting Lemma \ref{lem:wall}(1) since wall extension strictly increases $\lambda_o/\lambda_e$. Thus (2) holds strictly for every $w$ on $[-1, 1]$.

Sharpness along $w_b(x) = 1 - b|x|$ follows immediately: for $b > 1$, rescaling $y = b x$ maps $w_b$ on $[-1, 1]$ to $1 - y$ on $[0, b]$ with $\lambda_*(b)$ converging to $|a_1'|^3$ and $|a_1|^3$ by Lemma \ref{lem:wall}(2). For $q_b(x) = 1 - b x^2$ ($b > 0$), setting $y = \sqrt{b}\,x$ and $\Lambda = \lambda/b$ transforms $-u'' = \lambda(1 - bx^2)u$ on $(-1, 1)$ into
$$-U'' + \Lambda y^2 U = \Lambda U \quad \text{on } (-\sqrt{b}, \sqrt{b}), \qquad U(\pm \sqrt{b}) = 0.$$
For fixed $\Lambda > 0$, let $\theta_n(\Lambda, b)$ ($n \in \{0, 1\}$) denote the $(n+1)$-st Dirichlet eigenvalue of $-\partial_y^2 + \Lambda y^2$ on $(-\sqrt{b}, \sqrt{b})$. By Dirichlet domain monotonicity, $\theta_n(\Lambda, b)$ decreases strictly in $b$ toward the full-line harmonic oscillator eigenvalue $\theta_n(\Lambda, \infty) = (2n+1)\sqrt{\Lambda}$ (checked by compactly supported smooth truncations of the first two Hermite eigenfunctions). Moreover, on unit-$L^2$-normalized eigenfunctions $U$ of $-\partial_y^2 + \Lambda y^2$ on $(-\sqrt{b}, \sqrt{b})$, Hellmann-Feynman differentiation gives $\partial_\Lambda(\theta_n(\Lambda, b)/\Lambda) = \Lambda^{-2}(\Lambda \int y^2 U^2 - \theta_n) = -\Lambda^{-2}\int (U')^2 < 0$, with $\theta_n(\Lambda, b)/\Lambda \to +\infty$ as $\Lambda \to 0^+$ (since $\theta_n(\Lambda, b) \ge \theta_n(0, b) > 0$) and $\theta_n(\Lambda, b)/\Lambda \to 0$ as $\Lambda \to \infty$ (checked by testing on the two-dimensional span of disjointly supported smooth trial functions $\chi_k(\Lambda^{1/4} y)$ ($k = 1, 2$) inside $(-\sqrt{b}, \sqrt{b})$ for large $\Lambda$, which gives $\theta_0(\Lambda, b) \le \theta_1(\Lambda, b) = O(\sqrt{\Lambda})$). Thus $\theta_n(\Lambda, b) = \Lambda$ has a unique solution $\Lambda_n(b) > (2n+1)^2$, which decreases monotonically to $(2n+1)^2$ as $b \to \infty$. Since $n = 0$ is even and $n = 1$ is odd, $\Lambda_0(\infty) = 1$, $\Lambda_1(\infty) = 9$, and $\lambda_2^+(q_b)/\lambda_1^+(q_b) = \Lambda_1(b)/\Lambda_0(b) \to 9$. $\square$

*Proof of Theorem \ref{thm:step}.* For the piecewise-constant weight $w_{a,\epsilon}$ ($0 < a < 1$, $\epsilon > 0$), write $k = \sqrt{\lambda}$ and $\kappa = \sqrt{\lambda\epsilon}$. On $[0, a]$, the even and odd positive solutions are $\cos(kx)$ and $\sin(kx)$; on $[a, 1]$ with $u(1) = 0$, the solution is proportional to $\sinh(\kappa(1 - x))$. Matching $u'(a)/u(a)$ across $x = a$ gives the exact dispersion equations
$$\tan(ka) = \sqrt{\epsilon}\coth\bigl(\kappa(1-a)\bigr) \quad (\text{even}), \qquad \cot(ka) = -\sqrt{\epsilon}\coth\bigl(\kappa(1-a)\bigr) \quad (\text{odd}).$$
For the odd ground state, the first positive root satisfies $\cot(k_o a) < 0$ with $k_o a \in (\pi/2, \pi)$, so $k_o \in (\pi/(2a), \pi/a)$ and $\lambda_2^+(w_{a,\epsilon}) = k_o^2 > \pi^2/(4a^2)$. For the even ground state, define
$$g_a(k) := \frac{\tan(ka)}{\sqrt{\epsilon}\coth(\kappa(1-a))} \qquad \text{for } k \in \bigl(0, \pi/(2a)\bigr),$$
which is strictly increasing in $k$ on $(0, \pi/(2a))$ (since $\tan(ka)$ increases strictly and $\coth(\kappa(1-a))$ decreases strictly) and maps $(0, \pi/(2a))$ onto $(0, \infty)$. Fix $\delta \in (0, 1/2)$ and set $k_\pm := \sqrt{(1 \pm \delta)/(a(1 - a))}$. When $\epsilon = o(a)$ as $a \to 0^+$, we have $k_\pm a = O(\sqrt{a}) \to 0$ and $\kappa_\pm(1 - a) = \sqrt{(1\pm\delta)(1-a)\epsilon/a} \to 0$. Using $\tan(z) = z(1 + O(z^2))$ and $\coth(z) = z^{-1}(1 + O(z^2))$ as $z \to 0^+$,
$$g_a(k_\pm) = \frac{k_\pm a\bigl(1 + O(k_\pm^2 a^2)\bigr)}{\sqrt{\epsilon}\,\bigl(\kappa_\pm(1-a)\bigr)^{-1}\bigl(1 + O(\kappa_\pm^2 (1-a)^2)\bigr)} = \frac{k_\pm^2 a(1 - a)\bigl(1 + O(a)\bigr)}{1 + O(\epsilon/a)} \longrightarrow 1 \pm \delta.$$
Hence for all sufficiently small $a$, $g_a(k_-) < 1 < g_a(k_+)$, bracketing the unique root in $(0, \pi/(2a))$ within $[k_-, k_+]$. Because $\delta \in (0, 1/2)$ is arbitrary, $\lambda_1^+(w_{a,\epsilon}) \sim (a(1-a))^{-1}$, and therefore
$$\frac{\lambda_2^+(w_{a,\epsilon})}{\lambda_1^+(w_{a,\epsilon})} > \frac{\pi^2}{4a^2} \cdot a(1 - a)\bigl(1 + o(1)\bigr) \longrightarrow +\infty \qquad \text{as } a \to 0^+.$$
Finally, for any function $\epsilon = \epsilon(a) > 0$ with $\epsilon = o(a)$ and each fixed $a \in (0, 1)$, let $w_{a,\epsilon,\delta} \in C([-1, 1])$ be the symmetric continuous weight equal to $1$ on $|x| \le a - \delta$, affine on $[a - \delta, a]$ and $[-a, -a + \delta]$, and $-\epsilon$ on $a \le |x| \le 1$. As $\delta \to 0^+$ at fixed $(a, \epsilon)$, $w_{a,\epsilon,\delta} \to w_{a,\epsilon}$ in $L^1(-1, 1)$ (and boundedly in $L^\infty$), so compactness of $H_0^1(-1, 1) \hookrightarrow L^2(-1, 1)$ yields $\lambda_i^+(w_{a,\epsilon,\delta}) \to \lambda_i^+(w_{a,\epsilon})$ ($i = 1, 2$). Choosing $\delta = \delta(a) \in (0, a)$ sufficiently small that $|\lambda_2^+(w_{a,\epsilon,\delta})/\lambda_1^+(w_{a,\epsilon,\delta}) - \lambda_2^+(w_{a,\epsilon})/\lambda_1^+(w_{a,\epsilon})| \le 1$ preserves divergence as $a \to 0^+$. $\square$

# Formal verification and numerical checks {#sec.checks}

## Machine-checked structural lemmas {#sec.lean}

Six core structural and real-analytic components of the proof are formalized in Lean 4 on Mathlib (`v4.36.0`) with zero `sorry` and zero `native_decide` in the verified library `lean/IndefiniteSLAiry/Core.lean`, standard axioms `[propext, Classical.choice, Quot.sound]` only, and independent kernel replay via `leanchecker`, matched against the statement-only file `lean/Challenge.lean` (which holds six standard statement placeholders):

- the normalized concave chord envelopes on $[0, 1]$ and $[1, B]$, together with the arithmetic exclusion $\lambda_o/\lambda_e \le 8$ from the spectral bounds of Lemma \ref{lem:parity}(2);
- the finite-interval and unbounded-interval Wronskian turning-point lemmas establishing existence of the sign-change $c \in (0, 1)$ and unimodal monotonicity of $R = u_o/u_e$ from the ODE derivative identity of Lemma \ref{lem:wronskian}(1);
- the $+,-,+$ tail-moment obstruction showing that $\int_0^B d = \int_a^B d = \int_a^B (x - a)d = 0$ is impossible on $[0, B]$ (Lemma \ref{lem:corners}(2));
- the wall-extension positivity inequality $s_e^2/e - s_o^2/o > 0$ from Lemma \ref{lem:wall}(1).

The Hilbert-space spectral decomposition, compactness, variational perturbation, concave Radon-measure representation, and Airy ODE identifications (Lemmas \ref{lem:parity} through \ref{lem:wall} and Theorems \ref{thm:main}-\ref{thm:step}) are proved analytically in Sections \ref{sec.norm_cone}-\ref{sec.wall_strict}.

## Numerical verification and boundary scan {#sec.table}

The accompanying Python scripts use NumPy and `mpmath` (60-digit working precision using `mpmath.findroot` for Airy roots and 150-step bisections for tent and step-weight dispersion roots; symmetric dense `eigh` on uniform finite-difference grids of $M = 400$ to $500$ subdivisions, i.e., $M + 1$ nodes, for quadratic weights, polygonal families, Wronskian reversal, and boundary scans). Table \ref{tab:checks} summarizes these finite-grid checks.

| Check | Range tested | Result |
|:-------------------|:---------------------------------|:----------------------------------|
| Airy roots (60d) | $a_1, a_1'$ via `mpmath.findroot` | $(|a_1|/|a_1'|)^3 = 12.087474\dots$ |
| Linear $1 - b|x|$ | $b \in [0, 10]$, Airy roots | $4 \to 12.08747404085408^{(a)}$ |
| Quadratic $1 - b x^2$ | $b \in [0, 200]$, $M = 450$ | $8.995556$ at $b = 200^{(b)}$ |
| Polygons $w_{a,r}$ | $(a, r) \in [0, 1) \times [0, 1]$, $B = 6$ | $\max 12.086855 < 12.0875^{(c)}$ |
| Wronskian & $d$ | $w_{0.5, 0.5}$, $B=5$, $M=500$ | $x=1$ turn; gain $2.65\cdot 10^{-5}$ |
| Step $w_{a,\epsilon}$ | $a \in [0.015, 0.3],\,\epsilon \in \{a^2,a,1\}$ | $165.45^{(d)}$; $\epsilon = 1 \to 9$ |
| Boundary scan | $w(1) \ge 0$, $B \to 1^+$, corners | $w(1) \ge 0 \implies \le 8$; all $< 12.0875$ |

: Summary of exact-root, finite-difference, and adversarial boundary-scan checks. Notes: (a) 150-step bisection, gap $1.6 \times 10^{-15}$ below $C_{\mathrm{Ai}}$ at $b = 10$; (b) fixed-grid $M=450$ approximation to $\to 9$; (c) sampled maximum across six pairs at $(a, r) = (0, 1)$ ($M=450$, finite-$B$ and discretization gap); (d) attained at $a = 0.015, \epsilon = a^2$, with $\epsilon = a$ reaching $132.81$.\label{tab:checks}

These finite-grid computations corroborate the analytical proofs without entering any proof step.

# Concluding remarks {#sec.concluding}

Theorem \ref{thm:main} settles the sharp upper bound on the ratio $\lambda_2^+(w)/\lambda_1^+(w)$ for continuous even concave Sturm-Liouville weights on $[-1, 1]$ with $w(0) > 0$ under Dirichlet boundary conditions, showing that the strict supremum $(|a_1|/|a_1'|)^3 = 12.087474\dots$ is governed by the half-line Airy equation while quadratic weights saturate at $9$ and non-concave step weights with $\epsilon = o(a)$ blow up to $+\infty$. The proof replaces monotone Prüfer-phase comparison, which fails once $w$ enters the negative wing, by a Wronskian turning-point argument that, together with intercept stationarity, forces a $+,-,+$ profile on $d = u_e^2 - u_o^2$ and eliminates every interior corner via vanishing tail moments before wall extension sends the remaining affine ramp to infinity.

This study is restricted to one-dimensional regular Dirichlet problems $-u'' = \lambda w(x) u$ on $[-1, 1]$ with even continuous concave weights satisfying $w(0) > 0$; asymmetric concave weights, non-Dirichlet boundary conditions, higher-order eigenvalue ratios $\lambda_k^+/\lambda_1^+$ ($k \ge 3$), and higher-dimensional sign-changing weights lie outside the scope of this work.

# Code and data {#sec.code}

This archive holds the Lean 4 project (`lean/`, with statement file `lean/Challenge.lean`, verified library `lean/IndefiniteSLAiry/Core.lean`, and axiom audit `lean/AxiomsCheck.lean`), verification and plotting scripts (`code/`), archived outputs (`results/lean_build.txt`, `results/verify_airy_supremum.txt`, and `results/boundary_scan.txt`), figures (`figures/`), and an introduction (`intro/`). The Python scripts use Python 3 with NumPy and `mpmath` (plus Matplotlib for `code/generate_figures.py`): `make check` runs the verification and boundary-scan scripts, `make figures` redraws all three figures, `make pdf` compiles the PDFs via `mdtexpdf`, and `make lean` builds the Lean 4 library (`elan`). The code and data are archived at https://github.com/mik-tf/indefinite-sturm-liouville-concave-airy-supremum (DOI: 10.5281/zenodo.25822272).

# Acknowledgements {#sec.ack .unnumbered}

We are grateful to Min-Jei Huang, whose variational analysis of eigenvalue ratios in *On the eigenvalue ratio for vibrating strings*, Proc. Amer. Math. Soc. **127** [Hua99], led us to the indefinite concave supremum problem studied here.

# Use of AI {#sec.ai .unnumbered}

Gemini (Google), ChatGPT (OpenAI), Grok (xAI) and Qwen (Alibaba) were used in December 2026, under the author's direction, for exploratory computation, derivations, code, checks, literature search and drafting.

# References {#sec.refs .unnumbered}

- **[AB89]** M. S. Ashbaugh, R. D. Benguria, *Optimal bounds for ratios of eigenvalues of one-dimensional Schrödinger operators with Dirichlet boundary conditions and positive potentials*, Comm. Math. Phys. **124** (1989), no. 3, 403-415, doi:10.1007/BF01219657.
- **[AM87]** F. V. Atkinson, A. B. Mingarelli, *Asymptotics of the number of zeros and of the eigenvalues of general weighted Sturm-Liouville problems*, J. Reine Angew. Math. **375/376** (1987), 380-393.
- **[BV96]** P. Binding, H. Volkmer, *Eigencurves for two-parameter Sturm-Liouville equations*, SIAM Rev. **38** (1996), no. 1, 27-48, doi:10.1137/1038002.
- **[HKWZ04]** K. Haertzen, Q. Kong, H. Wu, A. Zettl, *Geometric aspects of Sturm-Liouville problems. II. Space of boundary conditions for left-definiteness*, Trans. Amer. Math. Soc. **356** (2004), no. 1, 135-157, doi:10.1090/S0002-9947-03-03028-9.
- **[HL96]** Y.-L. Huang, C.-K. Law, *Eigenvalue ratios for the regular Sturm-Liouville system*, Proc. Amer. Math. Soc. **124** (1996), no. 5, 1427-1436, doi:10.1090/S0002-9939-96-03396-5.
- **[Hua99]** M.-J. Huang, *On the eigenvalue ratio for vibrating strings*, Proc. Amer. Math. Soc. **127** (1999), no. 6, 1805-1813, doi:10.1090/S0002-9939-99-05015-7.
- **[OLBC10]** F. W. J. Olver, D. W. Lozier, R. F. Boisvert, C. W. Clark (eds.), *NIST Handbook of Mathematical Functions*, Cambridge University Press, 2010.
