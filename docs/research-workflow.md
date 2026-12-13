# Banach’s Table

A playbook for AI-assisted mathematical research

Joshua Campbell (ThingEngineer) · 13 December 2026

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

## A reusable AGENTS.md

The template includes these instructions at its root. Adapt the links as the lab evolves. Keep standing instructions here and the details of each investigation in its own brief.

> **New lab setup.** When the owner asks to start a lab, follow docs/agent-setup.md and use prompts/01-launch.md in the new project. Resume existing work from the saved intake. Skip initialization during template maintenance.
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

**Check the reviewer’s intake.** Give a fresh reviewer the statement and permitted premises. The responsible lead checks the actual assignment, visible context and reads. Freeze the independent challenge before disclosing the fixed subject and proposed records. Qualify an exposed attempt and replace the blind reviewer. Verify the signed verdict and scorecard, replay decisive evidence at integration, and archive the reviewer once its obligations are discharged.

## Choose the next test

Freeze a claim, its closest known result and the decision each possible outcome changes. Start with the cheapest discriminating test. Reserve review time. Give a fresh reviewer the statement before disclosure where feasible and record shared code, assumptions and tools. A failed test can return work for repair within budget. Either lane can trigger assessment while the other continues.

Run scripts/check_calibration.py to see a small counting oracle reject a faulty boundary case. Then calibrate the project-specific scientific checker with a known result and a plausible false variant. For experiments, compare with a tiny independent oracle, exercise boundary cases and preserve minimized counterexamples. For a constructive problem, search only when an exact evaluator can verify the witness. For a conjectured pattern, reserve cases that distinguish competing explanations. For a high-value formal lemma, check its translation back into ordinary mathematics before investing in proof search.

## Research rights and publication

The MIT License covers the template, including its scripts, prompts and guide. Keep the copyright and permission notices with copies or substantial portions. Citing Banach’s Table in a paper is optional.

Independently created research can have separate terms. For example, a lab can release its checking code under MIT while keeping its manuscript private. At setup, confirm rights and restrictions with contributors. Record credit, visibility, licensing and release authority in PLAYBOOK.md. Keep unresolved work private and describe approved terms in the project README.

## Working at a shared table

Follow CONTRIBUTING.md for topic branches, pull requests, scientific re-review and merge conflicts. Trace each paper contribution from the person and PR to the result it supports. Confirm names, credit and responsibilities with the contributors before submission.

## Evaluate a change in methods

Pilot the execution prompt on held-back true, false and previously solved questions with matched budgets and blind grading. Then measure new investigations prospectively. Count failures, time to an accepted decision, total cost, reviewer minutes and errors later reopened. Track time to an expert-readable publication packet and the expert's verdict separately. A claim of superior performance needs a defined domain, a matched expert comparison and independent judgment of mathematical interest. Use protocols/evaluation.md and templates/workflow-trial.md.

## Reusable prompts

Use 1 once, 2 at founding and major refreshes, 3 per card and 4 for publication candidates. Start 5 before delegating dispatch and resume it at closeout. Find all five in prompts/.

### 1. Main Research Lead — launch a lab

