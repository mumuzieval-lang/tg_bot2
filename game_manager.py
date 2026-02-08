import asyncio

class GameManager:
    def __init__(self, players, quiz):
        self.players = players
        self.quiz = quiz
        self.turn = 0
        self.timer_task = None

    def current_player(self):
        return self.players[self.turn % len(self.players)]

    def switch_turn(self):
        self.turn += 1

    async def start_timer(self, on_timeout):
        await asyncio.sleep(5)
        await on_timeout()

    def reset(self):
        self.turn = 0

