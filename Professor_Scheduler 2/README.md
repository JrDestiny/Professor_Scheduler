# Professor Scheduling and Syllabus Q&A System

A course project combining **C**, **Python**, and **Prolog** to organize professor schedules and answer questions about syllabus information.

## Components

- **C scheduler:** Reads a course schedule CSV and a faculty CSV, organizes teaching schedules and office hours, and uses modular source files.
- **Static library:** `build/libschedule.a` contains the compiled `model`, `parser`, `scheduler`, and `output` modules. The Makefile links it with `main.o` to build `build/scheduler`.
- **Python extractor:** `tools/extract_syllabus.py` reads `.docx` or text-based `.pdf` syllabi and writes `build/extracted_syllabus.json`.
- **Prolog Q&A:** `tools/generate_facts.py` converts extracted information into `prolog/generated_facts.pl`; `tools/query_knowledge.py` uses rules in `prolog/knowledge_base.pl` to answer supported questions.

## Requirements

- GCC and Make
- Python 3
- SWI-Prolog

On macOS, install SWI-Prolog and set up the Python environment:

```bash
brew install swi-prolog
python3 -m venv .venv
source .venv/bin/activate
python -m pip install python-docx pymupdf pyswip
```

## Commands

Run these from the project root. Replace example filenames with your own.

| Command | Purpose |
|---|---|
| `make` | Compile the C scheduler and static library |
| `make run SYLLABUS_CSV=data/syllabus.csv FACULTY_CSV=data/faculty.csv` | Run the C scheduler with two CSV files |
| `make extract SYLLABUS="data/your_syllabus.pdf"` | Extract syllabus fields into JSON |
| `make facts SYLLABUS="data/your_syllabus.pdf"` | Extract fields and generate Prolog facts |
| `make query SYLLABUS="data/your_syllabus.pdf"` | Launch the question-answering interface |
| `make pipeline SYLLABUS="data/your_syllabus.pdf"` | Build C and generate Prolog facts |
| `make clean` | Remove generated build files and facts |
| `make help` | Show available commands |

## Makefile Dependencies

`build/scheduler` depends on `build/main.o` and `build/libschedule.a`. The library depends on `model.o`, `parser.o`, `scheduler.o`, and `output.o`, each compiled from its corresponding C source. Make rebuilds targets when dependencies change. The `facts` target runs `extract` first; `query` runs `facts` first.

## Current Limitations

- Syllabus extraction is format-dependent; missing or incorrectly identified fields require review.
- Scanned PDFs are not supported without OCR.
- The extractor processes **one syllabus at a time** and overwrites its JSON output.
- The C scheduler still takes CSV files; the JSON/Prolog workflow is not yet directly connected to it.
- Questions are limited to patterns supported by the Python query script.

## Planned Improvements

Support multiple syllabi, validate extracted fields, and connect the extracted course data to the C scheduler.
