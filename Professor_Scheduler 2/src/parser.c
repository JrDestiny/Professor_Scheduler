#include "parser.h"
#include <stdio.h>
#include <string.h>


int read_syllabus(const char *filename, ScheduleData *schedule){
    FILE *file = fopen(filename, "r");
    if(file == NULL){
        printf("Could not open file %s\n", filename);
        return 0;
    }

    char line[500];
    fgets(line, sizeof(line), file); // Skip header line
    while(fgets(line, sizeof(line), file) != NULL){
        Course *course = &schedule->courses[schedule->course_count];
        char *token = strtok(line, ",");
        strcpy(course->course_code, token);
        token = strtok(NULL, ",");
        strcpy(course->course_name, token);
        token = strtok(NULL, ",");
        strcpy(course->professor, token);       
        token = strtok(NULL, ",");
        strcpy(course->department, token);
        token = strtok(NULL, ",");
        strcpy(course->day, token);
        token = strtok(NULL, ",");
        strcpy(course->start_time, token);
        token = strtok(NULL, ",");
        strcpy(course->end_time, token);
        token = strtok(NULL, ",");
        strcpy(course->room, token);

        schedule->course_count++;
    }
    
    fclose(file);

    return 1;
}
int read_faculty(const char *filename, ScheduleData *schedule){
    FILE *file = fopen(filename, "r");
    if(file == NULL){
        printf("Could not open file %s\n", filename);
        return 0;
    }

    char line[500];
    fgets(line, sizeof(line), file); // Skip header line
    while(fgets(line, sizeof(line), file) != NULL){
        Faculty *faculty = &schedule->faculty[schedule->faculty_count];
        char *token = strtok(line, ",");
        strcpy(faculty->professor, token);
        token = strtok(NULL, ",");
        strcpy(faculty->department, token);
        token = strtok(NULL, ",");
        strcpy(faculty->office, token);
        token = strtok(NULL, ",");
        strcpy(faculty->office_day, token);
        token = strtok(NULL, ",");
        strcpy(faculty->start, token);
        token = strtok(NULL, ",");
        strcpy(faculty->end, token);

        schedule->faculty_count++;
    }
    
    fclose(file);

    return 1;
}