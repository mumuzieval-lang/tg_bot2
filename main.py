import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

from config import TOKEN
from players import Player
from quiz import Quiz
from game_manager import GameManager

bot = Bot(TOKEN)
dp = Dispatcher()

players = [Player("Игрок 1"), Player("Игрок 2")]
quiz = Quiz()
game = GameManager(players, quiz)

def reset_game():
    quiz.reset()
    game.reset()
    for p in players:
        p.reset()


@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer("🎯 Викторина началась!")
    await send_question(message)

@dp.message(Command("restart"))
async def restart(message):
    reset_game()
    await message.answer("🔄 Викторина перезапущена!")
    await send_question(message)


@dp.message(lambda m: m.text == "🔄 Играть снова")
async def restart_button(message: types.Message):
    reset_game()
    await message.answer("🎯 Новая игра началась!")
    await send_question(message)



async def send_question(message):
    question = quiz.get_question()
    if not question:
        await show_result(message)
        return

    player = game.current_player()
    text = f"Ход: {player.name}\n\n{question.text}\n"
    for i, option in enumerate(question.options):
        text += f"{i+1}. {option}\n"

    await message.answer(text)

    async def timeout():
        player.wrong += 1
        await message.answer(f"⏰ {player.name} не успел ответить и проиграл раунд")
        quiz.next_question()
        game.switch_turn()
        await send_question(message)

    asyncio.create_task(game.start_timer(timeout))

@dp.message()
async def answer(message: types.Message):
    question = quiz.get_question()
    if not question:
        return

    player = game.current_player()

    try:
        index = int(message.text) - 1
        if index == question.correct_index:
            player.answer(True)
            await message.answer("✅ Верно!")
        else:
            player.answer(False)
            await message.answer("❌ Неверно!")
    except:
        await message.answer("Введите номер ответа")
        return

    quiz.next_question()
    game.switch_turn()
    await send_question(message)

async def show_result(message):
    result = "📊 Результаты:\n\n"
    for p in players:
        result += f"{p.name}: ✅ {p.correct} | ❌ {p.wrong}\n"
    await message.answer(result)

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())


    
