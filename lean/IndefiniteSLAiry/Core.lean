module

public import Mathlib

@[expose] public section

namespace IndefiniteSLAiry

/-- Concave chord bounds on `[0, B]` when `w 0 = 1`, `w 1 = 0`, and `w ≤ 1` on `[0, 1]`. -/
theorem concave_chord_bounds (B : ℝ) (hB : 1 < B) (w : ℝ → ℝ)
    (hw_conc : ConcaveOn ℝ (Set.Icc 0 B) w)
    (hw0 : w 0 = 1) (hw1 : w 1 = 0)
    (hw_top : ∀ x ∈ Set.Icc 0 1, w x ≤ 1) :
    (∀ x ∈ Set.Icc 0 1, 1 - x ≤ w x ∧ w x ≤ 1) ∧
    (∀ x ∈ Set.Icc 1 B, w x ≤ 1 - x) := by
  have h0_mem : (0 : ℝ) ∈ Set.Icc 0 B := ⟨le_rfl, (zero_lt_one.trans hB).le⟩
  have h1_mem : (1 : ℝ) ∈ Set.Icc 0 B := ⟨zero_le_one, hB.le⟩
  refine ⟨fun x hx => ⟨?_, hw_top x hx⟩, fun x hx => ?_⟩
  · have h := hw_conc.2 h0_mem h1_mem (sub_nonneg.mpr hx.2) hx.1 (by ring)
    have h_arg : (1 - x) • (0 : ℝ) + x • (1 : ℝ) = x := by simp [smul_eq_mul]
    rw [h_arg, smul_eq_mul, smul_eq_mul, hw0, hw1, mul_one, mul_zero, add_zero] at h
    exact h
  · have hx_pos : 0 < x := lt_of_lt_of_le zero_lt_one hx.1
    have hx_mem : x ∈ Set.Icc 0 B := ⟨hx_pos.le, hx.2⟩
    have ha : 0 ≤ (x - 1) / x := div_nonneg (sub_nonneg.mpr hx.1) hx_pos.le
    have hb : 0 ≤ 1 / x := div_nonneg zero_le_one hx_pos.le
    have hab : (x - 1) / x + 1 / x = 1 := by field_simp [hx_pos.ne']; ring
    have h := hw_conc.2 h0_mem hx_mem ha hb hab
    have h_arg : ((x - 1) / x) • (0 : ℝ) + (1 / x) • x = 1 := by
      simp only [smul_eq_mul, mul_zero, zero_add]
      field_simp [hx_pos.ne']
    rw [h_arg, hw1, smul_eq_mul, smul_eq_mul, hw0, mul_one] at h
    have hmul := mul_le_mul_of_nonneg_right h hx_pos.le
    have h_lhs : ((x - 1) / x + 1 / x * w x) * x = (x - 1) + w x := by
      field_simp [hx_pos.ne']
    rw [h_lhs, zero_mul] at hmul
    linarith

/-- Exclusion of the `B = 1` (and non-sign-changing) boundary: `o / e ≤ 8`. -/
theorem b_eq_one_ratio_le_eight (e o : ℝ)
    (he : 0 < e) (hpi : Real.pi ^ 2 / 4 ≤ e) (ho : o ≤ 2 * Real.pi ^ 2) :
    o / e ≤ 8 := by
  rw [div_le_iff₀ he]
  linarith

private lemma strictMono_and_anti_from_root
    {W : ℝ → ℝ} {b : ℝ}
    (hW0 : 0 < W 0) (hW1 : W 1 < 0)
    (hW_cont : ContinuousOn W (Set.Icc 0 1))
    (hW_dec : StrictAntiOn W (Set.Icc 0 1))
    (hW_neg_tail : ∀ x, 1 ≤ x → x < b → W x < 0) :
    ∃ c ∈ Set.Ioo (0 : ℝ) 1,
      W c = 0 ∧ (∀ x ∈ Set.Ioo 0 c, 0 < W x) ∧ (∀ x ∈ Set.Ioo c b, W x < 0) := by
  have h0_mem : (0 : ℝ) ∈ Set.Icc (W 1) (W 0) := ⟨hW1.le, hW0.le⟩
  obtain ⟨c, hc_mem, hWc⟩ := intermediate_value_Icc' (zero_le_one : (0 : ℝ) ≤ 1) hW_cont h0_mem
  have hc0 : c ≠ 0 := fun h => by subst h; linarith
  have hc1 : c ≠ 1 := fun h => by subst h; linarith
  have hc_ioo : c ∈ Set.Ioo (0 : ℝ) 1 := ⟨lt_of_le_of_ne hc_mem.1 (Ne.symm hc0), lt_of_le_of_ne hc_mem.2 hc1⟩
  refine ⟨c, hc_ioo, hWc, fun x hx => ?_, fun x hx => ?_⟩
  · have hx_mem : x ∈ Set.Icc 0 1 := ⟨hx.1.le, (hx.2.trans hc_ioo.2).le⟩
    have hlt := hW_dec hx_mem hc_mem hx.2
    linarith
  · by_cases hx1 : x ≤ 1
    · have hx_mem : x ∈ Set.Icc 0 1 := ⟨(hc_ioo.1.trans hx.1).le, hx1⟩
      have hlt := hW_dec hc_mem hx_mem hx.1
      linarith
    · exact hW_neg_tail x (le_of_not_ge hx1) hx.2

/-- Wronskian reversal on `[0, B]` (`B > 1`): `R = u_o / u_e` strictly increases on `(0, c)`
    and strictly decreases on `(c, B)`. -/
theorem wronskian_turn (B : ℝ) (hB : 1 < B) (W R P : ℝ → ℝ)
    (hW0 : 0 < W 0) (hWB : W B = 0)
    (hW_cont : ContinuousOn W (Set.Icc 0 1))
    (hW_dec : StrictAntiOn W (Set.Icc 0 1)) (hW_inc : StrictMonoOn W (Set.Icc 1 B))
    (hP : ∀ x ∈ Set.Ioo 0 B, 0 < P x)
    (hR : ∀ x ∈ Set.Ioo 0 B, HasDerivAt R (W x / P x) x) :
    ∃ c ∈ Set.Ioo (0 : ℝ) 1,
      W c = 0 ∧ StrictMonoOn R (Set.Ioo 0 c) ∧ StrictAntiOn R (Set.Ioo c B) := by
  have hW1 : W 1 < 0 := by
    have h := hW_inc ⟨le_rfl, hB.le⟩ ⟨hB.le, le_rfl⟩ hB
    linarith
  have hW_tail : ∀ x, 1 ≤ x → x < B → W x < 0 := fun x hx1 hxB => by
    have h := hW_inc ⟨hx1, hxB.le⟩ ⟨hB.le, le_rfl⟩ hxB
    linarith
  obtain ⟨c, hc, hWc, hW_pos, hW_neg⟩ :=
    strictMono_and_anti_from_root hW0 hW1 hW_cont hW_dec hW_tail
  have hR_cont : ContinuousOn R (Set.Ioo 0 B) :=
    fun x hx => (hR x hx).continuousAt.continuousWithinAt
  refine ⟨c, hc, hWc, ?_, ?_⟩
  · refine strictMonoOn_of_deriv_pos (convex_Ioo 0 c)
      (hR_cont.mono (Set.Ioo_subset_Ioo_right (hc.2.trans hB).le)) fun x hx => ?_
    rw [interior_Ioo] at hx
    have hxB : x ∈ Set.Ioo 0 B := ⟨hx.1, hx.2.trans (hc.2.trans hB)⟩
    rw [(hR x hxB).deriv]
    exact div_pos (hW_pos x hx) (hP x hxB)
  · refine strictAntiOn_of_deriv_neg (convex_Ioo c B)
      (hR_cont.mono (Set.Ioo_subset_Ioo_left hc.1.le)) fun x hx => ?_
    rw [interior_Ioo] at hx
    have hxB : x ∈ Set.Ioo 0 B := ⟨hc.1.trans hx.1, hx.2⟩
    rw [(hR x hxB).deriv]
    exact div_neg_of_neg_of_pos (hW_neg x hx) (hP x hxB)

/-- Wronskian reversal on `[0, ∞)`: `R = u_o / u_e` strictly increases on `(0, c)`
    and strictly decreases on `(c, ∞)`. -/
theorem wronskian_turn_unbounded (W R P : ℝ → ℝ)
    (hW0 : 0 < W 0) (hW_tend : Filter.Tendsto W Filter.atTop (nhds 0))
    (hW_cont : ContinuousOn W (Set.Icc 0 1))
    (hW_dec : StrictAntiOn W (Set.Icc 0 1)) (hW_inc : StrictMonoOn W (Set.Ici 1))
    (hP : ∀ x ∈ Set.Ioi (0 : ℝ), 0 < P x)
    (hR : ∀ x ∈ Set.Ioi (0 : ℝ), HasDerivAt R (W x / P x) x) :
    ∃ c ∈ Set.Ioo (0 : ℝ) 1,
      W c = 0 ∧ StrictMonoOn R (Set.Ioo 0 c) ∧ StrictAntiOn R (Set.Ioi c) := by
  have hW_nonpos : ∀ x : ℝ, 1 ≤ x → W x ≤ 0 := fun x hx => by
    have h_ev : ∀ᶠ y in Filter.atTop, W x ≤ W y :=
      Filter.eventually_atTop.mpr ⟨x + 1, fun y hy =>
        (hW_inc hx (hx.trans (by linarith)) (by linarith)).le⟩
    exact ge_of_tendsto hW_tend h_ev
  have hW_neg_ge1 : ∀ x : ℝ, 1 ≤ x → W x < 0 := fun x hx =>
    lt_of_lt_of_le (hW_inc hx (hx.trans (by linarith)) (by linarith)) (hW_nonpos (x + 1) (by linarith))
  have hW1 : W 1 < 0 := hW_neg_ge1 1 le_rfl
  have h0_mem : (0 : ℝ) ∈ Set.Icc (W 1) (W 0) := ⟨hW1.le, hW0.le⟩
  obtain ⟨c, hc_mem, hWc⟩ := intermediate_value_Icc' (zero_le_one : (0 : ℝ) ≤ 1) hW_cont h0_mem
  have hc0 : c ≠ 0 := fun h => by subst h; linarith
  have hc1 : c ≠ 1 := fun h => by subst h; linarith
  have hc : c ∈ Set.Ioo (0 : ℝ) 1 := ⟨lt_of_le_of_ne hc_mem.1 (Ne.symm hc0), lt_of_le_of_ne hc_mem.2 hc1⟩
  have hR_cont : ContinuousOn R (Set.Ioi 0) :=
    fun x hx => (hR x hx).continuousAt.continuousWithinAt
  refine ⟨c, hc, hWc, ?_, ?_⟩
  · refine strictMonoOn_of_deriv_pos (convex_Ioo 0 c)
      (hR_cont.mono fun x hx => hx.1) fun x hx => ?_
    rw [interior_Ioo] at hx
    have hx0 : x ∈ Set.Ioi (0 : ℝ) := hx.1
    rw [(hR x hx0).deriv]
    have hx_mem : x ∈ Set.Icc 0 1 := ⟨hx.1.le, (hx.2.trans hc.2).le⟩
    have hWx : 0 < W x := by linarith [hW_dec hx_mem hc_mem hx.2]
    exact div_pos hWx (hP x hx0)
  · refine strictAntiOn_of_deriv_neg (convex_Ioi c)
      (hR_cont.mono fun x hx => hc.1.trans hx) fun x hx => ?_
    rw [interior_Ioi] at hx
    have hx0 : x ∈ Set.Ioi (0 : ℝ) := hc.1.trans hx
    rw [(hR x hx0).deriv]
    have hWx : W x < 0 := by
      by_cases hx1 : x ≤ 1
      · have hx_mem : x ∈ Set.Icc 0 1 := ⟨(hc.1.trans hx).le, hx1⟩
        linarith [hW_dec hc_mem hx_mem hx]
      · exact hW_neg_ge1 x (le_of_not_ge hx1)
    exact div_neg_of_neg_of_pos hWx (hP x hx0)

private lemma continuousOn_nonneg_of_pos_on_Ioo {f : ℝ → ℝ} {u v : ℝ} (huv : u < v)
    (hf_cont : ContinuousOn f (Set.Icc u v))
    (hf_pos : ∀ x ∈ Set.Ioo u v, 0 < f x) :
    ∀ x ∈ Set.Icc u v, 0 ≤ f x := by
  intro x hx
  have hx_cl : x ∈ closure (Set.Ioo u v) := by
    rw [closure_Ioo huv.ne]
    exact hx
  rw [mem_closure_iff_nhdsWithin_neBot] at hx_cl
  have h_tend : Filter.Tendsto f (nhdsWithin x (Set.Ioo u v)) (nhds (f x)) :=
    (hf_cont x hx).mono_left (nhdsWithin_mono x Set.Ioo_subset_Icc_self)
  have h_ev : ∀ᶠ y in nhdsWithin x (Set.Ioo u v), 0 ≤ f y :=
    eventually_nhdsWithin_of_forall fun y hy => (hf_pos y hy).le
  exact ge_of_tendsto h_tend h_ev

private lemma intervalIntegral_pos_of_cont_nonneg_pos_at {f : ℝ → ℝ} {u v : ℝ} (x₀ : ℝ)
    (huv : u < v) (hf_cont : ContinuousOn f (Set.Icc u v))
    (hf_nonneg : ∀ x ∈ Set.Icc u v, 0 ≤ f x)
    (hx₀ : x₀ ∈ Set.Ioo u v) (hf_x₀ : 0 < f x₀) :
    0 < ∫ x in u..v, f x :=
  intervalIntegral.integral_pos huv hf_cont (fun x hx => hf_nonneg x ⟨hx.1.le, hx.2⟩)
    ⟨x₀, ⟨hx₀.1.le, hx₀.2.le⟩, hf_x₀⟩

/-- Tail-moment obstruction: a continuous `+,-,+` profile `d` on `[0, B]` cannot have
    vanishing full integral together with vanishing zeroth and first tail moments on `[a, B]`. -/
theorem tail_moment_obstruction (B a p q : ℝ) (ha : 0 < a) (haB : a < B)
    (_hp : 0 ≤ p) (_hpq : p ≤ q) (hqB : q ≤ B) (d : ℝ → ℝ)
    (hd_cont : ContinuousOn d (Set.Icc 0 B)) (_hd0 : 0 < d 0)
    (hpos1 : ∀ x ∈ Set.Ioo 0 p, 0 < d x)
    (hneg  : ∀ x ∈ Set.Ioo p q, d x < 0)
    (hpos2 : ∀ x ∈ Set.Ioo q B, 0 < d x)
    (h_full : ∫ x in (0 : ℝ)..B, d x = 0)
    (h_tail0 : ∫ x in a..B, d x = 0)
    (h_tail1 : ∫ x in a..B, (x - a) * d x = 0) : False := by
  have h0B : 0 ≤ B := (ha.trans haB).le
  have hint_0a : IntervalIntegrable d MeasureTheory.volume 0 a :=
    (hd_cont.mono (Set.Icc_subset_Icc le_rfl haB.le)).intervalIntegrable_of_Icc ha.le
  have hint_aB : IntervalIntegrable d MeasureTheory.volume a B :=
    (hd_cont.mono (Set.Icc_subset_Icc ha.le le_rfl)).intervalIntegrable_of_Icc haB.le
  have h_head0 : ∫ x in (0 : ℝ)..a, d x = 0 := by
    have h_split := intervalIntegral.integral_add_adjacent_intervals hint_0a hint_aB
    linarith
  by_cases hap : a ≤ p
  · have h_cont_0a : ContinuousOn d (Set.Icc 0 a) :=
      hd_cont.mono (Set.Icc_subset_Icc le_rfl haB.le)
    have h_pos_0a : ∀ x ∈ Set.Ioo 0 a, 0 < d x :=
      fun x hx => hpos1 x ⟨hx.1, hx.2.trans_le hap⟩
    have h_nonneg_0a := continuousOn_nonneg_of_pos_on_Ioo ha h_cont_0a h_pos_0a
    have h_pos := intervalIntegral_pos_of_cont_nonneg_pos_at (a / 2) ha h_cont_0a h_nonneg_0a
      ⟨by linarith, by linarith⟩ (h_pos_0a (a / 2) ⟨by linarith, by linarith⟩)
    linarith
  · have hpa : p < a := lt_of_not_ge hap
    by_cases hqa : q ≤ a
    · have h_cont_aB : ContinuousOn d (Set.Icc a B) :=
        hd_cont.mono (Set.Icc_subset_Icc ha.le le_rfl)
      have h_pos_aB : ∀ x ∈ Set.Ioo a B, 0 < d x :=
        fun x hx => hpos2 x ⟨hqa.trans_lt hx.1, hx.2⟩
      have h_nonneg_aB := continuousOn_nonneg_of_pos_on_Ioo haB h_cont_aB h_pos_aB
      have h_pos := intervalIntegral_pos_of_cont_nonneg_pos_at ((a + B) / 2) haB h_cont_aB h_nonneg_aB
        ⟨by linarith, by linarith⟩
        (h_pos_aB ((a + B) / 2) ⟨by linarith, by linarith⟩)
      linarith
    · have haq : a < q := lt_of_not_ge hqa
      let g : ℝ → ℝ := fun x => (x - q) * d x
      have hg_cont : ContinuousOn g (Set.Icc a B) :=
        (continuous_id.sub continuous_const).continuousOn.mul
          (hd_cont.mono (Set.Icc_subset_Icc ha.le le_rfl))
      have hint_x : IntervalIntegrable (fun x => (x - a) * d x) MeasureTheory.volume a B :=
        ((continuous_id.sub continuous_const).continuousOn.mul
          (hd_cont.mono (Set.Icc_subset_Icc ha.le le_rfl))).intervalIntegrable_of_Icc haB.le
      have hint_c : IntervalIntegrable (fun x => (a - q) * d x) MeasureTheory.volume a B :=
        hint_aB.const_mul (a - q)
      have hg_int_zero : ∫ x in a..B, g x = 0 := by
        have h_eq : (fun x => g x) = (fun x => (x - a) * d x + (a - q) * d x) := by
          ext x; dsimp [g]; ring
        rw [h_eq, intervalIntegral.integral_add hint_x hint_c,
            intervalIntegral.integral_const_mul, h_tail1, h_tail0, mul_zero, add_zero]
      have hg_nonneg_aq : ∀ x ∈ Set.Icc a q, 0 ≤ g x := by
        have h_cont_aq : ContinuousOn g (Set.Icc a q) :=
          hg_cont.mono (Set.Icc_subset_Icc le_rfl hqB)
        refine continuousOn_nonneg_of_pos_on_Ioo haq h_cont_aq fun x hx => ?_
        have hxq : x - q < 0 := sub_neg.mpr hx.2
        have hdx : d x < 0 := hneg x ⟨hpa.trans hx.1, hx.2⟩
        exact mul_pos_of_neg_of_neg hxq hdx
      have hg_nonneg_aB : ∀ x ∈ Set.Icc a B, 0 ≤ g x := by
        intro x hx
        by_cases hxq : x ≤ q
        · exact hg_nonneg_aq x ⟨hx.1, hxq⟩
        · have hqx : q < x := lt_of_not_ge hxq
          by_cases hxB : x < B
          · exact (mul_pos (sub_pos.mpr hqx) (hpos2 x ⟨hqx, hxB⟩)).le
          · have h_eqB : x = B := le_antisymm hx.2 (le_of_not_gt hxB)
            have hqB_lt : q < B := h_eqB ▸ hqx
            rw [h_eqB]
            have hg_qB := continuousOn_nonneg_of_pos_on_Ioo hqB_lt
              (hg_cont.mono (Set.Icc_subset_Icc haq.le le_rfl))
              (fun y hy => mul_pos (sub_pos.mpr hy.1) (hpos2 y hy))
            exact hg_qB B ⟨hqB_lt.le, le_rfl⟩
      have hx₀ : (a + q) / 2 ∈ Set.Ioo a B := ⟨by linarith, by linarith⟩
      have hg_x₀ : 0 < g ((a + q) / 2) := by
        have hx₀_q : (a + q) / 2 - q < 0 := by linarith
        have hx₀_d : d ((a + q) / 2) < 0 := hneg ((a + q) / 2) ⟨by linarith, by linarith⟩
        exact mul_pos_of_neg_of_neg hx₀_q hx₀_d
      have h_pos := intervalIntegral_pos_of_cont_nonneg_pos_at ((a + q) / 2) haB hg_cont hg_nonneg_aB hx₀ hg_x₀
      linarith

/-- Wall-extension positivity: `se^2 / e - so^2 / o > 0` when `0 < e < o` and `0 < so^2 ≤ se^2`. -/
theorem wall_gain (e o se so : ℝ)
    (he : 0 < e) (heo : e < o) (hso : 0 < so ^ 2) (hse : so ^ 2 ≤ se ^ 2) :
    0 < se ^ 2 / e - so ^ 2 / o := by
  have h1 : so ^ 2 / o < so ^ 2 / e := div_lt_div_of_pos_left hso he heo
  have h2 : so ^ 2 / e ≤ se ^ 2 / e := div_le_div_of_nonneg_right hse he.le
  linarith

end IndefiniteSLAiry
