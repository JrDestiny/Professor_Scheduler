#include<stdio.h>
#include "parser.h"
#include "model.h"
#include "scheduler.h"
#include "output.h"

int main(int argc, char *argv[]){
    if(argc != 3){
        printf("Usage: %s <syllabus_file> <faculty_file>\n", argv[0]);
        return 1;
    }

    ScheduleData schedule;
    initialize_schedule(&schedule);

    if(!read_syllabus(argv[1], &schedule)){
        return 1;
    }

    if(!read_faculty(argv[2], &schedule)){
        return 1;
    }

    create_schedule(&schedule);
    write_teaching_schedule("teaching_schedule.csv", &schedule);
    write_office_hours_schedule("office_hours_schedule.csv", &schedule);
    printf("Schedules have been created.\n");

    printf("Courses: %d\n", schedule.course_count);
    printf("Faculty: %d\n", schedule.faculty_count);
    
    printf("\nFirst course:\n");
    printf("Course Code: %s\n", schedule.courses[0].course_code);
    printf("Course Name: %s\n", schedule.courses[0].course_name);
    printf("Professor: %s\n", schedule.courses[0].professor);
    printf("Department: %s\n", schedule.courses[0].department);
    printf("Day: %s\n", schedule.courses[0].day);
    printf("Start: %s\n", schedule.courses[0].start_time);
    printf("End: %s\n", schedule.courses[0].end_time);
    printf("Room: %s\n", schedule.courses[0].room);
    return 0;
}