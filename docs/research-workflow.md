# Banach’s Table

A playbook for AI-assisted mathematical research

Joshua Campbell (ThingEngineer)

**The purpose of mathematical research is to advance knowledge and understanding.** We measure progress by the understanding and possibilities our work creates. See the research philosophy in PLAYBOOK.md.

The human owner chooses the question and decides who can assign work. With that authority, the Lab Orchestrator assigns each lead a bounded investigation, called a card. The Main Research Lead tackles the primary question. The Exploratory Research Lead follows promising side results on a separate budget. Each lead returns evidence for independent review.

```mermaid
flowchart TD
    H[Human owner] -->|Scope and mandate| P[Lab Orchestrator]
    D[Literature Watch] -->|Sources and corrections| P
    P --> M[Main Research Lead]
    P --> S[Exploratory Research Lead]
    M --> R[Independent Review]
    S --> R
    R -->|Repair| O[Originating lead]
    O -->|Resubmit| R
    R --> C[Signed closeouts and replay]
    C -->|Dispatch gate and roster check| P
    C --> U[Publication Planning]
    U -->|Inquiry or draft decision| H
```

## The Main Research Lead and specialist sessions

The Main Research Lead integrates shared records. For each assignment, specify the question, owner, base commit, inputs, budget, stopping rule and evidence. Each specialist acknowledges the work and uses a separate worktree. Choose low reasoning effort for mechanical checks, medium for implementation and source checks, and high for difficult proofs or challenges.

| Child session | Assignment | What it returns |
| --- | --- | --- |
| Literature & Foundations | Check primary sources and map the assumptions behind the claim. | Closest known result, dependencies and the gap worth investigating. |
| Computational Experiments | Freeze inputs and baselines. Seek counterexamples using independent methods. | Reproduction commands, raw results, costs and limits of the test. |
| Proof Development | State the conjecture precisely. Try competing arguments and identify the weakest step. | A proof, a counterexample or the first unresolved lemma. |
| Formal Verification | Compare the intended claim with its formal statement. Check definitions, axioms and a pinned build. | Exact theorem checked, assumptions and replay record. |
| Independent Review | Start fresh on a fixed commit. Derive or replay decisive steps before reading the proposed argument where practical. | Findings, evidence and a decision on whether the claim can advance. |

## Start a new project

Choose a lab name, a local folder and a budget for the first search. Give an exact question as your **primary directive** or describe a topic as a **research request**. With a request, you choose the directive after the literature survey.

### Set up with an AI agent

Paste this into an agent that can run Git and Python on your computer. Add any details you already know. If you used GitHub’s **Use this template**, include your new repository or folder.

```text
Set up a new research lab for me using https://github.com/ThingEngineer/banachs-table-template
Read AGENTS.md and follow docs/agent-setup.md. Ask for missing details, create the
project, run the checks and start the Main Research Lead. Keep my work local and
private. Show me the founding research plan for approval before starting the search.
```

The agent asks for missing details, sets up your project and reports the folder, commit and check results. It waits for your approval before searching and keeps your work local. If setup stops, point the agent at the same folder to resume.

### Set up manually

From a clean template checkout, follow the README to run scripts/new_project.py with a new folder outside Git, --name, --budget and either --directive or --request. Open the new folder and give prompt 1 to the Main Research Lead. If the agent already started this session, continue there.

## Starter repository map

