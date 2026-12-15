"""Show or set how agents explain research to people in this project."""
import argparse
import json
from pathlib import Path

LEVELS = ("eli5", "plain", "guided", "technical", "expert")
DEFAULT = "plain"


def saved_level(project):
    level = project.get("explanation_level", DEFAULT)
    if level not in LEVELS:
        raise ValueError("Invalid explanation_level. Choose " + ", ".join(LEVELS) + ".")
    return level


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("level", choices=LEVELS, nargs="?",
                        help="Omit to show the current level. See GLOSSARY.md for examples.")
    args = parser.parse_args()
    path = Path(__file__).resolve().parents[1] / "project.json"
    project = json.loads(path.read_text(encoding="utf-8"))
    if args.level and project.get("explanation_level") != args.level:
        project["explanation_level"] = args.level
        path.write_text(json.dumps(project, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    try:
        print("Explanation level:", saved_level(project))
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
