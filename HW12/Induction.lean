namespace MyWeek13

theorem double_eq (n : Nat) : n + n = 2 * n := by
  induction n with
  | zero => omega
  | succ k ih => omega

end MyWeek13
