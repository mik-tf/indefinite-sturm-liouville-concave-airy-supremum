# Lean 4 Formalization

This Lean 4 project (`Mathlib` `v4.36.0`) formalizes six core structural and real-analytic lemmas of the paper:

- `concave_chord_bounds`: upper and lower affine chord bounds on `[0, 1]` and `[1, B]` for normalized concave weights.
- `b_eq_one_ratio_le_eight`: arithmetic implication `o / e ≤ 8` from `π^2 / 4 ≤ e` and `o ≤ 2 π^2`.
- `wronskian_turn` and `wronskian_turn_unbounded`: negative-wing Wronskian sign reversal forcing unimodal monotonicity of `R = u_o / u_e` on both finite `[0, B]` and `[0, ∞)`.
- `tail_moment_obstruction`: impossibility of a continuous `+,-,+` profile `d` having vanishing full integral and vanishing zeroth and first tail moments on `[a, B]`.
- `wall_gain`: arithmetic wall-extension positivity `se^2 / e - so^2 / o > 0`.

The compact statement-only file `Challenge.lean` contains the exact theorem declarations (with `sorry` placeholders). `AxiomsCheck.lean` audits `#print axioms` across all six theorems in `IndefiniteSLAiry`, while `lean-challenge-check` compiles a transient `_ChallengeMatch.lean` to verify signature equality against `Challenge.lean`, and `leanchecker` replays the compiled kernel objects.

## Build and verify

```bash
lake exe cache get
lake build
lake env lean AxiomsCheck.lean
lake env leanchecker IndefiniteSLAiry.Core
```
