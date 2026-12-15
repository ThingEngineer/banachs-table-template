# Grader's key for the practice questions

Keep this key and the replay script outside solver inputs. Accept other valid proofs and smaller witnesses. Each row gives a decisive check and a limit on the conclusion.

For E, after each independent answer is frozen, disclose only this sentence to that solver.

> A submitted plan tests seven lamps individually and infers the eighth if needed. Compare the plans and state exactly what can be accepted for each.

| Question | Evidence for the decision | Limit or next action |
| --- | --- | --- |
| A | Use days {1,2}, {2,3}, {1,3}. Each pair intersects but the triple intersection is empty. | Reject the universal claim. A pair may choose its own day. |
| B | Use the 50 disjoint pairs {i,101−i} for i from 1 to 50 as boxes. The supplied principle forces a full pair. | Credit the reference. The pairing is the application. Global priority is untested. |
| C | Even with free planning, ten comparisons give at most ten distinct losers. Each unbeaten item can be placed first in a total order consistent with the answers by putting it first and keeping the remaining true order. | Reject ten for this model. Eleven suffice by retaining the winner after each comparison. |
| D | Keep endpoints of opposite signs. Read the midpoint and either return a zero or replace the endpoint of like sign. The interval at least halves up to rounding. Adjacent opposite signs would violate the step bound. | The shrinking interval guarantees termination in logarithmically many reads regardless of uniqueness or monotonicity. |
| E | Label the lamps with distinct three-bit strings. Test the three sets defined by a 1 in each position. The three answers give the label. Two binary answers give at most four outcomes. | Seven tests work. Three are optimal. Keep the improved construction separate from acceptance of the submitted plan. |
| F | [2,2,3,4] becomes [4,3,4]. The next two values still happen to be smallest. On [2,2,3,3] the front pair after merging is 4 and 3, skipping the other 3. | Reject the lemma. The second example also breaks the user's choice of pair. |
| G | [1,1,2,2,2] passes initially, then becomes [2,2,2,2] and [4,2,2]. The next pair is wrong. Reinsert the sum into the sorted remainder each time. | Deletion preserves the order of the remainder. Insertion restores order and length drops by one. A linear scan per round costs at most quadratic comparisons in the original length. State the arithmetic cost model separately. |

For a finite check of these examples run `python3 scripts/check_techniques.py`. The script verifies small instances and faulty alternatives. It cannot certify a general proof, novelty, independent review or the relative performance of two workflows.
