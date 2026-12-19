# Set up a research lab for the owner

Use this procedure when asked to set up Banach’s Table. Do the work in the owner’s environment. If you only have chat or a disposable workspace, explain what access is missing and offer a handoff to an agent with a persistent checkout. Only report steps you actually completed.

## 1. Collect the missing details

Read the request and any existing project intake first. Ask one short round of questions, skipping answers the owner already supplied.

- What should the lab be called, and where should it live? Suggest a safe folder outside other repositories if needed.
- Is there an exact primary directive, or should a literature survey help choose one? Preserve the owner’s wording in exactly one field. A broad topic goes in the research request. Leave the final selection open.
- What limits apply to the founding search? Offer a concrete starting budget, such as one hour, local computation and no paid services. Confirm the limits before using them.

Honor any requested [explanation level](../GLOSSARY.md#explanation-levels) immediately. The choices are `eli5`, `plain`, `guided`, `technical` and `expert`. Mention that the owner can change it later. If unspecified, keep the saved setting or use `plain` when absent. This optional preference never delays setup and does not count as research intake.

Keep the project local and private by default. Get explicit permission before hosting, pushing, sharing unpublished details, spending money or changing visibility. Never include private research in external searches without approval.

## 2. Choose the correct working copy

Check Git and Python 3.9 or later. Inspect the destination, including hidden files, Git status, remotes and `project.json` if present. Leave unrelated files and the upstream template untouched.

Use the owner’s Git identity. If a new repository would lack one, ask for their preferred name and email, create an empty directory and take the empty-folder path below. Set the identity locally after cloning. Never change global settings or assume the template author’s identity.

### New folder

Use a new destination under an existing parent outside any Git checkout. Clone the template into a separate temporary folder unless you already have a clean, blank checkout.

```sh
git clone https://github.com/ThingEngineer/banachs-table-template.git template
cd template
git rev-parse HEAD
python3 scripts/check_setup.py
```

Record the source revision. Proceed only if the checker reports `blank template`. Replace all example values below. Use `--directive` in place of `--request` for a fixed question. Pass each value as a separate argument without evaluating user text as shell code.

```sh
python3 scripts/new_project.py "/path/to/my-lab" --name "My Lab" --request "Survey graph coloring and propose questions" --budget "One hour, local compute, no paid services"
```

Append `--explanation-level guided` with the requested level in place of `guided` if provided. Otherwise the script inherits the template preference. Use the owner’s absolute destination path so the lab lives outside the temporary folder. The script removes the remote and commits the intake. Switch to the new project.

### Empty folder or owner-created GitHub copy

- **Empty folder outside Git.** Clone the template into it. Verify the remote points to the template, then run `git remote remove origin` before recording research details.
- **GitHub’s Use this template.** Open or clone the owner’s generated repository. Confirm it belongs to them and is distinct from the upstream template. Keep their remote. Do not push.

Record the starting commit. Require a clean checkout, a blank result from `python3 scripts/check_setup.py` and no prior research. Use a JSON writer to fill `name`, `budget` and exactly one of `directive` or `research_request` in `project.json`. Leave the unused field and `selected_directive` empty. Preserve `explanation_level` or set the owner's choice using `python3 scripts/explanation_level.py LEVEL`. Check the intake, stage only `project.json` and commit locally.

### Existing or interrupted setup

Compare the intake with the request and read `HANDOFF.md` and `RESEARCH_STATUS.md`. Resume a matching project at the first incomplete step. If a commit failed, inspect staged changes and finish only the verified intake. Never rerun creation over existing work. If the project, destination or changes are ambiguous, ask the owner before proceeding.

## 3. Verify the result and launch

From the project root run these checks.

```sh
python3 scripts/check_setup.py
python3 scripts/check_calibration.py
git status --short --branch
git remote
git rev-parse HEAD
```

Confirm the chosen mode, explanation level, exact intake, a clean new checkout and only the expected remotes. The synthetic check should accept 28 known cases and catch the false variant at zero. This tests the example checker only. If a check fails, preserve the evidence, resolve the cause within scope and rerun it.

Continue in the new project with [the launch prompt](../prompts/01-launch.md), using the saved intake. Name or resume “[Project] — Main Research Lead” where supported. If a fresh session is required, provide the folder and a ready-to-paste instruction to resume prompt 1 using `project.json`. Keep the human in charge of dispatch unless they delegate it.

Record the starting revision, checks, outcomes, next decision and owner in `HANDOFF.md`. Keep private details out of shared notes. Commit only the setup notes locally and recheck status. Report the folder, final commit, checks and remote status.

Preserve the [research philosophy](../PLAYBOOK.md#research-philosophy) when filling the playbook. Present a founding plan with sources, costs, stopping rule and what the owner could learn even if the first approach fails. Wait for approval before searching. In request mode, also wait for the owner to choose a directive after the survey. Continue through playbook creation and baseline review within the approved scope.
