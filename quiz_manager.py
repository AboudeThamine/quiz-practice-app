import random
from question import Question
from attempt import QuizAttempt
from storage import StorageManager


class QuizManager:
    def __init__(self):
        self.storage = StorageManager()
        self.questions = self.storage.load_questions()
        self.latest_attempt = self.storage.load_attempt()

    def get_input(self, prompt):
        value = input(prompt).strip()
        while value == "":
            value = input("Cannot be empty. " + prompt).strip()
        return value

    def get_answer(self, prompt):
        ans = input(prompt).strip().upper()
        while ans not in ["A", "B", "C", "D"]:
            ans = input("Invalid input. Enter A, B, C, or D: ").strip().upper()
        return ans

    def choose_option(self, items, prompt):
        valid = []
        for i in range(len(items)):
            print(f"{i + 1}. {items[i]}")
            valid.append(str(i + 1))

        choice = input(prompt).strip()
        while choice not in valid:
            choice = input("Invalid choice. " + prompt).strip()
        return items[int(choice) - 1]

    def run_quiz(self, quiz_questions, title):
        randomized = random.sample(quiz_questions, len(quiz_questions))
        score = 0
        missed_ids = []
        incorrect = []

        print(f"\nStarting {title} ({len(randomized)} questions)")

        for i in range(len(randomized)):
            q = randomized[i]
            print(f"\nQuestion {i + 1} of {len(randomized)}:")
            q.display()

            ans = self.get_answer("Your answer (A-D): ")
            if ans == q.correct_answer:
                score = score + 1
            else:
                missed_ids.append(q.id)
                incorrect.append({
                    "question_text": q.text,
                    "your_answer": f"{ans}. {q.options[ans]}",
                    "correct_answer": f"{q.correct_answer}. {q.options[q.correct_answer]}",
                })

        attempt = QuizAttempt(title, score, len(randomized), missed_ids, incorrect)
        attempt.display_summary()
        self.latest_attempt = attempt
        self.storage.save_attempt(attempt)

    def take_quiz(self):
        if len(self.questions) == 0:
            print("\nNo questions available.")
            return

        topics = []
        for q in self.questions:
            if q.topic not in topics:
                topics.append(q.topic)

        print("\nAvailable Topics:")
        topic = self.choose_option(topics, "Select topic number: ")

        quizzes = []
        for q in self.questions:
            if q.topic == topic and q.quiz not in quizzes:
                quizzes.append(q.quiz)

        print(f"\nAvailable Quizzes in {topic}:")
        quiz = self.choose_option(quizzes, "Select quiz number: ")

        selected = []
        for q in self.questions:
            if q.topic == topic and q.quiz == quiz:
                selected.append(q)

        self.run_quiz(selected, f"{topic} - {quiz}")

    def take_revision_quiz(self):
        if self.latest_attempt is None:
            print("\nNo previous quiz attempt found. Please take a quiz first.")
            return

        if len(self.latest_attempt.missed_question_ids) == 0:
            print("\nYou got all questions right in your latest attempt! Nothing to revise.")
            return

        missed = []
        for q in self.questions:
            if q.id in self.latest_attempt.missed_question_ids:
                missed.append(q)

        if len(missed) == 0:
            print("\nNo missed questions found.")
            return

        self.run_quiz(missed, "Revision Quiz")

    def fill_question(self, question):
        topic = self.get_input("Topic (e.g. Python): ")
        quiz = self.get_input("Quiz name (e.g. Quiz 1, Quiz 2, Quiz 3): ")
        for existing in self.questions:
            if existing.id != question.id:
                if existing.topic.upper() == topic.upper():
                    topic = existing.topic
                if existing.topic == topic and existing.quiz.upper() == quiz.upper():
                    quiz = existing.quiz

        question.topic = topic
        question.quiz = quiz
        question.text = self.get_input("Question text: ")
        question.options = {}
        for letter in ["A", "B", "C", "D"]:
            question.options[letter] = self.get_input(f"Option {letter}: ")
        question.correct_answer = self.get_answer("Correct answer (A-D): ")

    def add_question(self):
        print("\nAdd a New Question")
        q_id = self.get_input("Question ID: ")
        for q in self.questions:
            if q.id == q_id:
                print("A question with this ID already exists.")
                return

        new_question = Question(q_id)
        self.fill_question(new_question)
        self.questions.append(new_question)
        self.storage.save_questions(self.questions)
        print("Question added and saved.")

    def edit_question(self):
        print("\nExisting Questions:")
        for q in self.questions:
            print(f"ID {q.id} [{q.topic} - {q.quiz}]: {q.text}")

        q_id = self.get_input("\nEnter ID to edit: ")
        for q in self.questions:
            if q.id == q_id:
                self.fill_question(q)
                self.storage.save_questions(self.questions)
                print("Question updated and saved.")
                return

        print("Question ID not found.")
