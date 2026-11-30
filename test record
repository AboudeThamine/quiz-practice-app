# Test Record — Quiz Practice Application (CSC 243)

## Test Cases Summary

| Test ID & Author | Feature Tested | Input / Action Performed | Expected Result | Actual Result | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-01** (Abdulrahman Thamine) | Main Menu Input Validation | Enter `0`, `9`, and `abc` at the main menu prompt. | Display `Invalid choice. Please enter a number from 1 to 5.` and re-prompt without crashing. | Re-prompted cleanly on all invalid inputs. | PASS |
| **TC-02** (Abdulrahman Thamine) | Quiz Answer Input Validation | During Quiz 1, enter `E`, `1`, and empty Enter before entering `B`. | Reject invalid inputs with `Invalid input. Enter A, B, C, or D:` without advancing question index. | Question stayed active until `B` was entered. | PASS |
| **TC-03** (Abdulrahman Thamine) | Randomized Question Order | Run `Python -> Quiz 1` twice consecutively. | All 4 Quiz 1 questions appear in both runs in randomized order. | Order differed across runs (e.g., Q3,Q1,Q4,Q2 vs Q2,Q4,Q1,Q3). | PASS |
| **TC-04** (James Zbeidy) | Question Display Formatting | Call `q.display()` on Question ID `1`. | Prints question text followed by indented options A, B, C, and D. | Formatted cleanly on separate lines. | PASS |
| **TC-05** (James Zbeidy) | Duplicate Question ID Prevention | Select Option `3` (Add Question) and enter existing ID `1`. | Display `A question with this ID already exists.` and abort addition. | Rejected duplicate ID and returned to menu. | PASS |
| **TC-06** (James Zbeidy) | Add & Edit Question Workflow | Add Question ID `13` under `Python -> Quiz 1`, then edit its correct answer. | Question `13` is added, updated in memory, and reflected in Quiz 1. | Question `13` appeared in Quiz 1 with updated answer. | PASS |
| **TC-07** (Anthony Youssef) | Score & Percentage Calculation | Answer 3 out of 4 questions correctly in Quiz 2. | Score displays as `3/4 (75.0%)` and lists the 1 missed question with user vs. correct answer. | Displayed `Score: 3/4 (75.0%)` and exact mistake details. | PASS |
| **TC-08** (Anthony Youssef) | Revision Quiz on Missed Questions | After missing 1 question in Quiz 2, select Option `2` (Take Revision Quiz). | Revision Quiz launches containing only the 1 missed question ID. | Asked only the 1 missed question and updated attempt. | PASS |
| **TC-09** (Anthony Youssef) | Revision Quiz with 100% Score | Score 100% on Revision Quiz, then select Option `2` again. | Display `You got all questions right in your latest attempt! Nothing to revise.` | Displayed message cleanly without launching quiz. | PASS |
| **TC-10** (Charbel BouAoun) | JSON File Persistence Across Restarts | Add Question `13`, miss a question, exit (`5`), and restart `main.py`. | `questions.json` retains Question `13` and Option `2` loads missed questions from `latest_attempt.json`. | Both JSON files reloaded accurately on restart. | PASS |

## Sample Terminal Execution Transcript

```text
Quiz Practice Application

Learner Options:
1. Take Quiz
2. Take Revision Quiz

Instructor Options:
3. Add Question
4. Edit Question

5. Exit

Enter your choice (1-5): 1

Available Topics:
1. Python
Select topic number: 1

Available Quizzes in Python:
1. Quiz 1
2. Quiz 2
3. Quiz 3
Select quiz number: 1

Starting Python - Quiz 1 (4 questions)

Question 1 of 4:
Which string method converts all letters to uppercase?
  A. caps()
  B. upper()
  C. big()
  D. top()
Your answer (A-D): E
Invalid input. Enter A, B, C, or D: b

[... Questions 2–4 answered ...]

Quiz Complete: Python - Quiz 1
Score: 3/4 (75.0%)

Incorrect Answers:
- What is the data type of 3.14 in Python?
  Your answer: A. int
  Correct answer: C. float
