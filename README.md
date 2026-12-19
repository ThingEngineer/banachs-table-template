# Banach’s Table

An AI-assisted research lab template for people who bring different methods to the same mathematical question. The name pairs the shared problem table associated with Stefan Banach with the engineering spirit of Tesla City. See the [community concept](docs/community-concept.md) and [contributor guide](CONTRIBUTING.md).

Use this local Git repository to start an independent research project. It includes operating instructions, empty records, five session prompts, and the [illustrated guide](docs/research-workflow.pdf). Read or edit the [Markdown guide](docs/research-workflow.md).

New to research? The [glossary](GLOSSARY.md) translates common updates, explains math symbols and shows what agents mean by words like “witness,” “review” and “handoff.”

## Research philosophy

The purpose of mathematical research is to advance knowledge and understanding. A single example that explains why a promising shortcut fails can save another researcher weeks of work. Every lab inherits the [research philosophy in the playbook](PLAYBOOK.md#research-philosophy). Start with a question you can investigate with the time and tools you have.

## Choose an explanation level

Tell the agent **“Set this project's explanation level to plain.”** This changes the saved default for updates, decisions and results. Say **“Explain just this one like I’m five”** for a single answer. [Compare the same finding at all five levels](GLOSSARY.md#explanation-levels).

| Level | What to expect |
| --- | --- |
| `eli5` | Everyday words, one small example and one idea at a time. |
| `plain` (default) | The result and why it matters, with unfamiliar terms explained. |
| `guided` | A step-by-step explanation that introduces the math and symbols as you go. |
| `technical` | Standard notation, key steps and assumptions for a reader familiar with the subject. |
| `expert` | A concise mathematical statement, proof idea, scope and unresolved steps. |

The setting lives in [project.json](project.json) as `"explanation_level": "plain"`. It applies to this project copy. It changes wording only. Proofs, checks, budgets and permissions stay the same.

For optional AI tutoring, try **“Walk me through one small example. Let me explain it back, then ask me one question about where the argument could fail.”** You can skip this or stop at any time. It never holds up research or publication.

To check the setting yourself, run `python3 scripts/explanation_level.py` from the project folder. To change it, run `python3 scripts/explanation_level.py guided`, replacing `guided` with your choice. The command updates the local file. It does not commit or share it.

## Set up with an AI agent

Paste this message into an AI agent that can run Git and Python on your computer. Add any details you already know, such as your research question, project name, folder, budget or explanation level.

```text
Set up a new research lab for me using https://github.com/ThingEngineer/banachs-table-template
Read AGENTS.md and follow docs/agent-setup.md. Ask for missing details, create the
project, run the checks and start the Main Research Lead. Keep my work local and
private. Show me the founding research plan for approval before starting the search.
```

A broad topic is enough. For example, “Survey graph coloring and help me choose a question” starts a research request. If you already know the exact question, tell the agent to use it as your primary directive. If you used GitHub’s **Use this template**, give the agent your new repository or checkout too.

The [agent setup instructions](docs/agent-setup.md) cover both paths. You should get a project folder, a verified local commit and a proposal for the first research session.

## Create a project

For **manual setup**, use Git and Python 3.9 or later. Configure a local Git author identity before starting. From the template root, run **one** of the commands below. Replace the example text, budget and destination. The destination must be new, under an existing directory outside any Git checkout. The command clones the committed template, removes its remote and commits your intake locally.

```sh
python3 scripts/new_project.py ../my-lab --name "My Lab" --directive "The specific question I want to pursue" --budget "Two hours for founding research, local compute only"
```

```sh
python3 scripts/new_project.py ../my-lab --name "My Lab" --request "Survey this area and identify a worthwhile open question" --budget "Two hours for the landscape review, local compute only"
```

Add `--explanation-level guided` to either command to choose a level at creation. Otherwise the project inherits the template setting.

Open the new directory as a project. Start the Main Research Lead with [the launch prompt](prompts/01-launch.md). Use the intake in project.json or fill the prompt's fields directly. In request mode the owner selects the directive after seeing the research options. For a shared Git bundle, first run `git clone research-lab-template.bundle research-lab-template` and enter that folder.

## Reproduce setup

From the project root run `python3 scripts/check_setup.py` and `git status --short --branch`. Expected on a fresh project: the checker identifies the selected mode and Git reports a clean branch. A fresh session repeats these checks at the recorded commit and retrieves the next action and approval owner from [the handoff](HANDOFF.md). Record its actual outputs. Separately calibrate the scientific method on an approved true case and false variant.

## Continue the work

Read [session entry](AGENTS.md), [playbook](PLAYBOOK.md), [roadmap](research/roadmap.md), [current status](RESEARCH_STATUS.md) and [handoff](HANDOFF.md). Use the [session roster](research/session-roster.md) for names and responsibilities.

| Prompt | Session | When to use it |
| --- | --- | --- |
| [1 · Launch](prompts/01-launch.md) | Main Research Lead | Set up the lab with Literature & Foundations. |
| [2 · Survey](prompts/02-discovery.md) | Literature Watch | Check for relevant results and corrections. |
| [3 · Investigate](prompts/03-investigate.md) | Main Research Lead or Exploratory Research Lead | Resume the assigned lead for one approved card. |
| [4 · Assess](prompts/04-publication.md) | Publication Planning | Look for potential papers across both lanes. |
| [5 · Steer](prompts/05-progress.md) | Lab Orchestrator | Start before delegated dispatch and reuse at closeout. The human retains dispatch in advisory mode. |

Shared protocols and research card templates are under protocols/ and templates/. Start the publication record as soon as a claim survives serious challenge.

When a proof stalls, use [Choosing a mathematical technique](protocols/mathematical-techniques.md) to find a test that could change the next decision. Try giving a method free help, changing one assumption or turning a counterexample into a new construction. Record the prediction on the [investigation card](templates/investigation.md). At the five-card checkpoint, distinguish what the lab established, which choice changed and what it can now do toward the original goal.

For a workflow comparison, use the [practice questions](docs/trial-questions.md) and keep the [grader's key](docs/trial-key.md) separate. Run `python3 scripts/check_techniques.py` to replay finite examples. Use unseen tasks for an actual comparison.

Run `python3 scripts/check_calibration.py` for a synthetic example of a checker catching a boundary error. Project-specific scientific calibration still requires two controls chosen for the actual research method. See [testing](protocols/testing.md), [workflow evaluation](protocols/evaluation.md), and the [trial worksheet](templates/workflow-trial.md).

For editorial updates, edit the prose in docs/research-workflow.md and the individual files in prompts/. With ReportLab installed, `python3 scripts/render_guide.py` refreshes the embedded prompt copies and exports the PDF. The diagram has a Mermaid representation in the guide and a drawing in the renderer; update both when changing the architecture.

For ongoing projects consult the [session operating protocol](protocols/sessions.md) and [session roster](research/session-roster.md) before monitoring, dispatch or transfer.

## License and research ownership

Template copyright © 2026 Joshua Campbell (ThingEngineer).

The [MIT License](LICENSE) covers the Banach’s Table template, including its code, prompts, documentation and forms. Keep the copyright and permission notices in copies or substantial portions of the template. Citing Banach’s Table in a paper is welcome and optional.

Using the template does not automatically license independently created proofs, manuscripts, datasets or code under MIT. You can keep research private. Before sharing, confirm who holds the rights, check contributor agreements and third-party restrictions, and state which terms apply to each output.

Record ownership, credit and release decisions in the [playbook](PLAYBOOK.md). When adapting this README, retain the template notice and describe the terms for your own materials separately.
