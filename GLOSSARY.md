# Banach’s Table glossary

If an update says **“We found a counterexample, so we parked this approach,”** the team found one case where the proposed rule fails. They have set that approach aside. The original question may still be open.

You can always ask, “Show me the smallest example,” “What would change if this were true?” or “Which part did we actually prove?” Use **Find** (Ctrl+F or Command+F) for a word, or choose a topic.

[Explanation levels](#explanation-levels) · [Reading an update](#reading-an-update) · [Symbols](#symbols) · [Numbers and patterns](#numbers-and-patterns) · [Functions and shapes](#functions-and-shapes) · [Logic and proof](#logic-and-proof) · [Chance and data](#chance-and-data) · [Computing and tests](#computing-and-tests) · [Review and publication](#review-and-publication) · [Running the lab](#running-the-lab) · [Agents and files](#agents-and-files)

## Explanation levels

Ask the agent to **“Set this project’s explanation level to guided”** to change the default for everyone using this project copy. Ask **“Explain just this result like I’m five”** for a one-time change. You can also [change the setting yourself](README.md#choose-an-explanation-level).

Here is the same finding at all five levels. The team checked ten examples of a pattern. It has yet to prove the pattern always works.

| Setting | How it sounds |
| --- | --- |
| `eli5` · everyday words | Start with one tile. Add three more to make a little square. Add five more to make a bigger square. We tried ten sizes and each worked. We still need to show why it keeps working. |
| `plain` · default | Adding odd numbers in order from 1 seems to give square numbers. For example, 1 + 3 + 5 = 9, which is 3 × 3. We checked the first ten totals. Larger ones are still untested. |
| `guided` · learn the math | Let n count how many odd numbers we add, starting at 1. We predict the total is n², meaning n times itself. At n = 3 we get 1 + 3 + 5 = 3². The first ten cases agree. Can we show how to go from one square to the next? |
| `technical` · comfortable with notation | The sum of the first n positive odd integers equals n² for 1 ≤ n ≤ 10 by direct calculation. For a proof by induction, check that the next odd term equals the difference between successive squares. |
| `expert` · advanced mathematics | Verified Σᵢ₌₁ⁿ(2i − 1) = n² for n = 1,…,10. General case pending. Try telescoping via successive squares. |

The level changes how the agent explains a result. The exact claim, evidence, risks and approval requirements stay the same.

## Reading an update

| If the agent says… | What it means | A useful follow-up |
| --- | --- | --- |
| “The result is conditional.” | The answer depends on an assumption. | What are we assuming? |
| “The bound is tight.” | An allowed example reaches the limit, or matches its rate of growth. | Can I see that example? Is the number exact? |
| “The proof has a gap.” | One step still needs a reason. The claim could be true or false. | What is the first unsupported step? |
| “The reduction works.” | Solving a second problem as specified would solve the first. | Can we actually solve the second one, and at what cost? |
| “We reproduced the baseline.” | We got the expected result using the reference method. | How does the new method compare on the same input? |
| “The search was inconclusive.” | The work so far cannot settle the question. | Did we run out of time, lack data or find conflicting evidence? |
| “The claim passed internal review.” | A reviewer accepted the stated argument within its limits. | What did they check? What remains unverified? |
| “No prior work found.” | The sources checked so far did not contain a match. | Where did we look, and what could we have missed? |
| “Blocked pending owner approval.” | The agent needs a decision from the person responsible for the project. | What are my options, costs and the consequence of waiting? |

## Symbols

Read a formula aloud one piece at a time. **∀ x ∈ S, ∃ y ∈ S with y ≥ x** reads “For each x in the set S, there is a y in S at least as big as x.” Choosing y equal to x works. If we change ≥ to >, it fails for the largest member of {1, 2, 3}.

| Symbol | Say it this way |
| --- | --- |
| =, ≠, ≈ | Equals, differs from, is approximately equal to. |
| <, >, ≤, ≥ | Less than, greater than, at most, at least. The last two allow equality. |
| ±, ×, ÷ | Plus or minus, times, divided by. A centered dot or adjacent letters can also mean multiplication. |
| x², xⁿ, √x | x squared, x to the power n, square root of x. For example, 3² = 9 and √9 = 3. |
| a₁, a₂, … | First item, second item, and so on. The small lower number is an **index**. Some lists start at 0. |
| {1, 2}, ∅, ∈, ∉ | A set containing 1 and 2, the empty set, belongs to, does not belong to. |
| ⊆, ∪, ∩ | Is a subset of, union (in either or both), intersection (in both). |
| ℕ, ℤ, ℚ, ℝ, ℂ | Natural numbers, integers, rational numbers, real numbers, complex numbers. Check whether the author includes 0 in ℕ. |
| ∀, ∃, ∃! | For every, there exists at least one, there exists exactly one. |
| ¬, ∧, ∨ | Not, and, or. Mathematical “or” usually allows both. |
| ⇒, ⇔ | Implies, if and only if. The second promises both directions. |
| Σ, ∏ | Add the listed terms, multiply the listed terms. The limits tell you where to start and stop. |
| n!, ∞ | Factorial (4! = 4 × 3 × 2 × 1), infinity (no finite end). |
| ⌊x⌋, ⌈x⌉ | Round down, round up to an integer. For 2.4 these give 2 and 3. |
| ∣x∣, ∣S∣ | Absolute value of a number, or number of members of a finite set. Context tells you which. |

## Numbers and patterns

| Term | Meaning and example |
| --- | --- |
| Integer | A whole number, its negative, or zero. Fractions like ½ are excluded. |
| Rational / irrational | A rational number is a ratio of integers with a nonzero bottom number. An irrational number, like √2, cannot be written that way. |
| Real / complex | A real number lies on the number line. A complex number has the form a + bi for real a and b, where i² = −1. |
| Absolute value | Distance from zero. Both −4 and 4 have absolute value 4. |
| Factor / multiple | 3 is a factor of 12 because 3 × 4 = 12. That makes 12 a multiple of 3. |
| Prime / composite | A prime is an integer greater than 1 with exactly two positive factors, 1 and itself. A composite has more. The number 1 is neither. |
| Parity | Whether an integer is even or odd. Adding two odd numbers gives even parity. |
| Modulo / congruent | Compare remainders after division. 17 and 2 are congruent modulo 5 because each leaves remainder 2. |
| Ratio / percentage | A comparison by division. Three successes in four tries gives 3/4, or 75 out of 100, written 75%. |
| Exponent / logarithm | An exponent specifies a power. A logarithm asks which exponent produces a number. Since 2³ = 8, log₂ 8 = 3. |
| Sequence / series | An ordered list, and the sum of its terms. The sequence 1, 3, 5 starts a series 1 + 3 + 5 + … |
| Set / subset / cardinality | A collection without repeated members, a selection of its members, and the number of members. {a, b} has cardinality two. |
| Permutation / combination | In a permutation order matters. AB and BA are different orders but the same choice of two letters. |

## Functions and shapes

| Term | Meaning and example |
| --- | --- |
| Variable / constant / parameter | A quantity allowed to vary, a fixed value, and a setting held fixed for one problem but adjustable between problems. In y = ax + 2, x can vary while a is a chosen parameter. |
| Expression / equation / inequality | A calculation like 2x + 1, a statement of equality like 2x + 1 = 7, or a comparison like 2x + 1 < 7. |
| Function / map | A rule assigning exactly one output to each allowed input. If f(x) = 2x, then f(3) = 6. |
| Domain / range | The allowed inputs and the outputs actually reached. Squaring real numbers never gives a negative output. |
| Linear / polynomial | A linear expression like 3x scales with x. A polynomial adds terms with nonnegative whole powers, like 3x² + x + 4. |
| Root / solution | A root makes a function zero. A solution meets all the stated conditions. Both 2 and −2 solve x² = 4. |
| Minimum / maximum / optimum | Smallest value, largest value, or best allowed value for a chosen goal. Several choices can tie. |
| Bound | A guaranteed limit. An upper bound of 10 means at most 10. A lower bound of 4 means at least 4. Neither has to be reached. |
| Limit / convergence | A limit is a value approached arbitrarily closely. The sequence 1, ½, ⅓, … converges to 0 without reaching it. |
| Derivative / integral | A derivative measures local change, like speed from position. A definite integral adds up contributions over an interval, like distance from speed over time. |
| Geometry / dimension | Geometry studies shape, size and position. A point on a plane needs two coordinates, so the plane has two dimensions. |
| Vector / matrix | A vector can be a list of coordinates such as (2, 3). A matrix is a rectangular table of entries, often used to transform vectors. |
| Graph / vertex / edge | A graph can mean a plot of a function. In network problems it means points (vertices) joined by links (edges), like towns and roads. |
| Path / cycle / tree | A path follows links from point to point. A cycle closes a loop. A tree is a connected network with no cycles. |

## Logic and proof

| Term | Meaning and example |
| --- | --- |
| Definition / axiom | A definition fixes what a word means. An axiom is a starting rule accepted in a particular mathematical system. |
| Claim / proposition | A statement that can be true or false. In a paper, “Proposition” often labels a proved result. Check the lab's evidence status. |
| Conjecture / open problem | A conjecture is a proposed answer awaiting proof or refutation. An open problem is an unsettled question. An internal gap alone cannot establish that nobody has solved it. |
| Assumption / hypothesis / premise | Something taken as given for an argument. A hypothesis can also mean an idea being tested. |
| Scope / model | The cases covered and the rules used to describe them. “Every positive integer” excludes zero and negatives. |
| Quantifier | A word like “every” or “some.” Everyone owns a book does not imply one book is owned by everyone. |
| Unique / existence | Existence means at least one works. Unique existence means exactly one works. |
| Implication / converse | “Divisible by 4 implies even.” The converse reverses it. The number 6 defeats the converse. |
| Necessary / sufficient | Being even is necessary for divisibility by 4. Divisibility by 4 is sufficient for being even. |
| Equivalence / iff | Each statement implies the other. “If and only if” is often shortened to “iff.” Both statements might still be unsettled. |
| Proof / theorem | A proof explains why a statement follows from its assumptions in every covered case. A theorem is a result established by proof. |
| Lemma / corollary | A lemma is a supporting result used in a proof. A corollary follows readily from an established result. |
| Derivation | A sequence of justified steps from known facts to a conclusion. |
| Witness / counterexample | A witness is a specific object showing something is possible. A counterexample is a witness that breaks a claim. One even prime, 2, refutes “all primes are odd.” |
| Induction | Prove a starting case and prove that each case implies the next. As with dominoes, both the start and the link matter. |
| Telescoping | Neighboring terms cancel, leaving just the ends. For example, (9 − 4) + (4 − 1) reduces to 9 − 1. |
| Contradiction | Show that assuming the opposite of the goal leads to an impossibility, such as a number being both even and odd. |
| Construction / constructive proof | A way to make the object whose existence is claimed. A proof of existence may leave finding the object difficult. |
| Invariant | Something that stays true as a process repeats. Swapping two cards preserves the set of cards. |
| Injective / surjective / bijective | A map is injective if different inputs give different outputs. It is surjective if it reaches every intended output. A bijection does both, pairing the two sets exactly. |
| Generalization / special case | A wider claim or a narrower instance. Proving a rule for squares alone leaves other rectangles open. |
| Obstruction / gap | An obstruction explains why a route fails or faces a limit. A gap is a step that still needs support. Either may leave other approaches available. |

## Chance and data

| Term | Meaning and example |
| --- | --- |
| Probability | A measure of chance between 0 and 1. A fair coin has probability ½ of landing heads on each toss. |
| Distribution | How probabilities are spread over possible outcomes. A fair die gives each face probability 1/6. |
| Independent / correlated | For independent events, learning that one occurred leaves the other's chance unchanged. Correlation measures a relationship between quantities. It alone cannot tell us what caused what. |
| Sample / population | The cases examined and the whole group of interest. A sample can miss rare or difficult cases. |
| Mean / median | The arithmetic mean adds the values and divides by their count. The median is the middle value after sorting, averaging the middle two for an even count. For 1, 2, 9 the mean is 4 and median is 2. |
| Expected value | An average weighted by probability. A fair die has expected value 3.5 even though it never rolls 3.5. |
| Variance / standard deviation | Variance measures the average squared distance from the mean. Its square root, the standard deviation, measures spread in the original units. |
| Bias | A systematic tendency to miss in one direction. Testing only easy cases can make a method look faster than it is on typical inputs. |
| Statistical significance | How surprising the data would be under a specified reference model, judged against a chosen cutoff. A small effect can be statistically significant and still matter little in practice. |

## Computing and tests

| Term | Meaning and example |
| --- | --- |
| Algorithm / heuristic | An algorithm gives precise steps. A heuristic is a useful strategy that may lack a guarantee of success or quality. |
| Deterministic / randomized | A deterministic method follows the same path from the same inputs and starting state. A randomized method also draws random choices. A **seed** can let you repeat those choices. |
| Complexity / asymptotic | Complexity describes resources such as time or memory. Asymptotic analysis asks how they grow as inputs become large. |
| Big O, Ω, Θ | O gives an eventual upper growth bound, Ω a lower one, Θ both, up to constant factors. O(n²) alone gives no time in seconds. |
| Polynomial / exponential time | A polynomial time bound might grow like n³. An exponential cost like 2ⁿ doubles for each extra input unit. A polynomial can still be impractical. |
| Worst case / average case | The hardest allowed input of a given size, or the average over a stated way of choosing inputs of that size. |
| Reduction | A translation that lets an answer to one problem solve another. Check the direction, allowed inputs and the cost of translating both ways. |
| Decision / search / counting | Ask “Does a solution exist?”, “Can we find one?” or “How many are there?” These tasks can have very different costs. |
| Boolean / SAT | Boolean values are true or false. Satisfiability (SAT) asks whether some choices make a whole logical formula true. Each successful choice is a satisfying assignment. |
| P / NP / NP-complete | P covers yes/no problems solvable in polynomial time. In NP, a yes answer has a short certificate checkable in polynomial time. An NP-complete problem belongs to NP and every NP problem can be reduced to it in polynomial time. |
| Baseline / benchmark | The reference method or result, and a defined workload for comparison. Ask whether setup and checking costs were counted for both. |
| Input / output / instance | What you give a method, what it returns, and one specific case of the problem. Sorting [3, 1] is an instance with output [1, 3]. |
| Control / calibration | A control has an expected outcome. Calibration checks that the test accepts a known success and catches a known error. |
| Oracle | A trusted reference answer or a hypothetical helper. A slow exhaustive search can serve as a small-case oracle. A hypothetical helper may be impossible to build. |
| Falsifier / adversarial case | A result that would disprove a claim, or a case chosen to expose a weak point. A failed attempt to disprove something leaves the proof question open. |
| Boundary case / separating example | A case at a limit, like an empty list, or a case where two predictions disagree. |
| Finite evidence / exhaustive check | Evidence from a limited set of cases, or a check of every case in a defined set. Exhausting a finite set can settle a claim about that set. Extending it to all sizes needs an argument. |
| Held-back / prospective | Held-back cases were hidden during development. Prospective evaluation sets the rules before collecting new results. |
| Replay / reproduction | Rerunning recorded steps and comparing results. Replaying the same code can repeat the same mistake. |
| Regression / timeout | A formerly passing case now fails, or the run hit its time limit. A timeout alone says nothing about whether the claim is true. |
| CPU time / elapsed time | Processor work versus time on the clock. Two processors working for a minute each can use two CPU minutes in one elapsed minute. |

## Review and publication

| Term | Meaning and example |
| --- | --- |
| Informal proof / proof sketch | An informal proof is written for human readers and can be complete. A sketch gives the main idea and may omit essential details. |
| Formal verification / Lean | A proof checker such as Lean checks a precisely encoded statement against definitions and assumptions. Ask which parts were checked and whether the statement matches the intended claim. |
| Declaration / semantic correspondence | A declaration names something in a formal proof, such as a theorem. Semantic correspondence means the encoded statement says what the author intended. A checker could accept a statement about positive numbers even though the question also included zero. |
| Mathematical significance | What a finding helps someone understand or do. A simpler way to explain an old result can be significant even when the conclusion is familiar. |
| Teach-back | An optional way to learn. Explain the idea in your own words and ask the agent to spot a missing assumption or give a small example. |
| Independent review / blind review | A separate reviewer challenges the work. In this lab, blind review starts with the question and allowed inputs before the proposed argument is revealed. Shared models or sources may still lead to shared errors. |
| Intake / disclosure | Intake records what a reviewer initially saw. Disclosure gives them the fixed proof after their own attempt is saved. Project intake instead records the owner's starting choices. |
| Verdict / scorecard | The reviewer's decision and ratings with reasons. Acceptance covers the specific version and scope reviewed. A score is not a probability of truth. |
| Signed review / fingerprint | A digital signature helps check which key signed the record and whether it changed. A fingerprint identifies the key. Neither proves the mathematics. |
| Peer review | Assessment by other specialists, often arranged by a journal or conference. A lab's internal review is a separate step. |
| Literature / primary source | Existing writing on the question, and the original paper, data or code behind a specific claim. |
| Preprint / manuscript | A preprint is a publicly shared version of a paper, often before journal review. A manuscript is the written paper, possibly still private. |
| Prior work / novelty / priority | What others already established, what this result adds, and who established it first. Independent rediscovery can be correct while adding little new mathematics. |
| Attribution / provenance | Who deserves credit, and where an idea, file or result came from. |
| Discovery brief / coverage log | A summary of relevant findings and a record of what was searched, when, and what could not be checked. |
| Citation / reference | A pointer to a source and the details needed to find it. Ask which exact passage supports the claim. |

## Running the lab

| Term | What the agent is doing |
| --- | --- |
| Owner / primary directive | The owner chooses the main question, spending limits and permissions. The directive is the exact question or goal they approved. |
| Research request / founding search | A broad topic and the first survey to help the owner choose a precise question. A recommendation still needs the owner's choice. |
| Playbook / roadmap | The project's working rules and the sequence of decisions ahead. |
| Investigation / card | One bounded question with a test, owner, budget and reason to stop. A closed card may record a failure. |
| Lane / side board | A lane is a stream of work. The main lane pursues the goal. The side board tracks other leads and when they might become useful. |
| Lab Orchestrator / research lead | The orchestrator coordinates assignments when authorized. The main lead combines results into shared records. The exploratory lead manages side work. See the [session roster](research/session-roster.md). |
| Dispatch / mandate | Assigning work, and the permission that says who can assign what, for how long and within which limits. |
| Budget / review reserve | Limits on time, computation, storage or spending, with part set aside for checking the result. |
| Freeze / fixed inputs | Record the question, assumptions and test before seeing results. A later change gets its own record. |
| Gate / stopping rule | A condition for moving forward, or a condition that ends an attempt. “Stop on the first wrong answer” is a stopping rule. |
| Disposition / go or no-go | The recorded decision about what happens next. The lab can accept a result and still decide against spending more time on it. |
| Integration / transfer | Adding reviewed work to the shared records, or proposing that another project or lane try using a finding. A transfer proposal needs a test in the new setting. |
| Checkpoint / closeout / handoff | A moment to reconsider direction, a record of how one attempt ended, and the information the next person needs to resume. |
| Continue / pivot / park | Keep the approach, try a different approach, or set it aside until a stated condition changes. |
| Blocked / on hold | Something specific prevents progress, or work is deliberately paused. Ask who can restart it and what they need. |
| Registry / dependency | The indexed record of research, and a link showing that one result relies on another. A correction may require checking everything built on it. |
| Mathematical / strategic / objective progress | What we learned, which choice changed, and what we can now do toward the main goal. Ruling out one method may change the plan while the goal stays open. |

## Agents and files

| Term | What it means |
| --- | --- |
| Agent / model / tool | The agent carries out an assignment. The model generates responses. Tools let the agent do things like run a calculation or read a file. |
| Specialist / subagent | A specialist focuses on a role, such as testing. A subagent is another agent assigned a smaller task. Several agents can share the same model and blind spots. |
| Approval / escalation | Asking permission for an action beyond the current authority or tool access. Ask which action, why it is needed, what it might change and whether there is a safer option. |
| Prompt / session / turn | Instructions for the agent, the conversation where it works, and one request with the work that follows it. A thread ID or turn ID identifies the record. |
| Context / token | Context is the information available to the model for a response. Tokens are pieces of text used to measure how much it reads or writes. |
| Reasoning effort / renewal | An effort setting guides how much model work to spend. Renewal moves a role to a fresh session using saved records. Explanation level is a separate choice about wording. |
| Artifact / evidence / log | A file produced during work, the material supporting a conclusion, and a record of what happened. A file can exist even when a run failed. |
| Git / repository / remote | Git tracks changes. A repository is the project and its saved history. A remote is a linked copy, often hosted online. |
| Branch / checkout / worktree | A branch is a line of development. A checkout is the version open in a folder. A separate worktree lets another researcher work in parallel without editing the same files. |
| Commit / base / fixed subject | A commit is a saved snapshot with an ID. The base is the starting snapshot. The fixed subject is the exact version under review. |
| Push / pull request (PR) / merge | Send saved changes to a remote, propose changes for review, or combine changes. A push can share work before anyone approves a merge. |
| Hash / digest / manifest | A hash or digest is a short value computed from data to detect changes. A manifest lists files and often their expected digests. |
| JSON / script / command | JSON is a text format for named settings, like `project.json`. A script is a saved program. A command tells the computer to run it. |

When a paper uses a word differently, ask for the definition **in that paper** and an example where the difference matters.