> Project name: [name]
> Primary directive, if already chosen: [text or leave blank]
> Research request, if the directive is undecided: [text or leave blank]
> Founding budget: [elapsed time, compute, storage, spending]
>
> Name this session "[Project] — Main Research Lead". Use the fields above or project.json. If both research fields are filled or both are blank, confirm the mode. Inspect the checkout and local changes. Read README.md, LICENSE and AGENTS.md. Propose a bounded founding search and setup plan. After approval, record intake, run setup checks and commit before assigning worktrees.
>
> Ask who owns each output, what may be shared, which licenses or restrictions apply, how to credit contributors and who approves publication. Record decisions in PLAYBOOK.md. Keep unresolved work private. Preserve the template’s MIT notice and document research terms separately in README.md. Never assume MIT applies to new research.
>
> Preserve a declared directive verbatim. For an open request, survey the field first. Offer two or three feasible directives or explain why fewer qualify. Compare prior results, obstacles, baselines, value, limits and costs. Recommend one and record the options. Wait for the owner’s choice before adopting a directive or starting an investigation.
>
> Name the founding specialist "[Project] — Literature & Foundations". Give it the committed base, budget and stopping rule. Inspect original papers, recent discoveries, corrections, neighboring methods, proofs, datasets, code and benchmarks as relevant. Follow citations back to foundations and forward to contrary results. Log dates, queries, gaps, versions and exact assumptions. Once the directive is settled, focus the review on it and reuse the landscape evidence. Return the closest theorem, a case it settles, the smallest meaningful case left open, and a plausible failure when an assumption is removed.
>
> Save the dated brief under research/discoveries/. Fill PLAYBOOK.md with the selected directive, evidence-linked obstacles, competing approaches, choice and reversal condition, baseline, resources, stages, evidence standards and review gates. Update project.json, the roadmap, status and handoff. Commit this checkpoint. Have a fresh session follow the README from a clean checkout and identify the next action and approval owner. Fix gaps and replay. Present the playbook and baseline for approval. Before original investigation, calibrate the scientific checker on a known result and a plausible false variant with expected decisions frozen. Record both outcomes. Submit one bounded card for approval.
>
> Follow research/session-roster.md. Use isolated worktrees and confirm assignments. Integrate shared records. Give "[Project] — Exploratory Research Lead" its own board and budget for approved side work. Open a fresh "[Project] — Independent Review · [card ID]" for each significant claim. Identify the integration owner. Follow CONTRIBUTING.md for branches, PRs, conflicts and paper credit.
>
> In research/session-roster.md record who dispatches, limits, lane gates, closeout evidence and renewal triggers. The human may delegate to one "[Project] — Lab Orchestrator" using prompt 5. Specify reasoning effort and review time per assignment.

### 2. Literature Watch — assess recent discoveries

> Name this session "[Project] — Literature Watch". Read the objective, active obstacles, dependencies, side board, founding literature brief and previous coverage log. Build on that record. At the start of each major cycle, scan relevant primary literature across the preceding 24 months, prioritizing the last 90 days. Set a time and selection cap before searching. Include neighboring fields when a specific method could transfer.
>
> For each credible lead, inspect the original paper or artifact. Record author, date, version, source, exact statement, assumptions, publication status and corrections. Compare it with what the lab already knows. Identify the affected claim or side lead, the proposed transfer, a reason it could fail and one falsifiable check. Flag changed premises and trace their downstream claims.
>
> Return a short ranked brief and dated coverage log, including gaps, inaccessible sources and negative searches. Send proposed updates to the Main Research Lead and flag changed assumptions for the Lab Orchestrator or human dispatcher. Leave application to the assigned specialist. An empty shortlist is a valid outcome.
>
> Between major scans, refresh changed sources, terms and dependencies. Match definitions with the closest prior result and attempt to derive the proposed claim. Record the derivation or its first missing implication.

### 3. Research leads — investigate one approved question

> Resume “[Project] — Main Research Lead” for main work or “[Project] — Exploratory Research Lead” for side work. Use [base commit] and [approved question and budget] for the assigned lane only. Read the playbook, linked dependencies, previous attempts and current handoff. State the exact claim, the closest known result and which decision a proof, counterexample or prior derivation would change. Record the cheapest test that distinguishes the leading explanations. Reserve time for review.
>
> Name each specialist “[Project] — [Session]” using research/session-roster.md. Give fixed inputs and separate working copies. Literature & Foundations checks assumptions. Computational Experiments seeks counterexamples while Proof Development tackles the weakest step. Use Formal Verification for stable statements with practical replay. Give a fresh “[Project] — Independent Review · [card ID]” the statement, definitions and permitted sources before disclosing the argument.
>
> On disagreement, preserve both outputs, isolate the smallest disputed instance or implication, and test the definitions. On success, record the exact scope and dependencies. On a stop, save the witness, prior theorem or precise gap. Charge failed attempts and review. Record the reviewed outcome in your lane, flag affected claims and preserve leads with reopening conditions. Propose one next decision. Only the Main Research Lead integrates shared records. Send transfer proposals from the side board with evidence and a test.
>
> Use templates/investigation.md and protocols/testing.md. Pick a search method only if its feedback can change a decision. Consult protocols/evaluation.md for a workflow pilot. Propose evidence updates to the Main Research Lead and review affected dependencies before promotion.
>
> Follow CONTRIBUTING.md for the review branch and PR. Trace contributions to individual people and the exact result.
>
> Before dispatch consult the roster and direction checkpoint. For a stalled lemma, translate it into another field and test a small separating example. Follow protocols/review.md for both phases. Inspect the actual context and reads, freeze the blind challenge before disclosure, then obtain the signed report and scorecard on the fixed subject. Verify signatures and replay at integration. Return the tested closeout to the Lab Orchestrator or human dispatcher.

