"""Check project intake, starter files, evidence paths and dependency records."""
import json
from pathlib import Path
import sys

# Isolated Python omits the script directory from the module search path.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from explanation_level import saved_level

root = Path(__file__).resolve().parents[1]
def check(condition, message):
    if not condition:
        sys.exit(message)

for path in ("README.md", "AGENTS.md", "GLOSSARY.md", "PLAYBOOK.md", "RESEARCH_STATUS.md", "HANDOFF.md",
             "research/roadmap.md", "templates/investigation.md", "templates/publication.md",
             "docs/research-workflow.md", "docs/research-workflow.pdf"):
    check((root / path).is_file(), f"Missing {path}")
intake = json.loads((root / "project.json").read_text())
try:
    level = saved_level(intake)
except ValueError as error:
    sys.exit(str(error))
keys = ["name", "budget", "directive", "research_request", "selected_directive"]
check(all(isinstance(intake.get(k), str) for k in keys), "Invalid intake fields")
if any(intake[k].strip() for k in keys):
    check(intake["name"].strip() and intake["budget"].strip(), "Missing name or budget")
    check(bool(intake["directive"].strip()) != bool(intake["research_request"].strip()),
          "Choose one founding mode")
    mode = "declared directive" if intake["directive"].strip() else "research request"
else:
    mode = "blank template"
ids = set()
groups = {}
for group in ("claims", "investigations", "dependencies", "discoveries"):
    records = json.loads((root / "registry" / (group + ".json")).read_text())
    check(isinstance(records, list), f"Expected array in {group}")
    groups[group] = records
    for record in records:
        check(isinstance(record, dict), f"Invalid record in {group}")
        key = record.get("id")
        check(isinstance(key, str) and key.strip() and key not in ids, f"Invalid or duplicate ID: {key}")
        ids.add(key)
        check(record.get("statement") or record.get("description"), f"Missing description: {key}")
        check(isinstance(record.get("evidence"), list), f"Missing evidence list: {key}")
        for ref in record["evidence"]:
            check(isinstance(ref, str) and not Path(ref).is_absolute(), f"Invalid evidence: {key}")
            target = (root / ref).resolve()
            check(root in target.parents and target.is_file(), f"Missing or external evidence: {ref}")
claims = {item["id"] for item in groups["claims"]}
for edge in groups["dependencies"]:
    check(all(edge.get(k) in claims for k in ("premise", "conclusion")), f"Unknown claim: {edge['id']}")
print(f"Setup checks passed ({mode}).")
print("Explanation level:", level)
