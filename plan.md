```
BEGIN

    // Collect student information
    OUTPUT "What is your name?"
    INPUT Student_name

    OUTPUT "What class are you in?"
    INPUT Student_class

    // Collect grades for three courses
    OUTPUT "Enter your grade for Course 1:"
    INPUT Grade_1

    OUTPUT "Enter your grade for Course 2:"
    INPUT Grade_2

    OUTPUT "Enter your grade for Course 3:"
    INPUT Grade_3

    // Display student information
    OUTPUT "Results for ", Student_name
    OUTPUT "Class: ", Student_class


    // COURSE 1 GRADING
    IF Grade_1 < 0 OR Grade_1 > 100 THEN
        OUTPUT "Course 1: Invalid grade"

    ELSE IF Grade_1 >= 90 THEN
        OUTPUT "Course 1: A*"

    ELSE IF Grade_1 >= 80 THEN
        OUTPUT "Course 1: A"

    ELSE IF Grade_1 >= 70 THEN
        OUTPUT "Course 1: B"

    ELSE IF Grade_1 >= 60 THEN
        OUTPUT "Course 1: C"

    ELSE IF Grade_1 >= 50 THEN
        OUTPUT "Course 1: D"

    ELSE IF Grade_1 >= 40 THEN
        OUTPUT "Course 1: E"

    ELSE
        OUTPUT "Course 1: F"
    END IF

    IF Grade_1 >= 0 AND Grade_1 <= 100 THEN
        IF Grade_1 >= 50 THEN
            OUTPUT "Course 1: Pass"
        ELSE
            OUTPUT "Course 1: Fail"
        END IF
    END IF


    // COURSE 2 GRADING
    IF Grade_2 < 0 OR Grade_2 > 100 THEN
        OUTPUT "Course 2: Invalid grade"

    ELSE IF Grade_2 >= 90 THEN
        OUTPUT "Course 2: A*"

    ELSE IF Grade_2 >= 80 THEN
        OUTPUT "Course 2: A"

    ELSE IF Grade_2 >= 70 THEN
        OUTPUT "Course 2: B"

    ELSE IF Grade_2 >= 60 THEN
        OUTPUT "Course 2: C"

    ELSE IF Grade_2 >= 50 THEN
        OUTPUT "Course 2: D"

    ELSE IF Grade_2 >= 40 THEN
        OUTPUT "Course 2: E"

    ELSE
        OUTPUT "Course 2: F"
    END IF

    IF Grade_2 >= 0 AND Grade_2 <= 100 THEN
        IF Grade_2 >= 50 THEN
            OUTPUT "Course 2: Pass"
        ELSE
            OUTPUT "Course 2: Fail"
        END IF
    END IF


    // COURSE 3 GRADING
    IF Grade_3 < 0 OR Grade_3 > 100 THEN
        OUTPUT "Course 3: Invalid grade"

    ELSE IF Grade_3 >= 90 THEN
        OUTPUT "Course 3: A*"

    ELSE IF Grade_3 >= 80 THEN
        OUTPUT "Course 3: A"

    ELSE IF Grade_3 >= 70 THEN
        OUTPUT "Course 3: B"

    ELSE IF Grade_3 >= 60 THEN
        OUTPUT "Course 3: C"

    ELSE IF Grade_3 >= 50 THEN
        OUTPUT "Course 3: D"

    ELSE IF Grade_3 >= 40 THEN
        OUTPUT "Course 3: E"

    ELSE
        OUTPUT "Course 3: F"
    END IF

    IF Grade_3 >= 0 AND Grade_3 <= 100 THEN
        IF Grade_3 >= 50 THEN
            OUTPUT "Course 3: Pass"
        ELSE
            OUTPUT "Course 3: Fail"
        END IF
    END IF


    // CALCULATE TOTAL AND AVERAGE
    IF Grade_1 >= 0 AND Grade_1 <= 100 AND
       Grade_2 >= 0 AND Grade_2 <= 100 AND
       Grade_3 >= 0 AND Grade_3 <= 100 THEN

        Total_grade = Grade_1 + Grade_2 + Grade_3

        Average_grade = Total_grade / 3

        OUTPUT "Total Grade: ", Total_grade
        OUTPUT "Average Grade: ", Average_grade

        // Determine overall result
        IF Average_grade >= 50 THEN
            OUTPUT "Overall Result: Pass"
        ELSE
            OUTPUT "Overall Result: Fail"
        END IF

    ELSE
        OUTPUT "Overall Result cannot be calculated because one or more grades are invalid."
    END IF

END
```
