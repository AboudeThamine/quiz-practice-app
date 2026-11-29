class Question:
    def __init__(self, q_id="", topic="", quiz="", text="", options=None, correct_answer=""):
        self.id = q_id
        self.topic = topic
        self.quiz = quiz
        self.text = text
        if options is None:
            self.options = {}
        else:
            self.options = options
        self.correct_answer = correct_answer.upper()

    def display(self):
        print(f"\n{self.text}")
        for letter in ["A", "B", "C", "D"]:
            print(f"  {letter}. {self.options[letter]}")

    def to_dict(self):
        return {
            "id": self.id,
            "topic": self.topic,
            "quiz": self.quiz,
            "text": self.text,
            "options": self.options,
            "correct_answer": self.correct_answer,
        }

    def from_dict(self, data):
        self.id = data["id"]
        self.topic = data["topic"]
        self.quiz = data["quiz"]
        self.text = data["text"]
        self.options = data["options"]
        self.correct_answer = data["correct_answer"].upper()
        return self
