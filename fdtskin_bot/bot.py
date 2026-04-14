import os
import math
from telebot import TeleBot, types
from dotenv import load_dotenv

# === Загружаем токен ===
load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")
bot = TeleBot(TOKEN)

# === Контакты ===
CONTACTS = "Телеграм: @MSL72Rph\nEmail: pharmdoktor1972@icloud.com"

# === Основное меню ===
def main_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.row("Базальноклеточный рак кожи 🟢", "Меланома кожи 🔵")
    markup.row("Расчёт мощности ⚡", "Контакты 📞")
    return markup

# === Расчёт мощности лазера ===
user_data = {}
def laser_calc(message):
    chat_id = message.chat.id
    user_data[chat_id] = {}
    msg = bot.send_message(chat_id, "Введите выходную мощность лазера (Вт):")
    bot.register_next_step_handler(msg, get_power)

def get_power(message):
    chat_id = message.chat.id
    user_data[chat_id]['P'] = float(message.text)
    msg = bot.send_message(chat_id, "Введите диаметр поля облучения (см):")
    bot.register_next_step_handler(msg, get_diameter)

def get_diameter(message):
    chat_id = message.chat.id
    user_data[chat_id]['D'] = float(message.text)
    msg = bot.send_message(chat_id, "Введите дозу света (Дж):")
    bot.register_next_step_handler(msg, calculate_time)

def calculate_time(message):
    chat_id = message.chat.id
    user_data[chat_id]['E'] = float(message.text)
    P = user_data[chat_id]['P']
    D = user_data[chat_id]['D']
    E = user_data[chat_id]['E']
    S = math.pi * (D/2)**2
    Ps = P / S
    T = E / Ps
    bot.send_message(chat_id, f"✅ Расчёт завершён:\n"
                              f"- Диаметр поля: {D} см\n"
                              f"- Доза: {E} Дж\n"
                              f"- Выходная мощность: {P} Вт\n"
                              f"- Площадь зоны: {S:.2f} см²\n"
                              f"- Плотность излучения: {Ps:.2f} Вт/см²\n"
                              f"- Время воздействия: {T:.2f} сек")

# === Обработка команд ===
@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Добро пожаловать в ФДТ ОПУХОЛИ КОЖИ 💉🩺", reply_markup=main_menu())

@bot.message_handler(func=lambda message: True)
def menu_handler(message):
    text = message.text
    if text == "Базальноклеточный рак кожи 🟢":
        bot.send_message(message.chat.id, "Базальноклеточный рак кожи:\n- Фото- и лазерная терапия\n- Показания: поверхностные опухоли\n- Противопоказания: тяжёлые сопутствующие болезни\n- Доза света: 200–300 Дж (при необходимости до 400 Дж)")
    elif text == "Меланома кожи 🔵":
        bot.send_message(message.chat.id, "Первичная меланома кожи:\n- Неоадъювантная ФДТ перед операцией\n- Индукция апоптоза опухоли\n- Минимизация метастазирования\n- Доза света: 300 Дж (беспигментная), 400–500 Дж (пигментная)")
    elif text == "Расчёт мощности ⚡":
        laser_calc(message)
    elif text == "Контакты 📞":
        bot.send_message(message.chat.id, CONTACTS)
    else:
        bot.send_message(message.chat.id, "Выберите пункт меню:", reply_markup=main_menu())

# === Запуск бота ===
print("🚀 FDT Skin Bot запущен и готов к работе!")
bot.infinity_polling()
