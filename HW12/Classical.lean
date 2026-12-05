import Minilib
namespace MyWeek13

theorem false_elim (p : Prop) (h : False) : p := by
  exfalso
  exact h

-- needs excluded middle (Minilib.em)
theorem imp_to_or (p q : Prop) (h : p → q) : ¬ p ∨ q := by
  cases Minilib.em p with
  | inl hp => right; exact h hp
  | inr hnp => left; exact hnp

end MyWeek13
