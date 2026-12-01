import Std

namespace Mahonian

theorem multiplePartCutoff {i n : Nat} (h : 2 * (n + 1) ≤ n + i) : n ≤ i - 2 := by
  omega

theorem extremeCorrectionIndex (i : Nat) (h : 2 ≤ i) :
    i + (i - 2) = 2 * i - 2 ∧
    i + (2 * i - 2) = 3 * i - 2 ∧ 2 * i - 1 < 3 * i - 2 := by
  omega

#print axioms multiplePartCutoff
#print axioms extremeCorrectionIndex

end Mahonian
