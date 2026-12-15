# Choosing a mathematical technique

Start with the step that prevents a decision. Pick the question below most likely to change that decision within the card's budget. The examples are teaching exercises. Use the [investigation card](../templates/investigation.md) to record the prediction, the test and what survives it. Skip unrelated techniques.

## 1. Which part of the failed argument do we actually need?

Write the first failed implication and the job its conclusion was doing. Try strengthening the argument, weakening the premise, bypassing it or using the failure itself. Keep the original target visible. If a repair changes the target, label the narrower result and show the missing implication.

**Example.** Find a largest entry using pairwise comparisons. A proof that each round preserves the unique largest entry fails on a tie. Can a stronger comparison break ties by index? Can we preserve just *one* maximizer? Can we bypass uniqueness by proving the surviving value is at least every discarded value? Can we use a tie to discard either entry immediately? On [5, 5, 3], discarding one 5 is safe for finding a maximum and unsafe for listing every maximizing index.

Test the revised invariant on the original failure and on a case where the old and new targets differ. For a repeated operation, prove preservation and progress separately.

## 2. Could the method succeed even with free help?

Name the family of methods, the resource being priced and the target. Give the family an advantage. Show how every original method fits inside the idealized model at no greater cost. An impossibility there excludes the covered family. Success there leaves the cost of realizing the advantage open.

**Example.** Identify one of nine possible values with three adaptive yes/no questions, deterministically and without error. Allow *any* subset question and unlimited free computation between answers. A binary decision tree of depth three has at most eight leaves. Two values must share a leaf. Better question selection cannot guarantee identification in three answers. This says nothing about questions with three possible answers.

When returning to the real method, charge preparation, repeated calls, data movement, precision and verification against a direct baseline on the same input. A slow example refutes a claimed guarantee only when the guarantee covers that example.

## 3. What is allowed to change between calls?

Write the order of choices and who makes each one. Change one assumption in a neighboring statement. Try swapping “for every” and “there exists,” dropping uniqueness or independence, choosing an adversarial order, replacing average by worst case, or including equality at a boundary. Seek the smallest case on which the two answers differ. Do not presume the variant false.

**Example.** Let the rows of a table be (1, 0) and (0, 1). Every row has a column containing 1. No single column contains 1 in every row. A procedure allowed to choose after seeing the row can succeed where a fixed choice fails. For nonempty tables, one row or one column cannot exhibit this difference.

Record both truth values and the proof step that needs the stronger version. A counterexample to that step can leave the original question open.

## 4. What did the independent argument do better?

After the blind work is frozen and disclosure is authorized, compare the arguments under the same definitions. Look for a stronger conclusion, weaker assumptions, smaller construction, better constant, simpler proof or reusable lemma. Try combining the best steps by writing down what one supplies and the next requires.

**Example.** For the sum of the first n positive odd numbers, induction proves the formula n². A square diagram adds a border of 2n − 1 cells at step n. The diagram also suggests the sum from the (m + 1)st through the nth odd number is n² − m² for 0 ≤ m ≤ n. Subtracting two instances of the original formula already proves this. Credit the insight and record the corollary without claiming a new theorem.

Keep a genuinely stronger version separate from the fixed verdict. Record its origin, shared inputs, first unverified step and a receiving test on the [side board](../research/side-board.md). Obtain fresh review before relying on it.

## 5. Does the borrowed lemma still apply on the next step?

Pick the dependency whose failure would invalidate the most important conclusion. Check its exact version and hypotheses, challenge the lemma itself, then check the local use. For an iteration, test reachable intermediate states and prove that every application is legal.

**Example.** A finite forest with an edge has a leaf. A proposed perfect matching algorithm pairs a leaf with its neighbor and removes both. On a four-vertex star the first deletion leaves two isolated vertices. The lemma is true, but “vertices remain” no longer implies “an edge remains.” Reject a nonempty remainder containing an isolated vertex and accept the empty remainder. The leaf's only edge is forced in every perfect matching. Removing it preserves feasibility in both directions because a matching of the remainder extends by that edge.

Keep the failed case. Check the guard after every deletion, including a path on four vertices that should succeed. Distinguish a false source statement, a proof gap, an application outside the hypotheses and a version mismatch.

## 6. What can we now do for the primary objective?

Grant the reviewed results at their stated scope. Compare what was possible before and after, keeping assumptions, inputs and costs fixed. Report each kind of progress supported by the evidence.

| Kind | Question | Example for a goal of finding all maximizing indices |
| --- | --- | --- |
| Mathematical | What did the lab establish or refute? | Deleting one tied entry preserves the maximum value. |
| Strategic | Which choice changed, and why? | The two equal maxima rule out forgetting every discarded index. |
| Objective | Which missing step is now supplied? | Retaining the tied indices with each surviving value recovers all maximizers. The total cost of maintaining those lists still needs a bound if the goal includes a time limit. |

Write “none demonstrated” where appropriate. An equivalence can clarify the problem while leaving both equivalent questions unanswered. Give the first remaining step and a test that could change the next choice.

## 7. What other name would this argument have?

Search for the question first. When the argument takes shape, search again by its mechanism, equivalent formulations and intermediate lemmas. Use only public, permitted terms. Compare the closest source line by line under matched assumptions.

**Example.** A question about scheduling incompatible jobs in two shifts becomes a question about coloring a graph with two colors. Search for bipartite graphs and odd cycles. Map jobs to vertices and conflicts to edges. An odd cycle forces a contradiction by alternating shifts. A result about two-colorability alone does not enforce equal shift sizes. A four-vertex star separates these requirements.

Record the derivation from prior work or the first step it cannot supply. Update attribution even if the proof remains sound. Follow the [discovery protocol](discovery.md) for coverage gaps and corrections.
