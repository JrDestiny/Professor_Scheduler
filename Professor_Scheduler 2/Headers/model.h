#ifndef MODEL_H
#define MODEL_H

#define MAX_COURSES 100
#define MAX_FACULTY 100
typedef struct{
    char course_code[50];
    char course_name[100];
    char professor[100];
    char department[100];
    char day[20];
    char start_time[10];
    char end_time[10];
    char room[20];
}Course;


typedef struct{
    char professor[100];
    char department[100];
    char office[100];
    char office_day[20];
    char start[10];
    char end[10];
}Faculty;

typedef struct{
    Course courses[MAX_COURSES];
    int course_count;
    Faculty faculty[MAX_FACULTY];
    int faculty_count;
}ScheduleData;

void initialize_schedule(ScheduleData *schedule);


#endif // MODEL_H