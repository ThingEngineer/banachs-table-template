# Pull up a chair

A first contribution can be a small counterexample, a missing citation, a clearer definition, or an independent replay. Read RESEARCH_STATUS.md to find the active question. If you have an idea, describe what would change if it were true and which case you could check. Ask the investigation owner before duplicating an ongoing attempt or reading a proposed proof assigned for blind review.

## Work on a branch

New projects start locally. The owner chooses whether and where to host a shared remote. In a hosted project, fork it if you lack write access. In the commands below, BASE means the shared repository's remote name (often origin for collaborators or upstream for a fork); replace it with the actual name from git remote -v.

1. Start with a clean working copy. Run `git fetch BASE` and `git switch -c research/short-question BASE/main`. In a local-only project, branch from the approved commit instead.
2. Put one question or repair on the branch. Name the investigation, record the base commit and keep evidence with the result. Commit under your own identity. Record anyone who contributed ideas, examples, software or review, including work received offline.
3. Run `python3 scripts/check_setup.py`, `python3 scripts/check_calibration.py` and the card's scientific replay. Include the actual outcomes and any missing checks.
4. When ready to share, push the topic branch to your writable remote and open a PR against the shared main branch. Give the fixed subject commit, exact claim, inputs, replay commands, limits and contribution credits. A local-only team can use the same PR form in a review file and integrate the branch locally.

## Review and integrate

A maintainer checks scope and credits. For a scientific claim, a fresh reviewer checks the fixed subject and records the evidence and verdict. When practical, give the reviewer a statement-only assignment before exposing the author's proof in a PR. A reviewer can accept code or documentation while leaving the mathematical claim open. The Main Research Lead integrates shared records and links the PR, reviewed commit and resulting claim. Preserve individual contribution links and co-author credits across squash merges.

## Resolve conflicts without losing research

On the topic branch, start clean, fetch the shared branch and run `git merge BASE/main`. If Git stops, use `git status` and `git diff --cc` to identify the competing edits. Compare assumptions and results with both owners. Keep competing propositions under distinct IDs. Preserve immutable evidence files and give new runs their own paths. For duplicate IDs, update references alongside the records. The Main Research Lead reconciles the shared registry.

Edit the files, run the relevant replays and inspect `git diff --check`. Stage each resolved path with `git add <path>`, inspect `git diff --cached` and finish with `git merge --continue`. To return to the pre-merge state while the merge is pending, use `git merge --abort`. Report the new head in the PR. Obtain re-review of any changed mathematical content or evidence before merging. A clean textual merge can still change the meaning of a theorem.

## Credit follows the work

In the existing contribution note, distinguish people's work from AI assistance. For example, “A student suggested the boundary case. An AI assistant wrote the enumeration script. The student checked the smallest case by hand.” Link the evidence for the actual roles and checks. Respect the project's privacy and attribution agreements.

For every paper candidate, keep a contribution record with each person's Git handle or other agreed identifier, preferred publication name, the contribution, its PR or evidence link, and which part of the paper uses it. Include counterexamples, decisive questions, experiments, software, proofs and corrections. Invite contributors to correct omissions and confirm how they want to be identified. A person may use several accounts; an automated account may represent work by several people.

The project's commitment is to include each consenting contributor whose work led to a paper by name in that paper. At manuscript handoff, propose the author list and contribution statement with those people. Agree on byline, order, acknowledgments, responsibility for the final text and any venue requirements before submission. Record the decision and unresolved credit questions. A PR reviewer should be able to trace a contribution after a branch is deleted or a project combines with another one.
