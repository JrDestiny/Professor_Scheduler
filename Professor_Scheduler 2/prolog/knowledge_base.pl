
% Find the professor who teaches a course.
course_taught_by(Course, Professor) :-
    teaches(Professor, Course).

% Find the meeting room for a course.
room_for(Course, Room) :-
    classroom(Course, Room).

% Find the class days for a course.
days_for(Course, Days) :-
    class_days(Course, Days).

% Find the class time for a course.
time_for(Course, Time) :-
    class_time(Course, Time).

% Find the office location of a professor.
office_for(Professor, Office) :-
    office(Professor, Office).

% Find a professor's office hours.
hours_for(Professor, Days, Time) :-
    office_days(Professor, Days),
    office_hours(Professor, Time).
