
import json
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = PROJECT_DIR / "build" / "extracted_syllabus.json"
OUTPUT_FILE = PROJECT_DIR / "prolog" / "generated_facts.pl"


def quote_prolog(value):
    """Safely format a string as a Prolog atom."""
    value = str(value).replace("\\", "\\\\").replace("'", "\\'")
    return f"'{value}'"


def main():
    if not INPUT_FILE.is_file():
        print("Error: extracted JSON not found.")
        print("Run extract_syllabus.py first.")
        return

    data = json.loads(INPUT_FILE.read_text(encoding="utf-8"))

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    facts = []

    def add_fact(predicate, *values):
        if all(value is not None and str(value).strip() for value in values):
            args = ", ".join(quote_prolog(value) for value in values)
            facts.append(f"{predicate}({args}).")

    add_fact("course", data.get("course_code"), data.get("course_name"))
    add_fact("teacher", data.get("professor"), data.get("course_code"))
    add_fact("class_days", data.get("course_code"), data.get("class_days"))
    add_fact("class_time", data.get("course_code"), data.get("class_time"))
    add_fact("classroom", data.get("course_code"), data.get("classroom"))
    add_fact("office", data.get("professor"), data.get("office"))
    add_fact("office_days", data.get("professor"), data.get("office_days"))
    add_fact("office_hours", data.get("professor"), data.get("office_hours"))

    OUTPUT_FILE.write_text(
        "\n".join(facts) + "\n",
        encoding="utf-8",
    )

    print(f"Generated {len(facts)} Prolog facts:")
    print(OUTPUT_FILE.read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
