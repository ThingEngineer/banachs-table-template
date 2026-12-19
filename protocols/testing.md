# Testing and bounded search

Freeze the model, inputs, baseline and expected decisions. Check a true case and a plausible false variant. Use a tiny independent exhaustive oracle where feasible. Generate boundary cases and test a justified invariant such as relabeling. Seed a known fault and require detection. Minimize discrepancies, retain regressions and distinguish timeout, missing evidence and counterexample.

Before optimizing, consider [free help](mathematical-techniques.md#2-could-the-method-succeed-even-with-free-help). Freeze the target resource and show the idealized model covers the proposed methods at no greater cost. Limit a negative result to that family. Restore every omitted cost before claiming a gain.

For a sensitive premise, change one quantifier, boundary or choice of adversary. Seek a [separating example](mathematical-techniques.md#3-what-is-allowed-to-change-between-calls) and evaluate both statements on it. For repeated transformations check the invariant on reachable intermediate states, including the final step. A finite pass still needs a preservation argument.

For constructive search, freeze an exact evaluator, total cost and baseline. Compare structurally distinct candidates, verify the best witness independently, and preserve its generating rule. Optimality needs its own argument.

For pattern discovery, record what data suggested the conjecture and reserve unseen cases. Choose a family where competing invariants disagree; seek a structural explanation.

For reusable or disputed lemmas, have a second reader translate the formal statement back to ordinary mathematics, inspect boundary cases and dependencies, then check with pinned tools and declared axioms. Cache results by statement, assumptions, toolchain and evidence version. Report replay coverage.

For a formal proof, guide readers through the existing proof notes or source comments. Connect each central mathematical step to the file and named declaration that implements it. Explain how the definitions, domains and quantifiers match the intended statement. Identify assumptions, axioms, unchecked steps and any reliance on computations outside the checker. Link the tool version, replay command and actual result. A successful build establishes only what the checker accepted under those assumptions.

**Illustration.** Suppose a declaration `evenPrime` says that every even prime natural number equals 2. Check that “prime” excludes 0 and 1 and that 2 itself qualifies. A restriction to numbers greater than 2 excludes the only even prime. The restricted implication then has no examples to which it applies. Record separately whether anyone checked this correspondence and whether the declaration compiled. This is a hypothetical example.

Method references: [FunSearch](https://www.nature.com/articles/s41586-023-06924-6), [AI-guided mathematical intuition](https://www.nature.com/articles/s41586-021-04086-x), [QuickCheck](https://research.chalmers.se/en/publication/237427), [formal proof search](https://arxiv.org/abs/2605.22763v2), [statement alignment](https://arxiv.org/abs/2511.03108).
