:- use_module(library(clpfd)).

% --- Data ---
exam(math).
exam(physics).
exam(chemistry).
exam(english).
exam(history).

enrolled(ann,  math).
enrolled(ann,  physics).
enrolled(bob,  physics).
enrolled(bob,  chemistry).
enrolled(cara, english).
enrolled(cara, history).
enrolled(cara, math).

% --- Maximum number of slots ---
slots(3). 

% --- Rule: two exams clash if some student takes both ---
clash(E1, E2) :-
    enrolled(S, E1),
    enrolled(S, E2),
    E1 @< E2.

% --- Solver ---
timetable(Assignment) :-
    findall(E, exam(E), Exams),
    length(Exams, N),
    length(Slots, N),
    slots(Max),
    Slots ins 1..Max,
    pairs_keys_values(Assignment, Exams, Slots),
    findall(E1-E2, clash(E1, E2), Clashes0),
    sort(Clashes0, Clashes),
    maplist(post_clash(Assignment), Clashes),
    label(Slots).

post_clash(Assignment, E1-E2) :-
    memberchk(E1-S1, Assignment),
    memberchk(E2-S2, Assignment),
    S1 #\= S2.
    
% Print the timetable from each student's point of view
show_timetable :-
    timetable(T),
    findall(S, enrolled(S, _), Ss0),
    sort(Ss0, Students),
    forall(member(S, Students), print_student(S, T)).

print_student(S, T) :-
    findall(Slot-Exam,
            ( enrolled(S, Exam), memberchk(Exam-Slot, T) ),
            Pairs0),
    keysort(Pairs0, Pairs),
    format("~w:~n", [S]),
    forall(member(Slot-Exam, Pairs),
           format("  Slot ~w: ~w~n", [Slot, Exam])).