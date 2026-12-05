# AI Use

**Platform used:** Claude AI

## Prompt 1
**What it changed:** Built the first version of the web page from my Python code.

```
This is my Python program. Build a simple, mobile-friendly web page that does exactly the same thing. Keep every rule, number and condition from my code the same. Don't add new features.

The page should have:
- Input boxes for student name, class, and three grades (Course 1, 2, 3)
- A button that shows the results

Rules that must stay exactly as in my code:
- A grade below 0 or above 100 is invalid
- 90 and above = A*, 80 to below 90 = A, 70 to below 80 = B, 60 to below 70 = C, 50 to below 60 = D, 40 to below 50 = E, below 40 = F
- Pass mark is 50 (pass or fail is shown for each valid grade)
- Total and average are shown only if all three grades are valid, and the overall result is Pass if the average is 50 or more
- If any grade is invalid, show the message: "Overall Result cannot be calculated because one or more grades are invalid." and do not show a total or average

Do not change any boundaries, and do not add extra features.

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
```

## Prompt 2
**What it changed:** Created a colored box to show overall Pass/Fail for the students grades.

```
Show the results inside a card with a coloured border. Make it green when the overall result is Pass, and red when it is Fail or cannot be calculated. Don't change any numbers or messages.
```

## Prompt 3
**What it changed:** Lets users know exactly what range of numbers to input.

```
Add the placeholder text "0 to 100" inside each grade box. Don't change any logic.
```

## Prompt 4
**What it changed:** Allowed the app to be used easier by phone users.

```
Make the inputs and button bigger so they are easy to tap on a phone. Don't change any logic.
```
