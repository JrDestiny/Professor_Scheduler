#include "output.h"
#include <stdio.h>

void write_teaching_schedule(const char *filename, ScheduleData *schedule){
    FILE *file = fopen(filename, "w");

    if(file == NULL){
        printf("Could not open file %s for writing\n", filename);
        return;
    }
    fprintf(file, "Course Code,Course Name,Professor,Department,Day,Start Time,End Time,Room\n");
    for(int i = 0; i < schedule->course_count; i++){
        fprintf(file, "%s,%s,%s,%s,%s,%s,%s,%s\n",
                schedule->courses[i].course_code,
                schedule->courses[i].course_name,
                schedule->courses[i].professor,
                schedule->courses[i].department,
                schedule->courses[i].day,
                schedule->courses[i].start_time,
                schedule->courses[i].end_time,
                schedule->courses[i].room);

    }
    fclose(file);
}

void write_office_hours_schedule(const char *filename, ScheduleData *schedule){
    FILE *file = fopen(filename, "w");

    if(file == NULL){
        printf("Could not open file %s for writing\n", filename);
        return;
    }
    fprintf(file, "Professor,Department,Office,Office Day,Start Time,End Time\n");
    for(int i = 0; i < schedule->faculty_count; i++){
        fprintf(file, "%s,%s,%s,%s,%s,%s\n",
                schedule->faculty[i].professor,
                schedule->faculty[i].department,
                schedule->faculty[i].office,
                schedule->faculty[i].office_day,
                schedule->faculty[i].start,
                schedule->faculty[i].end);
    }
    fclose(file);
}

