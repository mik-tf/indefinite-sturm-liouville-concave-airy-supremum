import Mathlib

namespace IndefiniteSLAiry

/-- Concave chord bounds on `[0, B]` when `w 0 = 1`, `w 1 = 0`, and `w ≤ 1` on `[0, 1]`. -/
theorem concave_chord_bounds (B : ℝ) (hB : 1 < B) (w : ℝ → ℝ)
    (hw_conc : ConcaveOn ℝ (Set.Icc 0 B) w)
    (hw0 : w 0 = 1) (hw1 : w 1 = 0)
    (hw_top : ∀ x ∈ Set.Icc 0 1, w x ≤ 1) :
    (∀ x ∈ Set.Icc 0 1, 1 - x ≤ w x ∧ w x ≤ 1) ∧
    (∀ x ∈ Set.Icc 1 B, w x ≤ 1 - x) := by sorry

/-- Exclusion of the `B = 1` (and non-sign-changing) boundary: `o / e ≤ 8`. -/
theorem b_eq_one_ratio_le_eight (e o : ℝ)
    (he : 0 < e) (hpi : Real.pi ^ 2 / 4 ≤ e) (ho : o ≤ 2 * Real.pi ^ 2) :
    o / e ≤ 8 := by sorry

/-- Wronskian reversal on `[0, B]` (`B > 1`): `R = u_o / u_e` strictly increases on `(0, c)`
    and strictly decreases on `(c, B)`. -/
theorem wronskian_turn (B : ℝ) (hB : 1 < B) (W R P : ℝ → ℝ)
    (hW0 : 0 < W 0) (hWB : W B = 0)
    (hW_cont : ContinuousOn W (Set.Icc 0 1))
    (hW_dec : StrictAntiOn W (Set.Icc 0 1)) (hW_inc : StrictMonoOn W (Set.Icc 1 B))
    (hP : ∀ x ∈ Set.Ioo 0 B, 0 < P x)
    (hR : ∀ x ∈ Set.Ioo 0 B, HasDerivAt R (W x / P x) x) :
    ∃ c ∈ Set.Ioo (0 : ℝ) 1,
      W c = 0 ∧ StrictMonoOn R (Set.Ioo 0 c) ∧ StrictAntiOn R (Set.Ioo c B) := by sorry

/-- Wronskian reversal on `[0, ∞)`: `R = u_o / u_e` strictly increases on `(0, c)`
    and strictly decreases on `(c, ∞)`. -/
theorem wronskian_turn_unbounded (W R P : ℝ → ℝ)
    (hW0 : 0 < W 0) (hW_tend : Filter.Tendsto W Filter.atTop (nhds 0))
    (hW_cont : ContinuousOn W (Set.Icc 0 1))
    (hW_dec : StrictAntiOn W (Set.Icc 0 1)) (hW_inc : StrictMonoOn W (Set.Ici 1))
    (hP : ∀ x ∈ Set.Ioi (0 : ℝ), 0 < P x)
    (hR : ∀ x ∈ Set.Ioi (0 : ℝ), HasDerivAt R (W x / P x) x) :
    ∃ c ∈ Set.Ioo (0 : ℝ) 1,
      W c = 0 ∧ StrictMonoOn R (Set.Ioo 0 c) ∧ StrictAntiOn R (Set.Ioi c) := by sorry

/-- Tail-moment obstruction: a continuous `+,-,+` profile `d` on `[0, B]` cannot have
    vanishing full integral together with vanishing zeroth and first tail moments on `[a, B]`. -/
theorem tail_moment_obstruction (B a p q : ℝ) (ha : 0 < a) (haB : a < B)
    (hp : 0 ≤ p) (hpq : p ≤ q) (hqB : q ≤ B) (d : ℝ → ℝ)
    (hd_cont : ContinuousOn d (Set.Icc 0 B)) (hd0 : 0 < d 0)
    (hpos1 : ∀ x ∈ Set.Ioo 0 p, 0 < d x)
    (hneg  : ∀ x ∈ Set.Ioo p q, d x < 0)
    (hpos2 : ∀ x ∈ Set.Ioo q B, 0 < d x)
    (h_full : ∫ x in (0 : ℝ)..B, d x = 0)
    (h_tail0 : ∫ x in a..B, d x = 0)
    (h_tail1 : ∫ x in a..B, (x - a) * d x = 0) : False := by sorry

/-- Wall-extension positivity: `se^2 / e - so^2 / o > 0` when `0 < e < o` and `0 < so^2 ≤ se^2`. -/
theorem wall_gain (e o se so : ℝ)
    (he : 0 < e) (heo : e < o) (hso : 0 < so ^ 2) (hse : so ^ 2 ≤ se ^ 2) :
    0 < se ^ 2 / e - so ^ 2 / o := by sorry

end IndefiniteSLAiry
