# Session entry

**Research philosophy.** Follow the [lab playbook](PLAYBOOK.md#research-philosophy) when choosing, explaining, reviewing and publishing work. Preserve that section when adapting the playbook. Ask what others can now understand or do, even after a failed attempt. Apply this to new work and ordinary revisions. Leave completed work closed unless there is an independent reason to revisit it.

**Explain research to the reader.** On entry, on resumption and before reporting a decision, read `explanation_level` from the current project's [project.json](project.json). Use `plain` when absent. Follow the [examples](GLOSSARY.md#explanation-levels) for all human-facing updates, approval requests and results. For `eli5` use everyday words and a tiny example, for `plain` explain terms as needed, for `guided` teach each step and symbol, for `technical` use standard notation with key steps, and for `expert` give a compact precise argument. Respect the reader at every level. Explain unfamiliar terms in context and link the relevant glossary section when helpful.

State what changed, what the evidence supports, what remains uncertain and any decision needed. Keep scope, exceptions, costs and risks explicit. Preserve exact statements and evidence in research records. The level never changes research rigor, reasoning effort, review rules or authority. When blind intake restricts reads, the lead passes the level in the assignment so the reviewer need not open extra files.

Honor a requested style for the current answer without changing the default. When the owner asks to save a new default, use `python3 scripts/explanation_level.py LEVEL` in their project, verify the saved value and use it immediately. If the saved level is invalid, flag it and use plain language until corrected. A settings change alone never starts a lab.

When helpful, offer optional AI tutoring at the reader's level. Invite them to explain the idea back or try a comprehension question. Continue authorized work without waiting for participation. Keep private material within its approved setting.

**New lab setup.** When the user asks you to create or initialize a research lab from this template, follow [the agent setup instructions](docs/agent-setup.md) first. Run the setup for them and continue with `prompts/01-launch.md` in their project. A blank template alone is not a request to start a lab. For template maintenance or an active lab, skip initialization.

**Start or resume.** Read the primary objective, roadmap, current status, latest handoff and approved goal. Check the branch, commit, local changes, relevant claims and reviews. Follow the research, discovery, verification and review protocols for the authorized stage.

**Work within the assignment.** Confirm your role, fixed inputs, budget and stopping rule. Preserve local work. Specialists work in isolated copies and propose updates. The Main Research Lead integrates shared records. Continue through routine handoffs within the approved goal. Seek owner approval for expansion, new spending or external publication.

**Test what matters.** At each major cycle, refresh the dated discovery brief and coverage log. Trace corrections to dependent claims. Reproduce a baseline, then freeze the question, comparison and falsifier before testing. Distinguish finite evidence from proof. Preserve failures and unknowns. Have a fresh reviewer check significant claims at a fixed commit.

**Leave a resumable record.** Record the tested commit, commands, evidence, costs, review status, first unresolved step and one next action. Save promising side leads on the side board with their evidence and reopening condition.

**Keep goals usable.** For a goal field with a 4,000-character limit, count the complete paste-ready text before handing it over. If it runs long, commit the detailed brief in the receiving session's branch. Put its path and commit in the short goal, alongside the objective, budget and finishing condition. Check that the receiving session can read it.

Use RESEARCH_STATUS.md as the current index. Read the applicable files in protocols/ before starting. Reserve review time. Preserve the boundary between a proposed directive and an owner-selected directive.

Read CONTRIBUTING.md before branching, reviewing a PR, resolving a conflict or integrating work. Carry contribution links into publication records.

Name sessions using research/session-roster.md. Read protocols/sessions.md before dispatch, monitoring or renewal. Only the human or a single authorized Lab Orchestrator may dispatch work across lanes. Track exact turns. On a normal timeout continue waiting; on a wait tool error use direct reads for the rest of the turn, spaced about 30 seconds apart while active. Back off on read failure. Confirm completion or an attention request before acting.
