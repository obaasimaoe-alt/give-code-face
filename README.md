# Give Your Code a Face

**Name:** Obaasima Ohene-Effah
**Cohort:** A
**Brief chosen:** Grade checker

## How to run main.py
1. Open main.py in IDLE.
2. Click the green Run button.
3. Type your answers in the Shell and press Enter.

## Live app
https://sharable-link-55ccd8.netlify.app

## Test table

| # | Input (Course 1, 2, 3) | Python output (Thonny) | App output |
|---|------------------------|------------------------|------------|
| 1 | 60, 70, 80 | C, B, A. All Pass. Total 210.0, Average 70.0, Overall Pass | C, B, A, all Pass. Total 210.0, Average 70.0, Overall Pass |
| 2 | 50, 50, 50 | D, D, D. All Pass. Total 150.0, Average 50.0, Overall Pass | D, D, D, all Pass. Total 150.0, Average 50.0, Overall Pass |
| 3 | 49.9, 49.9, 49.9 | E, E, E. All Fail. Total 149.7, Average 49.9, Overall Fail | E, E, E, all Fail. Total 149.7, Average 49.9, Overall Fail |
| 4 | 60, 150, 70 | C, Invalid, B. Course 1 Pass, Course 3 Pass. No total or average, Overall Result cannot be calculated | C Pass, Invalid grade, B Pass. "Overall Result cannot be calculated" message, no total or average |
| 5 | -5, 40, 90 | Invalid, E, A*. Course 2 Fail, Course 3 Pass. No total or average, Overall Result cannot be calculated | Invalid grade, E Fail, A* Pass. "Overall Result cannot be calculated" message, no total or average |

## Reflection (100 words in total)
1. The app kept my error message the same.  The input() was replaced by a text box.
2. I ran the same tests and got the right results. I ran an empty box test and the app showed an error message instead of crashing like Python did.
3. The AI added a dark theme that was not requested.  It also added green for pass and red for fail. It was more helpful than unnecessary because it created clear distinctions.
4. Students and teachers could use this app. The app cannot rename courses so I could add boxes where users could type their own course names.
