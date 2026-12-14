
CC = gcc
AR = ar
PYTHON = .venv/bin/python

CFLAGS = -Wall -Wextra -std=c11 -Iheaders

BUILD = build
LIB = $(BUILD)/libschedule.a
PROGRAM = $(BUILD)/scheduler

LIB_OBJECTS = $(BUILD)/model.o \
              $(BUILD)/parser.o \
              $(BUILD)/scheduler.o \
              $(BUILD)/output.o

MAIN_OBJECT = $(BUILD)/main.o

SYLLABUS ?= data/syllabus.docx
FACTS = prolog/generated_facts.pl
EXTRACTED = $(BUILD)/extracted_syllabus.json

.PHONY: all clean run extract facts query pipeline help

all: $(PROGRAM)

$(BUILD):
	mkdir -p $(BUILD)

$(BUILD)/%.o: src/%.c | $(BUILD)
	$(CC) $(CFLAGS) -c $< -o $@

$(LIB): $(LIB_OBJECTS)
	$(AR) rcs $@ $^

$(PROGRAM): $(MAIN_OBJECT) $(LIB)
	$(CC) $(CFLAGS) $(MAIN_OBJECT) $(LIB) -o $@

run: $(PROGRAM)
	@if [ -z "$(SYLLABUS_CSV)" ] || [ -z "$(FACULTY_CSV)" ]; then \
		echo "Usage: make run SYLLABUS_CSV=data/syllabus.csv FACULTY_CSV=data/faculty.csv"; \
		exit 1; \
	fi
	./$(PROGRAM) "$(SYLLABUS_CSV)" "$(FACULTY_CSV)"

extract:
	@mkdir -p $(BUILD)
	$(PYTHON) tools/extract_syllabus.py "$(SYLLABUS)"

facts: extract
	$(PYTHON) tools/generate_facts.py

query: facts
	$(PYTHON) tools/query_knowledge.py

pipeline: $(PROGRAM) facts
	@echo "C scheduler compiled and Prolog facts generated."

clean:
	rm -rf $(BUILD)
	rm -f $(FACTS)

help:
	@echo "Available commands:"
	@echo "  make                  Compile the C scheduler"
	@echo "  make run SYLLABUS_CSV=... FACULTY_CSV=..."
	@echo "                        Run the C scheduler"
	@echo "  make extract SYLLABUS=..."
	@echo "                        Extract data from a DOCX or PDF syllabus"
	@echo "  make facts SYLLABUS=..."
	@echo "                        Extract syllabus and generate Prolog facts"
	@echo "  make query SYLLABUS=..."
	@echo "                        Start the question-answering program"
	@echo "  make pipeline SYLLABUS=..."
	@echo "                        Compile C and generate Prolog facts"
	@echo "  make clean            Remove generated files"