- **README.md and AGENTS.md** cover setup and session rules. **docs/agent-setup.md** guides the agent through setup and recovery. **project.json** stores the intake.
- **PLAYBOOK.md and research/roadmap.md** explain the methods, stages and decision points.
- **RESEARCH_STATUS.md and HANDOFF.md** record findings, open questions, evidence and the next action.
- **protocols/ and prompts/** contain the operating rules and five research session prompts.
- **research/** holds literature briefs, investigations and the roster. The Exploratory Research Lead maintains a separate board and branch.
- **registry/** links claims, dependencies, investigations and discoveries to evidence by stable ID.
- **experiments/, verification/ and reviews/** preserve raw runs, checks and independent assessments.
- **scripts/check_setup.py** checks the project records. **scripts/check_calibration.py** tests the example checker against known cases and a deliberate error.

## Check setup from a fresh session

Give a second session the repository and checkpoint commit. From a clean copy, have it follow the README, run both checks and read HANDOFF.md. It should reproduce the results and identify the question or pending choice, next action and decision owner without chat history. Record the commit, commands and outcomes. Fix any gaps and repeat the check.

## How to read a research update

“The conjecture failed on a boundary case. We parked the approach pending a revised hypothesis.”

Imagine the proposed rule was “Every prime number is odd.” A prime has exactly two positive factors. The smallest prime, 2, has just those two factors, 1 and 2. It is even. That one example settles the original claim.

The team set the approach aside. A useful next question is “What if we only consider primes greater than 2?” Every even integer greater than 2 has at least three positive factors (1, 2 and itself), so the narrower rule works. Whether that helps you depends on whether your problem still needs to cover 2.

### Choose an explanation level

Tell the agent “Set this project's explanation level to guided.” To try a different style without saving it, say “Explain just this answer like I’m five.” These choices change the wording. The team still owes you the same checks, limits and uncertainties.

| Setting | What to expect | Example |
| --- | --- | --- |
| eli5 | Everyday words and small steps. | Two breaks our rule. We can split two toys into two equal piles with none left over. That makes two even. |
| plain (default) | The result first, with unfamiliar terms explained. | The rule fails because 2 is both prime and even. A single exception is enough. |
| guided | Step-by-step reasoning with new terms introduced as needed. | A counterexample is a case that breaks a rule. The number 2 has exactly two positive factors, so it is prime. It is even, so it is a counterexample. |
| technical | Key assumptions and standard mathematical language. | The universal claim fails at 2. Every larger even integer has a proper divisor greater than 1. |
| expert | A compact statement and argument. | The unique even prime is 2. For k > 1 integral, 2k is composite. |

### Look up a term or change the default

Open GLOSSARY.md in the project folder. Use Find to look up words like “conjecture,” “bound” or “signed review.” Ask the agent to show the smallest example and explain what the answer changes for your project.

The saved choice is explanation_level in project.json. From the project folder, run python3 scripts/explanation_level.py to read it. Add the desired level to change it, as in python3 scripts/explanation_level.py guided. For a new lab, scripts/new_project.py accepts --explanation-level guided.

### What can someone else use?

A prime search can keep 2 and skip every larger even number because each has 2 as an extra factor. Try that rule on 2 through 10. It leaves 2, 3, 5, 7 and 9. Since 9 = 3 × 3, the shortcut can eliminate some candidates but cannot certify all the survivors.

For optional AI tutoring, try “Let me explain why we kept 2. Then ask me why 9 matters.” You can skip the exercise without affecting research, review or publication.

## A reusable AGENTS.md

The template includes these instructions at its root. Adapt the links as the lab evolves. Keep standing instructions here and the details of each investigation in its own brief.

> **Research philosophy.** Keep the philosophy in PLAYBOOK.md. Explain what others can learn or reuse, including informative failures. Use existing records and reserve detailed explanations for significant findings and paper candidates.
>
> **New lab setup.** When the owner asks to start a lab, follow docs/agent-setup.md and use prompts/01-launch.md in the new project. Resume existing work from the saved intake. Skip initialization during template maintenance.
>
> **Explain research to the reader.** Read explanation_level from project.json and use the examples in GLOSSARY.md. Default to plain. Adapt updates and decisions while preserving assumptions, uncertainty and exact evidence. Honor one-time requests without changing the saved preference.
>
> **Start or resume.** Read the primary objective, roadmap, current status, latest handoff and approved goal. Check the branch, commit, local changes, relevant claims and reviews. Follow the research, discovery, verification and review protocols for the authorized stage.
>
> **Work within the assignment.** Confirm your role, fixed inputs, budget and stopping rule. Preserve local work. Specialists work in isolated copies and propose updates. The Main Research Lead integrates shared records. Continue through routine handoffs within the approved goal. Seek owner approval for expansion, new spending or external publication.
>
> **Test what matters.** At each major cycle, refresh the dated discovery brief and coverage log. Trace corrections to dependent claims. Reproduce a baseline, then freeze the question, comparison and falsifier before testing. Distinguish finite evidence from proof. Preserve failures and unknowns. Have a fresh reviewer check significant claims at a fixed commit.
>
> **Leave a resumable record.** Record the tested commit, commands, evidence, costs, review status, first unresolved step and one next action. Save promising side leads on the side board with their evidence and reopening condition.
>
> **Keep goals usable.** For a goal field with a 4,000-character limit, count the complete paste-ready text before handing it over. If it runs long, commit the detailed brief in the receiving session's branch. Put its path and commit in the short goal, alongside the objective, budget and finishing condition. Check that the receiving session can read it.

> **Monitor and renew.** Use the names in research/session-roster.md. Read protocols/sessions.md before dispatch. Verify the assigned turn and its evidence before acting.

## Keep useful work visible

The **Exploratory Research Lead** records each lead’s origin, evidence and review status. When parking a lead, specify what would reopen it. To propose a transfer, send the Main Research Lead a test that could show whether the finding helps answer the primary question.

**Literature Watch** checks new papers and corrections for effects on current work. **Publication Planning** screens the lab’s own results, including parked work, and groups candidates for the owner. Drafting and outreach require separate approval.

**Research Strategy Audit** looks for blind spots in the choice of problems and methods. **Research Methods & Documentation** keeps the template and guide current. Neither role assigns research.

## How sessions run

The human owner can retain dispatch or delegate it to one **Lab Orchestrator**. In advisory mode the Lab Orchestrator recommends goals and the human assigns them. The Main Research Lead assigns specialists. The Exploratory Research Lead maintains a separate checkout and board. Each card reserves review time and expires at closeout.

**Name sessions consistently.** Use “[Project] — [Session]” and keep rotation suffixes. Start a fresh “[Project] — Independent Review · [card ID]” per subject. For one-off work use “[topic] · Result Assessment” or “[topic] · Manuscript Readiness”.

**Check both lanes.** In a paired run the Lab Orchestrator checks each signed closeout as it arrives and replays decisive evidence. Wait for both assigned turns to finish and both closeouts to pass before sending the next pair.

**Choose direction every five cards.** Count signed cards separately by lane. Once per block ask an existing specialist, through the lane lead, for an independent proposal before revealing the Lab Orchestrator’s route. At the checkpoint compare continuing, a different technical approach and parking. Cite the five decisions, weakest missing step, decisive test and reopening condition.

**Renew from evidence.** At a series change, after five signed cards with the same roster, or after repeated context loss, hold the affected lane at closeout. Preserve its worktrees. Record predecessor and successor IDs, verify acknowledgment and discharge pending obligations before archiving. Review the Lab Orchestrator when both lanes close and five main cards have closed since its rotation, or earlier if it loses a constraint. Verify its successor's goal, first monitoring action and schedules before completing a transfer.

**Monitor the assigned turn.** A normal wait timeout continues the watch. After a wait tool error, read the affected threads directly for the rest of that turn, about 30 seconds apart while active. Back off if a read fails. Act on confirmed completion or an attention request. Record the mandate, live turns, counters and transfers in research/session-roster.md. Full procedures are in protocols/sessions.md.

**Help readers check the proof.** During drafting or revision, give a significant proof one bounded simplification pass. Recheck changes and dependencies. For formal work connect the central steps to named declarations, assumptions, verified scope and gaps. Explain why the encoded statement captures the intended claim.

**Check the reviewer’s intake.** Give a fresh reviewer the statement and permitted premises. The responsible lead checks the actual assignment, visible context and reads. Freeze the independent challenge before disclosing the fixed subject and proposed records. Qualify an exposed attempt and replace the blind reviewer. Verify the signed verdict and scorecard, replay decisive evidence at integration, and archive the reviewer once its obligations are discharged.

## Choose the next test

Freeze a claim, its closest known result and the decision each possible outcome changes. Start with the cheapest discriminating test. Reserve review time. Give a fresh reviewer the statement before disclosure where feasible and record shared code, assumptions and tools. A failed test can return work for repair within budget. Either lane can trigger assessment while the other continues.

Run scripts/check_calibration.py to see a small counting oracle reject a faulty boundary case. Then calibrate the project-specific scientific checker with a known result and a plausible false variant. For experiments, compare with a tiny independent oracle, exercise boundary cases and preserve minimized counterexamples. For a constructive problem, search only when an exact evaluator can verify the witness. For a conjectured pattern, reserve cases that distinguish competing explanations. For a high-value formal lemma, check its translation back into ordinary mathematics before investing in proof search.

**When a proof stalls**, choose a worked example in protocols/mathematical-techniques.md. If two entries tie for the maximum, discarding one preserves the largest value but may lose a required index. What must the proof preserve? Change one assumption and try to separate the two claims. Before optimizing a method, give it free help and ask whether even that version could reach the target.

**Once the method is clear**, search by its mechanism using public terms. Challenge borrowed lemmas on intermediate states. After blind review compare constructions, flag unclear steps and assess usefulness. Review stronger versions separately.

**At the five-card checkpoint**, grant all reviewed results with their stated costs and assumptions. What can the lab now do toward its original goal? Separate mathematical findings, changes of strategy and concrete progress toward the objective. Name the remaining obstacle.

## Research rights and publication

The MIT License covers the template, including its scripts, prompts and guide. Keep the copyright and permission notices with copies or substantial portions. Citing Banach’s Table in a paper is optional.

Independently created research can have separate terms. For example, a lab can release its checking code under MIT while keeping its manuscript private. At setup, confirm rights and restrictions with contributors. Record credit, visibility, licensing and release authority in PLAYBOOK.md. Keep unresolved work private and describe approved terms in the project README.

## Working at a shared table

Group related findings in one paper. Refresh primary sources before publication. Credit inherited ideas, adaptations and rediscoveries separately from new steps. Follow CONTRIBUTING.md to trace human contributions and confirm credit. Disclose AI roles, resources and actual checks.

## Evaluate a change in methods

Practice with docs/trial-questions.md and a separate grader using docs/trial-key.md. Run scripts/check_techniques.py to check the finite examples. Reserve unseen cases for evaluation.

Pilot the execution prompt on held-back true, false and previously solved questions with matched budgets and blind grading. Then measure new investigations prospectively. Count failures, time to an accepted decision, total cost, reviewer minutes and errors later reopened. Track time to an expert-readable publication packet and the expert's verdict separately. A claim of superior performance needs a defined domain, a matched expert comparison and independent judgment of mathematical interest. Use protocols/evaluation.md and templates/workflow-trial.md.

## Reusable prompts

Use 1 once, 2 at founding and major refreshes, 3 per card and 4 for publication candidates. Start 5 before delegating dispatch and resume it at closeout. Find all five in prompts/.

### 1. Main Research Lead — launch a lab

> Project name: [name]
> Primary directive, if already chosen: [text or leave blank]
> Research request, if the directive is undecided: [text or leave blank]
> Founding budget: [elapsed time, compute, storage, spending]
>
> Use the explanation_level in project.json for owner updates. See GLOSSARY.md. Default to plain. Preserve the setting when recording intake.
>
> Start "[Project] — Main Research Lead". Use the fields above or project.json. Confirm the mode if both research fields are filled or both empty. Check local changes. Read README.md, LICENSE, AGENTS.md and the research philosophy in PLAYBOOK.md. Propose a bounded founding search and setup plan. After approval, record intake, run setup checks and commit before assigning worktrees.
>
> Ask who owns each output, what may be shared, which licenses or restrictions apply, how to credit contributors and who approves publication. Record decisions in PLAYBOOK.md. Keep unresolved work private. Preserve the template’s MIT notice and document research terms separately in README.md. Never assume MIT applies to new research.
>
> Preserve a declared directive verbatim. For an open request, survey the field first. Offer two or three feasible directives or explain why fewer qualify. Compare prior results, obstacles, baselines, limits, costs and what each route could teach even if it fails. Recommend one and record the options. Wait for the owner’s choice before adopting a directive or starting an investigation.
>
> Give "[Project] — Literature & Foundations" the committed base, budget and stopping rule. Inspect original papers, recent discoveries, corrections, neighboring methods, proofs, datasets, code and benchmarks as relevant. Follow citations back to foundations and forward to contrary results. Log dates, queries, gaps, versions and exact assumptions. Refocus the survey on the chosen directive. Return the closest theorem, a case it settles, the smallest meaningful case left open, and a plausible failure when an assumption is removed.
>
> Save the dated brief under research/discoveries/. Keep the philosophy. Complete PLAYBOOK.md with the selected directive, evidence-linked obstacles, competing approaches, choice and reversal condition, baseline, resources, stages, evidence standards and review gates. Update project.json, the roadmap, status and handoff. Commit this checkpoint. Have a fresh session replay the README in a clean checkout and identify the next action and approver. Fix gaps and retest. Present the playbook and baseline for approval. Before original investigation, calibrate the scientific checker on a known result and a plausible false variant with expected decisions frozen. Record both outcomes. Submit one bounded card for approval.
>
> Follow research/session-roster.md. Use isolated worktrees and confirm assignments. Integrate shared records. Give "[Project] — Exploratory Research Lead" its own board and budget for approved side work. Open a fresh "[Project] — Independent Review · [card ID]" for each significant claim. Identify the integration owner. Follow CONTRIBUTING.md for branches, PRs, conflicts and paper credit.
>
> In research/session-roster.md record who dispatches, limits, lane gates, closeout evidence and renewal triggers. The human may delegate to one "[Project] — Lab Orchestrator" using prompt 5. Specify reasoning effort and review time per assignment.

### 2. Literature Watch — assess recent discoveries

> Use the explanation_level in project.json for owner updates. See GLOSSARY.md. Name this session "[Project] — Literature Watch". Read the objective, obstacles, dependencies, side board, founding brief and coverage log. Cap time and selections first. Each major cycle scan primary work from the last 24 months, emphasizing the last 90 days. Include neighboring fields for specific transfers.
>
> For each credible lead, inspect the original paper or artifact. Record author, date, version, source, exact statement, assumptions, publication status and corrections. Compare with lab knowledge. Name the affected claim or side lead, proposed transfer, failure mode and falsifiable test. Flag changed premises and trace their downstream claims.
>
> Return a short ranked brief and dated coverage log, including gaps, inaccessible sources and negative searches. Send proposed updates to the Main Research Lead and flag changed assumptions for the Lab Orchestrator or human dispatcher. Leave application to the assigned specialist. An empty shortlist is a valid outcome.
>
> Refresh changed sources and dependencies. Once the proof method emerges, search again within budget by mechanism, equivalent formulations and intermediate lemmas. Use permitted public terms only. Follow protocols/discovery.md. Match definitions and attempt the derivation. Distinguish inherited steps, adaptations, rediscoveries and potentially original work. Update credit.

### 3. Research leads — investigate one approved question

> Use the explanation_level in project.json for owner updates. See GLOSSARY.md. Resume “[Project] — Main Research Lead” or “[Project] — Exploratory Research Lead” for the assigned lane. Check the roster and direction checkpoint before dispatch. Use [base commit] and [approved question and budget]. Read the playbook, dependencies, past attempts and handoff. State the exact claim, closest result and decision changed by a proof, counterexample or prior derivation. Reserve review time.
>
> Use protocols/mathematical-techniques.md and protocols/testing.md. Freeze the cheapest decisive test in templates/investigation.md. Try free help before optimizing or change a quantifier. For a stalled lemma, bypass a premise, use the obstruction or recast it in another field. Test a small separating case.
>
> Name specialists “[Project] — [Session]” per research/session-roster.md. Give fixed inputs and separate copies. Literature & Foundations checks assumptions and repeats the comparison by proof method. Computational Experiments seeks counterexamples while Proof Development tackles the weakest step. Use Formal Verification for stable statements with practical replay. Link proof steps to declarations and checks.
>
> For significant proofs, make one bounded simplification pass during drafting or revision per protocols/research.md. Recheck changes and dependencies.
>
> Give a fresh “[Project] — Independent Review · [card ID]” the statement, definitions and permitted sources. Follow protocols/review.md. Inspect actual context and reads. Freeze the blind challenge before disclosure. Then challenge the key source lemma, compare derivations and save improvements for separate review. Obtain the signed report and scorecard on the fixed subject. Verify signatures and replay at integration.
>
> Keep both sides of disputes and test the smallest case. Record the verdict, scope, dependencies, insight, reusable steps, failures and remaining gap. Charge failures and review. Check affected claims before promotion. Only the Main Research Lead integrates shared records. Record when to reopen side leads. Include evidence and a test with each transfer.
>
> Follow CONTRIBUTING.md for branches, PRs and credit by person and result. Use protocols/evaluation.md for workflow pilots. Return the tested closeout and one proposed decision to the Lab Orchestrator or human dispatcher.

### 4. Publication Planning — screen candidates

> Use the explanation_level in project.json for owner updates. See GLOSSARY.md. Start "[Project] — Publication Planning". Inventory main, side, parked and closed work, then screen handoffs and changes since the last screened commits. Compare proofs, experiments, negative results and reviews. Group related results by the question they illuminate.
>
> For claims surviving serious challenge, use templates/publication.md. Explain the narrowest supported claim, its insight and significance. Link the commit, replay and review limits. Match primary sources’ assumptions and try the derivation. Flag contrary evidence and priority gaps. Refresh prior work before publication per protocols/discovery.md. If drafting is approved, follow protocols/research.md for any significant proof still due for simplification.
>
> Confirm individual credit for PRs and offline work per CONTRIBUTING.md. Invite corrections. Disclose human and AI roles, computation and actual checks. For optional outside feedback, log the question, contact status and replies in the handoff or side board. Obtain authorization before outreach. Route a prior theorem or counterexample through discovery and review while other work continues.
>
> Return a dated shortlist, overlaps and one decisive next check per candidate. Recommend review, owner consideration for drafting, parking with a reopening condition, or closure. Record commits even on empty passes. Track time to a readable packet and any later expert assessment separately. If commissioned, name a separate evaluation “[topic] · Result Assessment” or “[topic] · Manuscript Readiness”. Drafting and submission need separate approval.

### 5. Lab Orchestrator — steer the research lanes

> Use the explanation_level in project.json for owner updates. See GLOSSARY.md. Use "[Project] — Lab Orchestrator". Check research/session-roster.md before succession. Read protocols/sessions.md and the owner's mandate. Confirm the sole dispatcher, goal, limits and dispatch gate. In advisory mode recommend goals to the human. With standing approval dispatch through the two leads within its terms. Expansion needs human approval.
>
> Track exact threads and turns. Keep monitoring on timeout. After a wait_threads error use read_thread for each affected thread for the rest of the turn. Check the assigned turn about every 30 seconds. Back off on read failure and retain the last confirmed state. Confirm completion or an attention request before acting. Never redispatch on monitoring error.
>
> Assess either substantive handoff as it arrives. Read the actual turns, signed verdict, fixed and integrated commits, review, discovery brief, side board and evidence. Replay decisive checks and report what you verified. Under a paired-lane mandate wait for both signed closeouts before the next dispatch. Record each lane's decision, current roster count and budget separately.
>
> Start from [primary objective]. Distinguish proof, tests, conjectures and prior work. Check corrections and transfers. Refer mature results to Publication Planning. Give parked work a reopening condition.
>
> Check renewal before dispatch. Once per five-card block seek an independent specialist proposal through the lead before disclosing yours. Cite all five decisions at the checkpoint. Grant the reviewed results with their assumptions and costs. What can others now understand or do? Weigh mathematical, strategic and objective progress over paper, theorem or run counts. Name the remaining obstacle. Compare continuing, changing approach and parking. Record the deciding test. Follow the roster and transfer rules.
>
> For each justified goal name one question, fixed model and base, owner, budget including review, falsification and literature checks, required evidence and finish trigger. Keep a paste-ready /goal under 4,000 characters. Put extra detail in a tracked brief accessible to its recipient. Confirm acknowledgments and record exact turn IDs. If the mandate expires or a gate fails, record who must act next.
