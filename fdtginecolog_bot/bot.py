import os
from dotenv import load_dotenv
import telebot
from telebot import types

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

# Контакты
CONTACTS = "Telegram: @MSL72Rph"

# Полный и компактный тексты
FULL_TEXT = {
    "Склерозирующий лихен": "Причины: хроническое воспаление, генетика.\nСимптомы: зуд, эрозии, рубцы.\nДиагностика: визуальный осмотр, биопсия.\nЛечение: ФДТ с Радахлорином, органосохраняющий метод, предотвращает рецидивы.",
    "Лейкоплакия вульвы": "Причины: дистрофические изменения, воспаление, гормоны.\nСимптомы: зуд, раздражение, боли.\nДиагностика: вульвоскопия, биопсия.\nЛечение: ФДТ с Радахлорином, сохранение ткани, снижение онко-риска.",
    "Дисплазия вульвы": "Причины: ВПЧ, воспаление, метаплазия.\nСимптомы: часто бессимптомно, возможен зуд.\nДиагностика: вульвоскопия, биопсия.\nЛечение: ФДТ с Радахлорином, щадящие методы, предотвращение прогрессии к раку.",
    "Дисплазия шейки матки": "Причины: ВПЧ, воспаление, дисбиоз.\nСимптомы: обычно бессимптомно, выделения.\nДиагностика: цитология, ПЦР, кольпоскопия.\nЛечение: легкая степень – наблюдение, ФДТ; высокая степень – ФДТ, абляция, конизация."
}

COMPACT_TEXT = {
    "Склерозирующий лихен": "Зуд, эрозии, рубцы. ФДТ с Радахлорином — органосохраняющий метод.",
    "Лейкоплакия вульвы": "Зуд, раздражение, боли. ФДТ с Радахлорином снижает онко-риск.",
    "Дисплазия вульвы": "Часто бессимптомно. ФДТ предотвращает прогрессию.",
    "Дисплазия шейки матки": "Выявляется на осмотре. ФДТ помогает при легкой и средней степени."
}

RADACHLORIN_TEXT = "Радахлорин — уникальный, натуральный, безопасный фотосенсибилизатор для ФДТ."

# Меню
def main_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.row("Врач", "Пациент")
    return markup

def mode_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.row("Полный вариант", "Компактный вариант")
    return markup

def nosology_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.row("Склерозирующий лихен", "Лейкоплакия вульвы")
    markup.row("Дисплазия вульвы", "Дисплазия шейки матки")
    markup.row("Радахлорин", "Контакты", "Главное меню")
    return markup

# Старт
@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Привет! Выберите кто вы:", reply_markup=main_menu())

# Выбор роли
@bot.message_handler(func=lambda message: message.text in ["Врач", "Пациент"])
def choose_mode(message):
    bot.send_message(message.chat.id, "Выберите режим отображения информации:", reply_markup=mode_menu())

# Выбор нозологии и отображение информации
@bot.message_handler(func=lambda message: message.text in [
    "Полный вариант", "Компактный вариант",
    "Склерозирующий лихен", "Лейкоплакия вульвы", "Дисплазия вульвы", "Дисплазия шейки матки",
    "Радахлорин", "Контакты", "Главное меню"
])
def handle_message(message):
    text = ""
    if message.text == "Главное меню":
        start(message)
        return
    elif message.text == "Радахлорин":
        text = RADACHLORIN_TEXT
    elif message.text == "Контакты":
        text = CONTACTS
    elif message.text in FULL_TEXT:
        # Проверяем, какой режим выбран ранее
        if hasattr(handle_message, 'mode') and handle_message.mode == "Компактный вариант":
            text = COMPACT_TEXT[message.text]
        else:
            text = FULL_TEXT[message.text]
    elif message.text in ["Полный вариант", "Компактный вариант"]:
        handle_message.mode = message.text
        bot.send_message(message.chat.id, f"Вы выбрали {message.text}. Теперь выберите нозологию:", reply_markup=nosology_menu())
        return
    else:
        text = "Выберите корректную опцию."
    bot.send_message(message.chat.id, text, reply_markup=nosology_menu())

# Запуск
if __name__ == "__main__":
    print("Бот запущен...")
    bot.infinity_polling()
