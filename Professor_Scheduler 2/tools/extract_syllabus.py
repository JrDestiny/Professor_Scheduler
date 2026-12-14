"""Extract scheduling details from a DOCX syllabus.

Usage: python tools/extract_syllabus.py "data/example.docx"
       python tools/extract_syllabus.py "data/example.docx" --output build/result.json
"""
import argparse
import json
import re
from pathlib import Path

from docx import Document

PROJECT_DIR = Path(__file__).resolve().parent.parent
DEFAULT_OUTPUT = PROJECT_DIR / "build" / "extracted_syllabus.json"

LABELS = {
    "course_code": ["course code", "course number"],
    "course_name": ["course name", "course title"],
    "professor": ["instructor", "instructor name", "professor", "lecturer", "faculty"],
    "class_days": ["course days", "class days", "meeting days"],
    "class_time": ["course time", "class hours", "class time", "meeting time"],
    "classroom": ["class location", "classroom", "class room", "room", "location"],
    "office_hours": ["office hours", "student hours"],
    "office": ["office location", "office number", "office"],
}

# Recognize labels only when followed by a colon. This also handles multiple
# labels in one paragraph, such as "EMAIL: ... CLASS LOCATION: Online".
ALIAS_TO_FIELD = {
    alias: field for field, aliases in LABELS.items() for alias in aliases
}
ALL_LABELS = list(ALIAS_TO_FIELD) + ["email", "phone", "prerequisite", "prerequisites"]
LABEL_PATTERN = re.compile(
    r"(?<!\w)(" + "|".join(re.escape(x) for x in sorted(ALL_LABELS, key=len, reverse=True))
    + r")\s*:", re.IGNORECASE
)
CODE_PATTERN = re.compile(r"\b([A-Z]{2,6})\s*(\d{3,4}(?:\s*/\s*\d{3,4})?)\b", re.I)
DAY_PATTERN = re.compile(r"^(Mon(?:day)?|Tue(?:s(?:day)?)?|Wed(?:nesday)?|Thu(?:rs(?:day)?)?|Fri(?:day)?|Sat(?:urday)?|Sun(?:day)?)(?:\s*[/,&-]\s*(?:Mon(?:day)?|Tue(?:s(?:day)?)?|Wed(?:nesday)?|Thu(?:rs(?:day)?)?|Fri(?:day)?|Sat(?:urday)?|Sun(?:day)?))*\s*:\s*(.+)$", re.I)


def read_docx(path):
    """Read nonempty paragraphs and table rows from a Word file."""
    document = Document(path)
    lines = []
    for paragraph in document.paragraphs:
        text = " ".join(paragraph.text.split())
        if text:
            lines.append(text)
    for table in document.tables:
        for row in table.rows:
            cells = [" ".join(cell.text.split()) for cell in row.cells]
            cells = [cell for cell in cells if cell]
            if cells:
                lines.append(" | ".join(cells))
    return lines


def normalize_code(value):
    match = CODE_PATTERN.search(value)
    if not match:
        return None
    number = re.sub(r"\s+", "", match.group(2))
    return f"{match.group(1).upper()} {number}"


def extract_fields(lines):
    """Prefer explicit syllabus labels; use a heading fallback if needed."""
    result = {
        "course_code": None,
        "course_name": None,
        "professor": None,
        "class_days": None,
        "class_time": None,
        "classroom": None,
        "office_days": None,
        "office_hours": None,
        "office": None,
    }

    for line in lines:
        matches = list(LABEL_PATTERN.finditer(line))
        if not matches:
            continue
        for index, match in enumerate(matches):
            label = match.group(1).lower()
            field = ALIAS_TO_FIELD.get(label)
            if field is None or result[field] is not None:
                continue
            end = matches[index + 1].start() if index + 1 < len(matches) else len(line)
            value = line[match.end():end].strip(" \t|;,-")
            if not value:
                continue
            if field == "course_code":
                value = normalize_code(value)
            if value:
                result[field] = value

    # Fallback: recognize a course heading at the start of a line, but not
    # prerequisite statements or course codes mentioned in later prose.
    if not result["course_code"]:
        for line in lines[:50]:
            if "prerequisit" in line.lower() or "corequisit" in line.lower():
                continue
            match = CODE_PATTERN.match(line.strip())
            if match:
                result["course_code"] = normalize_code(match.group(0))
                remainder = line[match.end():].strip(" :-|")
                remainder = re.sub(r"^\(\d+\s*(?:credits?|cr|hours?)\)\s*", "", remainder, flags=re.I)
                if remainder and not result["course_name"]:
                    result["course_name"] = remainder
                break

    # Handle combined values like "Tue/Thursday: 9:30 AM to 10:45 AM".
    for field in ("class_time", "office_hours"):
        value = result[field]
        if not value:
            continue
        match = DAY_PATTERN.match(value)
        if match:
            day_field = "class_days" if field == "class_time" else "office_days"
            if not result[day_field]:
                result[day_field] = match.group(1)
            result[field] = match.group(2).strip()

    # A compact office-hours prefix such as "MTW ... && Th ...".
    if result["office_hours"] and not result["office_days"]:
        hours = result["office_hours"]
        days = []
        if re.search(r"\bMTW\b", hours, re.I):
            days.extend(["Mon", "Tue", "Wed"])
        if re.search(r"\bTh\b", hours, re.I):
            days.append("Thu")
        if days:
            result["office_days"] = "|".join(days)

    return result


def main():
    parser = argparse.ArgumentParser(description="Extract course information from a DOCX syllabus")
    parser.add_argument("syllabus", help="Path to a .docx syllabus")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT, help="JSON output path")
    args = parser.parse_args()

    input_file = Path(args.syllabus)
    if not input_file.is_file():
        parser.error(f"file not found: {input_file}")
    if input_file.suffix.lower() != ".docx":
        parser.error("only .docx files are supported")

    try:
        result = extract_fields(read_docx(input_file))
    except Exception as exc:
        parser.exit(1, f"Could not extract syllabus information: {exc}\n")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    print("\nExtracted syllabus information:")
    print(json.dumps(result, indent=2, ensure_ascii=False))
    print(f"\nSaved to: {args.output}")


if __name__ == "__main__":
    main()
