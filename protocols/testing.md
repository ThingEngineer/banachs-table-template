# Testing and bounded search

Freeze the model, inputs, baseline and expected decisions. Check a true case and a plausible false variant. Use a tiny independent exhaustive oracle where feasible. Generate boundary cases and test a justified invariant such as relabeling. Seed a known fault and require detection. Minimize discrepancies, retain regressions and distinguish timeout, missing evidence and counterexample.

For constructive search, freeze an exact evaluator, total cost and baseline. Compare structurally distinct candidates, verify the best witness independently, and preserve its generating rule. Optimality needs its own argument.

For pattern discovery, record what data suggested the conjecture and reserve unseen cases. Choose a family where competing invariants disagree; seek a structural explanation.

For reusable or disputed lemmas, have a second reader translate the formal statement back to ordinary mathematics, inspect boundary cases and dependencies, then check with pinned tools and declared axioms. Cache results by statement, assumptions, toolchain and evidence version. Report replay coverage.

Method references: [FunSearch](https://www.nature.com/articles/s41586-023-06924-6), [AI-guided mathematical intuition](https://www.nature.com/articles/s41586-021-04086-x), [QuickCheck](https://research.chalmers.se/en/publication/237427), [formal proof search](https://arxiv.org/abs/2605.22763v2), [statement alignment](https://arxiv.org/abs/2511.03108).
