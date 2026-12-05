namespace MyWeek13

-- p → q → p : given p, any q is ignored
theorem k_comb (p q : Prop) : p → q → p := by
  intro hp _
  exact hp

-- Apply a function inside an implication chain
theorem compose (p q r : Prop) (f : p → q) (g : q → r) : p → r :=
  fun hp => g (f hp)

-- Distribute an argument: (p → q → r) → (p → q) → p → r
theorem s_comb (p q r : Prop) (h : p → q → r) (f : p → q) : p → r := by
  intro hp
  exact h hp (f hp)

end MyWeek13
