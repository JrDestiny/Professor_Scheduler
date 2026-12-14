
from pathlib import Path
from pyswip import Prolog

PROJECT_DIR = Path(__file__).resolve().parent.parent
FACTS_FILE = PROJECT_DIR / "prolog" / "generated_facts.pl"
RULES_FILE = PROJECT_DIR / "prolog" / "knowledge_base.pl"


def main():
    if not FACTS_FILE.exists():
        print("Error: generated_facts.pl was not found.")
        print("Run: python tools/generate_facts.py")
        return

    if not RULES_FILE.exists():
        print("Error: knowledge_base.pl was not found.")
        return

    prolog = Prolog()

    prolog.consult(str(FACTS_FILE))
    prolog.consult(str(RULES_FILE))

    print("\nProfessor Schedule Assistant")
    print("Ask about courses, instructors, classrooms, or office hours.")
    print("Type 'help' for examples or 'exit' to quit.")

    while True:
        question = input("\nYou: ").strip()

        if question.lower() in ("exit", "quit"):
            print("Assistant: Goodbye!")
            break

        if question.lower() == "help":
            print("Try these questions:")
            print("  Who teaches COSC 369?")
            print("  Where does COSC 369 meet?")
            print("  What days does COSC 369 meet?")
            print("  What time does COSC 369 meet?")
            print("  Where is Dr. Appolo Tankeh's office?")
            print("  What are Dr. Appolo Tankeh's office hours?")
            continue

        # Identify a course code in the question.
        import re

        course_match = re.search(
            r"\b([A-Za-z]{2,}\s*\d{3,4})\b",
            question,
        )

        if course_match:
            course = re.sub(
                r"\s+", " ", course_match.group(1).upper()
            )

            if "who teaches" in question.lower():
                results = list(
                    prolog.query(
                        "course_taught_by(Course, Professor)"
                    )
                )
                results = [
                    row for row in results
                    if row["Course"].upper() == course
                ]

                if results:
                    print("Assistant: " + ", ".join(
                        row["Professor"] for row in results
                    ))
                else:
                    print("Assistant: I couldn't find that course.")
                continue

            if "where" in question.lower() or "classroom" in question.lower():
                results = list(
                    prolog.query("room_for(Course, Room)")
                )
                results = [
                    row for row in results
                    if row["Course"].upper() == course
                ]

                if results:
                    print("Assistant: " + ", ".join(
                        row["Room"] for row in results
                    ))
                else:
                    print("Assistant: I couldn't find that classroom.")
                continue

            if "day" in question.lower() or "when" in question.lower():
                results = list(
                    prolog.query("days_for(Course, Days)")
                )
                results = [
                    row for row in results
                    if row["Course"].upper() == course
                ]

                if results:
                    print("Assistant: " + ", ".join(
                        row["Days"] for row in results
                    ))
                else:
                    print("Assistant: I couldn't find the class days.")
                continue

            if "time" in question.lower():
                results = list(
                    prolog.query("time_for(Course, Time)")
                )
                results = [
                    row for row in results
                    if row["Course"].upper() == course
                ]

                if results:
                    print("Assistant: " + ", ".join(
                        row["Time"] for row in results
                    ))
                else:
                    print("Assistant: I couldn't find the class time.")
                continue

        if "office hours" in question.lower():
            results = list(
                prolog.query(
                    "hours_for(Professor, Days, Time)"
                )
            )

            if results:
                for row in results:
                    print(
                        f"Assistant: {row['Professor']} has office hours "
                        f"{row['Days']}, {row['Time']}."
                    )
            else:
                print("Assistant: I couldn't find office hours.")
            continue

        if "office" in question.lower():
            results = list(
                prolog.query("office_for(Professor, Office)")
            )

            if results:
                for row in results:
                    print(
                        f"Assistant: {row['Professor']}'s office "
                        f"is {row['Office']}."
                    )
            else:
                print("Assistant: I couldn't find an office location.")
            continue

        print(
            "Assistant: I don't understand that question yet. "
            "Type 'help' for supported questions."
        )


if __name__ == "__main__":
    main()
