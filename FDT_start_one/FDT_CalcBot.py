import telebot
from telebot import types
import math

TOKEN = "8215850630:AAETWXW8P0_8McnXklulm6jtmKzTglJXwVg"
bot = telebot.TeleBot(TOKEN)

def main_menu_markup():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.row("🌸 Кожа/Шейка/Влагалище", "🩺 Цервикальный канал")
    markup.row("🔬 Урология/Эндоскопия")
    return markup

def calculate_exposure(dose, diameter, power_density):
    radius = diameter / 2
    area = math.pi * radius ** 2
    power = power_density * area
    time_min = (dose * area) / power
    return round(time_min, 2), round(area, 2), round(power*1000, 0)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Привет! Выберите раздел для расчёта экспозиции ФДТ:", reply_markup=main_menu_markup())

@bot.message_handler(func=lambda message: message.text in ["🌸 Кожа/Шейка/Влагалище", "🩺 Цервикальный канал", "🔬 Урология/Эндоскопия"])
def choose_calculator(message):
    text = message.text
    if text == "🌸 Кожа/Шейка/Влагалище":
        bot.send_message(message.chat.id, "Введите диаметр поражённой зоны в см (1-7):")
        bot.register_next_step_handler(message, fdt_skin_calc)
    elif text == "🩺 Цервикальный канал":
        bot.send_message(message.chat.id, "Введите длину диффузора в см (2-6):")
        bot.register_next_step_handler(message, fdt_cervix_calc)
    elif text == "🔬 Урология/Эндоскопия":
        bot.send_message(message.chat.id, "Введите длину диффузора в см (2-7):")
        bot.register_next_step_handler(message, fdt_uro_calc)

def fdt_skin_calc(message):
    try:
        diameter = float(message.text)
        dose = 300
        power_density = 0.4
        time_min, area, power = calculate_exposure(dose, diameter, power_density)
        if time_min < 12.83:  # минимальное время 12 мин 50 сек
            time_min = 12.83
        bot.send_message(message.chat.id,
                         f"📏 Диаметр: {diameter} см\n"
                         f"📐 Площадь: {area} см²\n"
                         f"⚡ Мощность: {power} мВт\n"
                         f"⏱ Экспозиция: {time_min} мин")
    except:
        bot.send_message(message.chat.id, "❌ Введите число корректно.")

def fdt_cervix_calc(message):
    try:
        length = float(message.text)
        dose = 300
        power_density = 0.4
        diameter = 1
        time_min, area, power = calculate_exposure(dose, diameter, power_density)
        time_min *= length / 4
        if time_min < 7.67:  # минимальное время 7 мин 40 сек
            time_min = 7.67
        elif time_min > 19.83:  # максимальное 19 мин 50 сек
            time_min = 19.83
        bot.send_message(message.chat.id,
                         f"📏 Длина диффузора: {length} см\n"
                         f"📐 Площадь: {area} см²\n"
                         f"⚡ Мощность: {power} мВт\n"
                         f"⏱ Экспозиция: {round(time_min,2)} мин")
    except:
        bot.send_message(message.chat.id, "❌ Введите число корректно.")

def fdt_uro_calc(message):
    try:
        length = float(message.text)
        distance = 0.1
        dose = 300
        power_density = 0.4
        diameter = 1
        time_min, area, power = calculate_exposure(dose, diameter, power_density)
        time_min *= length / 4
        if time_min < 7.33:
            time_min = 7.33
        elif time_min > 27.33:
            time_min = 27.33
        bot.send_message(message.chat.id,
                         f"📏 Длина диффузора: {length} см\n"
                         f"📏 Расстояние до опухоли: {distance} см\n"
                         f"📐 Площадь: {area} см²\n"
                         f"⚡ Мощность: {power} мВт\n"
                         f"⏱ Экспозиция: {round(time_min,2)} мин")
    except:
        bot.send_message(message.chat.id, "❌ Введите число корректно.")

if __name__ == "__main__":
    print("FDT_CalcBot запущен...")
    bot.infinity_polling()
