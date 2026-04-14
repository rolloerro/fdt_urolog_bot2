import telebot
from telebot import types
import os
import time
from dotenv import load_dotenv

# ====== ЗАГРУЗКА ТОКЕНА ИЗ .ENV ======
load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")
if not TOKEN:
    raise ValueError("❌ BOT_TOKEN не найден в переменных окружения")

bot = telebot.TeleBot(TOKEN)

# ====== PDF ФАЙЛ ======
PDF_PATH = "/Users/vladimirkopylov/bots/RADAPHARMA_bot/001. Брошюра ФДТ постранично.pdf"

# ====== МЕНЮ ======
def main_menu():
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    buttons = [
        "📖 Что такое ФДТ",
        "💊 Препарат Радахлорин",
        "✨ Преимущества метода",
        "🩺 Этапы лечения",
        "🌍 Где применяется",
        "📕 Скачать брошюру",
        "🏥 РАДАФАРМА",
        "☎️ Контакты"
    ]
    for b in buttons:
        kb.add(b)
    return kb

# ====== START ======
@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(
        message.chat.id,
        "Здравствуйте! 👋\n"
        "Я бот по фотодинамической терапии (ФДТ).\n\n"
        "Выберите интересующий раздел ниже ⬇️",
        reply_markup=main_menu()
    )

# ====== ОСНОВНАЯ ЛОГИКА ======
@bot.message_handler(content_types=["text"])
def handle(message):
    text = message.text

    if text == "📖 Что такое ФДТ":
        bot.send_message(
            message.chat.id,
            "📖 Фотодинамическая терапия (ФДТ)\n\n"
            "ФДТ — это современный метод лечения, основанный на взаимодействии "
            "фотосенсибилизатора и света определённой длины волны.\n\n"
            "Метод позволяет избирательно воздействовать на патологические клетки, "
            "сохраняя здоровые ткани.\n\n"
            "✔ Безболезненно\n"
            "✔ Амбулаторно\n"
            "✔ Минимальная токсичность\n"
            "✔ Высокая эффективность"
        )

    elif text == "💊 Препарат Радахлорин":
        bot.send_message(
            message.chat.id,
            "💊 Радахлорин\n\n"
            "Российский фотосенсибилизатор нового поколения.\n\n"
            "— Избирательно накапливается в патологических клетках\n"
            "— Активируется лазерным излучением\n"
            "— Сертифицирован в РФ\n"
            "— Подходит для повторных курсов лечения\n\n"
            "Обеспечивает высокую клиническую эффективность ФДТ."
        )

    elif text == "✨ Преимущества метода":
        bot.send_message(
            message.chat.id,
            "✨ Преимущества ФДТ:\n\n"
            "• Точечное воздействие\n"
            "• Минимум побочных эффектов\n"
            "• Возможность повторных процедур\n"
            "• Быстрое восстановление\n"
            "• Совместимость с другими методами лечения"
        )

    elif text == "🩺 Этапы лечения":
        bot.send_message(
            message.chat.id,
            "🩺 Этапы фотодинамической терапии:\n\n"
            "1️⃣ Введение фотосенсибилизатора\n"
            "2️⃣ Его накопление в патологических тканях\n"
            "3️⃣ Флуоресцентная диагностика\n"
            "4️⃣ Воздействие лазерным светом\n\n"
            "Разрушаются только патологические клетки."
        )

    elif text == "🌍 Где применяется":
        bot.send_message(
            message.chat.id,
            "🌍 Применение ФДТ:\n\n"
            "• Онкология\n"
            "• Гинекология\n"
            "• Урология\n"
            "• Дерматология\n"
            "• Стоматология\n\n"
            "Используется как для лечения, так и для диагностики."
        )

    elif text == "📕 Скачать брошюру":
        if os.path.isfile(PDF_PATH):
            try:
                with open(PDF_PATH, "rb") as pdf:
                    bot.send_document(
                        message.chat.id,
                        pdf,
                        caption="📕 Брошюра по фотодинамической терапии"
                    )
            except Exception as e:
                bot.send_message(
                    message.chat.id,
                    f"⚠️ Ошибка при отправке PDF: {e}"
                )
        else:
            bot.send_message(
                message.chat.id,
                f"⚠️ Файл не найден:\n{PDF_PATH}"
            )

    elif text == "🏥 РАДАФАРМА":
        bot.send_message(
            message.chat.id,
            "🏥 РАДАФАРМА\n\n"
            "Первая компания в РФ в сфере фотодинамической терапии.\n\n"
            "Мы занимаемся:\n"
            "• Обучением врачей (НМО)\n"
            "• Оснащением ЛПУ оборудованием ФДТ\n"
            "• Поставкой фотосенсибилизаторов\n"
            "• Методической поддержкой\n\n"
            "Оборудование предоставляется по договору безвозмездного пользования."
        )

    elif text == "☎️ Контакты":
        bot.send_message(
            message.chat.id,
            "☎️ Контакты:\n\n"
            "По вопросам сотрудничества и консультаций:\n"
            "@MSL72Rph"
        )

    else:
        bot.send_message(
            message.chat.id,
            "👇 Используйте кнопки меню ниже",
            reply_markup=main_menu()
        )

# ====== ЗАПУСК ======
print("🤖 Бот запущен и готов к работе...")

while True:
    try:
        bot.infinity_polling(timeout=120, long_polling_timeout=120)
    except Exception as e:
        print(f"⚠️ Ошибка: {e}")
        time.sleep(5)
