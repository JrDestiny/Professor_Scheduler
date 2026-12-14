#ifndef PARSER_H
#define PARSER_H

#include "model.h"

int read_syllabus(const char *filename, ScheduleData *schedule);

int read_faculty(const char *filename, ScheduleData *schedule);

#endif