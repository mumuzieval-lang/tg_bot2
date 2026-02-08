from questions import QUESTIONS

class Quiz:
    def __init__(self):
        self.questions = QUESTIONS
        self.current = 0

    def get_question(self):
        if self.current < len(self.questions):
            return self.questions[self.current]
        return None

    def next_question(self):
        self.current += 1

    def reset(self):
        self.current = 0
