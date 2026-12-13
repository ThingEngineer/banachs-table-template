"""Create a local project from the committed template, with no remote."""
import argparse
import json
from pathlib import Path
import subprocess

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("directory", type=Path)
parser.add_argument("--name", required=True)
mode = parser.add_mutually_exclusive_group(required=True)
mode.add_argument("--directive")
mode.add_argument("--request")
parser.add_argument("--budget", required=True)
args = parser.parse_args()
destination = args.directory.resolve()
source = Path(__file__).resolve().parents[1]
if any(json.loads((source / "project.json").read_text()).values()):
    parser.error("Start from a blank template checkout.")
if not all(s and s.strip() for s in [args.name, args.budget, args.directive or args.request]):
    parser.error("Supply a nonempty name, budget, and directive or request.")
if destination.exists() or not destination.parent.is_dir():
    parser.error("Choose a new directory under an existing parent.")
if subprocess.run(["git", "-C", str(destination.parent), "rev-parse", "--git-dir"],
                  capture_output=True).returncode == 0:
    parser.error("Choose a directory outside an existing repository.")
subprocess.run(["git", "clone", "--no-local", str(source), str(destination)], check=True)
def git(*args):
    subprocess.run(["git", "-C", str(destination), *args], check=True)
git("remote", "remove", "origin")
intake = dict(name=args.name, budget=args.budget, directive=args.directive or "",
              research_request=args.request or "", selected_directive="")
(destination / "project.json").write_text(json.dumps(intake, indent=2) + "\n")
git("add", "project.json")
git("commit", "-m", "Record founding intake")
print("Open this directory as a new project:", destination)
print("Start the Main Research Lead with prompts/01-launch.md. Its fields can come from project.json.")
