class Player:
    def __init__(self, name):
        self.name = name
        self.correct = 0
        self.wrong = 0

    def answer(self, is_correct):
        if is_correct:
            self.correct += 1
        else:
            self.wrong += 1

    def reset(self):
        self.correct = 0
        self.wrong = 0
