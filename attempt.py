class QuizAttempt:
    def __init__(self, quiz_title="", score=0, total=0, missed_question_ids=None, incorrect_details=None):
        self.quiz_title = quiz_title
        self.score = score
        self.total = total
        if missed_question_ids is None:
            self.missed_question_ids = []
        else:
            self.missed_question_ids = missed_question_ids
        if incorrect_details is None:
            self.incorrect_details = []
        else:
            self.incorrect_details = incorrect_details
        self.percentage = self.calculate_percentage()

    def calculate_percentage(self):
        if self.total == 0:
            self.percentage = 0.0
        else:
            self.percentage = round((self.score / self.total) * 100, 2)
        return self.percentage

    def display_summary(self):
        print(f"\nQuiz Complete: {self.quiz_title}")
        print(f"Score: {self.score}/{self.total} ({self.percentage}%)")

        if len(self.incorrect_details) == 0:
            print("All answers were correct!")
        else:
            print("\nIncorrect Answers:")
            for item in self.incorrect_details:
                print(f"- {item['question_text']}")
                print(f"  Your answer: {item['your_answer']}")
                print(f"  Correct answer: {item['correct_answer']}")

    def to_dict(self):
        return {
            "quiz_title": self.quiz_title,
            "score": self.score,
            "total": self.total,
            "percentage": self.percentage,
            "missed_question_ids": self.missed_question_ids,
            "incorrect_details": self.incorrect_details,
        }

    def from_dict(self, data):
        self.quiz_title = data["quiz_title"]
        self.score = data["score"]
        self.total = data["total"]
        self.percentage = data["percentage"]
        self.missed_question_ids = data["missed_question_ids"]
        self.incorrect_details = data["incorrect_details"]
        return self
