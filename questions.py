class Question:
    def __init__(self, text, options, correct_index):
        self.text = text
        self.options = options
        self.correct_index = correct_index


QUESTIONS = [
    Question("2 + 2 = ?", ["3", "4", "5"], 1),
    Question("Столица Франции?", ["Берлин", "Париж", "Рим"], 1),
    Question("5 * 3 = ?", ["15", "10", "20"], 0),
    Question("Python — это?", ["Язык", "Животное", "Игра"], 0),
    Question("HTML нужен для?", ["Стилей", "Разметки", "Логики"], 1),
    Question("CSS отвечает за?", ["Дизайн", "БД", "Сервер"], 0),
    Question("1 байт =", ["8 бит", "16 бит", "4 бит"], 0),
    Question("Telegram — это?", ["Игра", "Мессенджер", "ОС"], 1),
    Question("Linux — это?", ["ОС", "Браузер", "ЯП"], 0),
    Question("CPU — это?", ["Память", "Процессор", "Видеокарта"], 1),
    Question("RAM — это?", ["ОЗУ", "Жёсткий диск", "CPU"], 0),
    Question("Git нужен для?", ["Игры", "Контроля версий", "Видео"], 1),
    Question("Python файл имеет расширение?", [".java", ".py", ".exe"], 1),
    Question("print() делает?", ["Вывод", "Ввод", "Удаление"], 0),
    Question("if — это?", ["Цикл", "Условие", "Функция"], 1),
]
