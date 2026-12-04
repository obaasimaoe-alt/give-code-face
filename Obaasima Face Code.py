# STUDENT GRADING SYSTEM

# Collect student information
Student_name = input("What is your name?: ")
Student_class = input("What class are you in?: ")

# Collect grades for three courses
Grade_1 = float(input("Enter your grade for Course 1: "))
Grade_2 = float(input("Enter your grade for Course 2: "))
Grade_3 = float(input("Enter your grade for Course 3: "))

# Display student information
print("\nResults for", Student_name)
print("Class:", Student_class)


# COURSE 1 GRADING

# Check whether the grade is within the valid range of 0-100
if Grade_1 < 0 or Grade_1 > 100:
    print("Course 1: Invalid grade")

# Award letter grades according to the grading scale
elif Grade_1 >= 90:
    print("Course 1: A*")
elif 80 <= Grade_1 < 90:
    print("Course 1: A")
elif 70 <= Grade_1 < 80:
    print("Course 1: B")
elif 60 <= Grade_1 < 70:
    print("Course 1: C")
elif 50 <= Grade_1 < 60:
    print("Course 1: D")
elif 40 <= Grade_1 < 50:
    print("Course 1: E")
else:
    # The else catches valid grades below 40 because
    # all higher grade ranges have already been checked.
    print("Course 1: F")

# Check whether the student passed or failed Course 1
# This only runs if the grade is valid
if 0 <= Grade_1 <= 100:
    if Grade_1 >= 50:
        print("Course 1: Pass")
    else:
        print("Course 1: Fail")


# COURSE 2 GRADING
# COURSE 2 AND 3 WORK JUST LIKE COURSE 1

# Check whether the grade is within the valid range
if Grade_2 < 0 or Grade_2 > 100:
    print("Course 2: Invalid grade")

elif Grade_2 >= 90:
    print("Course 2: A*")
elif 80 <= Grade_2 < 90:
    print("Course 2: A")
elif 70 <= Grade_2 < 80:
    print("Course 2: B")
elif 60 <= Grade_2 < 70:
    print("Course 2: C")
elif 50 <= Grade_2 < 60:
    print("Course 2: D")
elif 40 <= Grade_2 < 50:
    print("Course 2: E")
else:
    print("Course 2: F")

# Check whether the student passed or failed Course 2
if 0 <= Grade_2 <= 100:
    if Grade_2 >= 50:
        print("Course 2: Pass")
    else:
        print("Course 2: Fail")


# COURSE 3 GRADING
# COURSE 2 AND 3 WORK JUST LIKE COURSE 1

# Check whether the grade is within the valid range
if Grade_3 < 0 or Grade_3 > 100:
    print("Course 3: Invalid grade")

elif Grade_3 >= 90:
    print("Course 3: A*")
elif 80 <= Grade_3 < 90:
    print("Course 3: A")
elif 70 <= Grade_3 < 80:
    print("Course 3: B")
elif 60 <= Grade_3 < 70:
    print("Course 3: C")
elif 50 <= Grade_3 < 60:
    print("Course 3: D")
elif 40 <= Grade_3 < 50:
    print("Course 3: E")
else:
    print("Course 3: F")

# Check whether the student passed or failed Course 3
if 0 <= Grade_3 <= 100:
    if Grade_3 >= 50:
        print("Course 3: Pass")
    else:
        print("Course 3: Fail")


# CALCULATE TOTAL AND AVERAGE

# Only calculate results if ALL three grades are valid.
# This prevents invalid grades from affecting the average.
if (0 <= Grade_1 <= 100 and
    0 <= Grade_2 <= 100 and
    0 <= Grade_3 <= 100):

    Total_grade = Grade_1 + Grade_2 + Grade_3
    Average_grade = Total_grade / 3

    print("\nTotal Grade:", Total_grade)
    print("Average Grade:", Average_grade)

    # Determine the student's overall result
    if Average_grade >= 50:
        print("Overall Result: Pass")
    else:
        print("Overall Result: Fail")
else:
    print("Overall Result cannot be calculated because one or more grades are invalid.")
