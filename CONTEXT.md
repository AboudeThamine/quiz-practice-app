# Project Context: Quiz Practice Application (Terminal / CLI)

## CORE PHILOSOPHY (READ FIRST)
- **Write the simplest possible code that works with zero bugs.**
- **Every team member is a first-year CS student (CSC 243) who must explain every line of code to the professor.**
- **Keep everything short, straightforward, and easy to trace—no over-engineering, no complex tricks.**

## Official Course Project Requirements
1. **Console-based Python app** implementing all 4 Quiz Practice features:
   - Store at least 8 questions (with ID, topic, quiz set, 4 options A–D, and 1 correct answer). Allow adding and editing questions.
   - Let a learner select the topic (`Python`) and choose among multiple distinct quizzes (`Quiz 1`, `Quiz 2`, `Quiz 3`), answering all questions in randomized order. Accept only `A–D` (invalid input does not count as an answer).
   - Calculate score and percentage, display each incorrect answer alongside the correct answer, and save the learner's latest result and missed question IDs.
   - Offer a revision quiz using the questions missed in the learner's latest attempt (or display an appropriate message if there is no previous attempt or no missed questions).
2. **At least FOUR classes with meaningful methods** (split cleanly across 4 files so each of the 4 team members owns one class/module and 2+ meaningful methods):
   - `question.py` — Class 1: `Question` (`id`, `topic`, `quiz`, `text`, `options`, `correct_answer`, plus methods `display()`, `to_dict()`, `from_dict()`)
   - `attempt.py` — Class 2: `QuizAttempt` (`quiz_title`, `score`, `total`, `percentage`, `missed_question_ids`, `incorrect_details`, plus methods `calculate_percentage()`, `display_summary()`, `to_dict()`, `from_dict()`)
   - `storage.py` — Class 3: `StorageManager` (`questions_file`, `attempt_file`, plus methods `save_questions()`, `load_questions()`, `save_attempt()`, `load_attempt()` using standard `open()` and `json`)
   - `quiz_manager.py` — Class 4: `QuizManager` (coordinates `Question`, `QuizAttempt`, and `StorageManager` to load/add/edit questions, run randomized quizzes with `A–D` validation, grade attempts, and run revision quizzes)
   - `main.py` — Simple `while True` terminal menu calling `QuizManager` methods.
3. **File Saving & Loading:**
   - Use `StorageManager` with Python's built-in `json` module and `with open(...)` so that default questions are saved on first run, any newly added or edited questions persist across program restarts, and the learner's latest `QuizAttempt` (score, percentage, and missed question IDs) is saved and loaded from disk so the Revision Quiz still works even after closing and reopening the program.
4. **Input Validation & Core Constructs:**
   - Validate all menu choices, topic/quiz selections, `A–D` answers, and non-empty IDs/inputs.
   - Use standard functions, `if/elif/else`, `for`/`while` loops, lists, dictionaries, and classes.

## Strict Coding Style Constraints
- **Keep it simple and readable:** Use plain loops, standard conditionals, and clear variable names.
- **Avoid advanced Python syntax:** Do NOT use list/dictionary comprehensions, `lambda`, decorators, `*args`/`**kwargs`, or GUI libraries.
