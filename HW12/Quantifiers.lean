namespace MyWeek13

theorem forall_and' (α : Type) (P Q : α → Prop) :
    (∀ x, P x ∧ Q x) ↔ (∀ x, P x) ∧ (∀ x, Q x) := by
  constructor
  · intro h
    exact ⟨fun x => (h x).1, fun x => (h x).2⟩
  · rintro ⟨hp, hq⟩ x
    exact ⟨hp x, hq x⟩

theorem exists_sum_ten : ∃ n : Nat, n + n = 10 :=
  ⟨5, by decide⟩

theorem exists_or_left (α : Type) (P Q : α → Prop) (h : ∃ x, P x) :
    ∃ x, P x ∨ Q x := by
  obtain ⟨x, hx⟩ := h
  exact ⟨x, Or.inl hx⟩

end MyWeek13
