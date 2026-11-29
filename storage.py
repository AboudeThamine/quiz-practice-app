import json
import os
from question import Question
from attempt import QuizAttempt


class StorageManager:
    def __init__(self, questions_file="questions.json", attempt_file="latest_attempt.json"):
        self.questions_file = questions_file
        self.attempt_file = attempt_file

    def get_default_questions(self):
        return [
            Question("1", "Python", "Quiz 1", "Which function displays output on the screen in Python?",
                     {"A": "echo()", "B": "print()", "C": "input()", "D": "show()"}, "B"),
            Question("2", "Python", "Quiz 1", "What is the data type of 3.14 in Python?",
                     {"A": "int", "B": "str", "C": "float", "D": "bool"}, "C"),
            Question("3", "Python", "Quiz 1", "Which string method removes leading and trailing spaces?",
                     {"A": "strip()", "B": "clean()", "C": "upper()", "D": "cut()"}, "A"),
            Question("4", "Python", "Quiz 1", "Which string method converts all letters to uppercase?",
                     {"A": "caps()", "B": "upper()", "C": "big()", "D": "top()"}, "B"),
            Question("5", "Python", "Quiz 2", "Which keyword checks another condition after an if statement?",
                     {"A": "else if", "B": "elseif", "C": "elif", "D": "when"}, "C"),
            Question("6", "Python", "Quiz 2", "Which loop repeats as long as a condition stays True?",
                     {"A": "for", "B": "while", "C": "repeat", "D": "loop"}, "B"),
            Question("7", "Python", "Quiz 2", "Which keyword is used to define a function in Python?",
                     {"A": "func", "B": "define", "C": "def", "D": "function"}, "C"),
            Question("8", "Python", "Quiz 2", "Which built-in function rounds a decimal number?",
                     {"A": "round()", "B": "approx()", "C": "floor()", "D": "short()"}, "A"),
            Question("9", "Python", "Quiz 3", "Which brackets are used to create a list in Python?",
                     {"A": "( )", "B": "{ }", "C": "[ ]", "D": "< >"}, "C"),
            Question("10", "Python", "Quiz 3", "Which data structure stores key-value pairs?",
                     {"A": "list", "B": "tuple", "C": "set", "D": "dict"}, "D"),
            Question("11", "Python", "Quiz 3", "Which collection is ordered and cannot be modified after creation?",
                     {"A": "list", "B": "tuple", "C": "dict", "D": "set"}, "B"),
            Question("12", "Python", "Quiz 3", "Which function returns the number of items in a list?",
                     {"A": "count()", "B": "size()", "C": "len()", "D": "total()"}, "C"),
        ]

    def save_questions(self, questions):
        data = []
        for q in questions:
            data.append(q.to_dict())
        with open(self.questions_file, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    def load_questions(self):
        if not os.path.exists(self.questions_file):
            defaults = self.get_default_questions()
            self.save_questions(defaults)
            return defaults

        with open(self.questions_file, "r", encoding="utf-8") as file:
            data = json.load(file)

        questions = []
        for item in data:
            q = Question()
            q.from_dict(item)
            questions.append(q)
        return questions

    def save_attempt(self, attempt):
        with open(self.attempt_file, "w", encoding="utf-8") as file:
            json.dump(attempt.to_dict(), file, indent=4)

    def load_attempt(self):
        if not os.path.exists(self.attempt_file):
            return None

        with open(self.attempt_file, "r", encoding="utf-8") as file:
            data = json.load(file)

        attempt = QuizAttempt()
        attempt.from_dict(data)
        return attempt