### 4. Publication Planning — screen candidates

> Name this session "[Project] — Publication Planning". On the first pass inventory main, side, parked and closed work. Then screen substantive handoffs and changes since the last screened commits. Inspect proofs, experiments, negative results and independent reviews. Group related claims into coherent paper candidates.
>
> When a claim survives serious challenge, open templates/publication.md. Record its narrowest supported statement, significance, evidence commit, replay command and exact review or formal scope. Align the closest primary theorem's assumptions and try the derivation. Identify the first new step, contrary evidence and open priority questions.
>
> Trace contributions from PRs and offline work to people. Invite corrections and confirm credit under CONTRIBUTING.md. For outside feedback, record the precise question, contact status and replies in the handoff or side board. Obtain authorization before outreach. Route a prior theorem or counterexample through discovery and review while other work continues.
>
> Return a dated shortlist, overlaps and one decisive next check per candidate. Recommend review, owner consideration for drafting, parking with a reopening condition, or closure. Record the commits even on an empty pass. Track time to an expert-readable packet and later expert disposition separately. If commissioned, name a separate evaluation “[topic] · Result Assessment” or “[topic] · Manuscript Readiness”. Drafting and submission need separate approval.

### 5. Lab Orchestrator — steer the research lanes

> Resume "[Project] — Lab Orchestrator" or use that name if starting it for the first time. Check the roster before creating a successor. Read the owner's mandate, research/session-roster.md and protocols/sessions.md. Identify the sole dispatch holder, exact goal, remaining limits and dispatch gate. In advisory mode recommend goals to the human. With standing approval, dispatch within its terms through the Main Research Lead and Exploratory Research Lead. Escalate expansion to the human.
>
> Track each assigned thread and turn. On a wait timeout keep monitoring. On a wait_threads error use read_thread for each affected thread for the remainder of that turn. Check the exact turn and status about every 30 seconds. Back off on read failure and keep the last confirmed state. Confirm completion or an attention request before acting. Never duplicate an assignment in response to a monitoring error.
>
> Assess either substantive handoff as it arrives. Read the actual turns, signed verdict, fixed and integrated commits, review, discovery brief, side board and evidence. Replay decisive checks and report what you verified. Under a paired-lane mandate wait for both signed closeouts before the next dispatch. Record each lane's decision, current roster count and budget separately.
>
> Start from [primary objective]. Explain what is proved, tested or conjectured, what prior work supplies, and which obstacle changed. Check corrections and cross-lane transfers. Refer mature results to Publication Planning. Give parked work a concrete reopening condition.
>
> Before each dispatch check the renewal triggers. Once per five-card block obtain a specialist's independent direction proposal through the lane lead before disclosing yours. At the checkpoint cite the five decisions, compare continuing, changing approach and parking, and record the deciding test. Apply the roster and dispatch transfer procedure in protocols/sessions.md. Preserve a single dispatch holder.
>
> For each justified goal name one question, fixed model and base, owner, budget including review, falsification and literature checks, required evidence and finish trigger. Keep a paste-ready /goal under 4,000 characters. Put extra detail in a tracked brief accessible to its recipient. Confirm acknowledgments and record exact turn IDs. If the mandate expires or a gate fails, record who must act next.
