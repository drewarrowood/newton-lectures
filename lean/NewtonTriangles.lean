import Mathlib

/-!
# Principia I, Propositions I and II: the triangles, before the limit

Newton's own proof of Proposition I (1687, pp. 37–38) does not start from a
derivative. It starts from a polygon: in the first equal part of time the body
goes from A to B; left alone it would go on to c with Bc = AB; at B a single
impulse directed to S turns it so that it arrives at C, with cC parallel to BS.
Then triangle SBC equals triangle SBc, which equals triangle SAB.

This file proves exactly that step, and the converse step used in
Proposition II, Case 1, for points of the plane given by coordinates. There
is no limit here and no claim about curves: "Augeatur jam numerus & minuatur
latitudo triangulorum in infinitum" (let the number of triangles be increased
and their breadth diminished in infinitum) is the part of the proof this file
does not touch.

`area2 S P Q` is twice the signed area of triangle SPQ.
-/

namespace NewtonTriangles

/-- Twice the signed area of triangle `S P Q`, points given as pairs of reals. -/
def area2 (S P Q : ℝ × ℝ) : ℝ :=
  (P.1 - S.1) * (Q.2 - S.2) - (P.2 - S.2) * (Q.1 - S.1)

/-- Where the body would be after a second equal time with no force: `c = B + (B - A)`. -/
def inertial (A B : ℝ × ℝ) : ℝ × ℝ := (2 * B.1 - A.1, 2 * B.2 - A.2)

/-- First Law, as used in Prop. I: with no impulse, triangle `SBc` equals triangle `SAB`. -/
theorem area_inertial (S A B : ℝ × ℝ) :
    area2 S B (inertial A B) = area2 S A B := by
  unfold area2 inertial; ring

/-- The impulse at `B` is directed to `S`: `C = c + k (S - B)` for some real `k`. -/
def impelled (A B S : ℝ × ℝ) (k : ℝ) : ℝ × ℝ :=
  ((inertial A B).1 + k * (S.1 - B.1), (inertial A B).2 + k * (S.2 - B.2))

/-- **Prop. I, one step.** A central impulse at `B` does not change the area:
triangle `SBC` equals triangle `SAB`, whatever the size `k` of the impulse. -/
theorem prop1_step (S A B : ℝ × ℝ) (k : ℝ) :
    area2 S B (impelled A B S k) = area2 S A B := by
  unfold area2 impelled inertial; ring

/-- **Prop. I, n steps.** If at every corner the impulse is directed to `S`,
every triangle has the area of the first, so the sum of the first `n`
triangles is `n` times the first: areas proportional to the times. -/
theorem prop1_polygon (S : ℝ × ℝ) (P : ℕ → ℝ × ℝ) (k : ℕ → ℝ)
    (hP : ∀ n, P (n + 2) = impelled (P n) (P (n + 1)) S (k n)) :
    ∀ n, area2 S (P n) (P (n + 1)) = area2 S (P 0) (P 1) := by
  intro n
  induction n with
  | zero => rfl
  | succ m ih => rw [hP m, prop1_step]; exact ih

theorem prop1_sum (S : ℝ × ℝ) (P : ℕ → ℝ × ℝ) (k : ℕ → ℝ)
    (hP : ∀ n, P (n + 2) = impelled (P n) (P (n + 1)) S (k n)) (n : ℕ) :
    (Finset.range n).sum (fun i => area2 S (P i) (P (i + 1))) = n * area2 S (P 0) (P 1) := by
  rw [Finset.sum_congr rfl (fun i _ => prop1_polygon S P k hP i)]
  simp

/-- **Prop. II, Case 1, one step** (Euclid I.39 in coordinates). If triangle `SBC`
equals triangle `SAB`, the deflection `C - c` is parallel to `BS`: its cross
product with `B - S` vanishes. -/
theorem prop2_step_parallel (S A B C : ℝ × ℝ)
    (h : area2 S B C = area2 S A B) :
    (B.1 - S.1) * (C.2 - (inertial A B).2) - (B.2 - S.2) * (C.1 - (inertial A B).1) = 0 := by
  unfold area2 inertial at *; linear_combination h

/-- **Prop. II, Case 1**, with the multiple written out: if the areas are equal and
`B ≠ S`, then `C = c + k (S - B)` for an explicit real `k`. -/
theorem prop2_step (S A B C : ℝ × ℝ) (hB : B ≠ S)
    (h : area2 S B C = area2 S A B) :
    ∃ k : ℝ, C = impelled A B S k := by
  have hpar := prop2_step_parallel S A B C h
  obtain ⟨S1, S2⟩ := S
  obtain ⟨A1, A2⟩ := A
  obtain ⟨B1, B2⟩ := B
  obtain ⟨C1, C2⟩ := C
  simp only [inertial] at hpar
  have hne : (B1 - S1) ^ 2 + (B2 - S2) ^ 2 ≠ 0 := by
    intro h0
    have hu : B1 - S1 = 0 := by nlinarith [sq_nonneg (B1 - S1), sq_nonneg (B2 - S2)]
    have hv : B2 - S2 = 0 := by nlinarith [sq_nonneg (B1 - S1), sq_nonneg (B2 - S2)]
    exact hB (Prod.ext (by simp; linarith) (by simp; linarith))
  set D := (B1 - S1) ^ 2 + (B2 - S2) ^ 2 with hD
  set k := -((B1 - S1) * (C1 - (2 * B1 - A1)) + (B2 - S2) * (C2 - (2 * B2 - A2))) / D with hkdef
  have hk : k * D = -((B1 - S1) * (C1 - (2 * B1 - A1)) + (B2 - S2) * (C2 - (2 * B2 - A2))) :=
    div_mul_cancel₀ _ hne
  refine ⟨k, ?_⟩
  simp only [impelled, inertial, Prod.mk.injEq]
  constructor
  · have e : D * (C1 - (2 * B1 - A1) - k * (S1 - B1)) = 0 := by
      linear_combination (-(B2 - S2)) * hpar + (B1 - S1) * hk
    have := (mul_eq_zero.mp e).resolve_left hne
    linarith
  · have e : D * (C2 - (2 * B2 - A2) - k * (S2 - B2)) = 0 := by
      linear_combination (B1 - S1) * hpar + (B2 - S2) * hk
    have := (mul_eq_zero.mp e).resolve_left hne
    linarith

end NewtonTriangles

#print axioms NewtonTriangles.prop1_step
#print axioms NewtonTriangles.prop1_sum
#print axioms NewtonTriangles.prop2_step
