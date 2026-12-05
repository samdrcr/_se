# Week 13: Lean proofs with AI and minilib

<!-- Fill every TODO in your own words. Paste REAL output; don't copy anyone else's. -->

## What I did
TODO: which tools you installed (`lean --version`), which minilib commit, how many proofs you wrote.

## Core idea
TODO: explain in your own words: a statement is a type, a proof is a value of that type,
and Lean's kernel checks it. (Curry-Howard.)

## My proofs
For each theorem: the code, then what it says in plain words.
TODO: explain k_comb, compose, s_comb, and_assoc', or_imp_iff', not_and_of_not_left,
false_elim, imp_to_or, forall_and', exists_sum_ten, exists_or_left, double_eq.

## Why this counts as a complete proof
TODO (answer the teacher's question), covering:
1. The kernel checks the final proof term.
2. No `sorry` (show your `grep` result).
3. `#print axioms` output: paste it, and explain which proofs use `Minilib.em` and why.
4. Tactics only build the term.

## What Lean does NOT guarantee
TODO: e.g. the statement must be what you meant; axioms are trusted.

## How to run
```
lake build
lake env lean Axioms.lean
```

## How I used AI
TODO: be honest about what AI did and what you checked yourself.
