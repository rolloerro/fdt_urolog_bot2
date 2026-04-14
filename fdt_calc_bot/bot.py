import telebot
from telebot import types
import math

TOKEN = "8333958522:AAEIHk-Nk63Diq1GAnFFGvcRw3gjNoGsqHo"
bot = telebot.TeleBot(TOKEN)

# Главное меню
def main_menu_markup():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.row("🌸 Кожа/Шейка/Влагалище", "🩺 Цервикальный канал")
    markup.row("🔬 Урология/Эндоскопия", "📞 Контакты")
    return markup

# Расчет экспозиции по формуле T = Ds / Ps
def calculate_exposure(dose, diameter_cm, laser_power_w):
    radius = diameter_cm / 2
    area = math.pi * radius ** 2
    area_rounded = round(area)  # округляем площадь до целого
    Ps = laser_power_w / area_rounded  # плотность мощности Вт/см²
    T_sec = dose / Ps  # время экспозиции в секундах
    T_min = round(T_sec / 60, 2)  # перевод в минуты
    return T_min, area_rounded, Ps

# Старт
@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Привет! Выберите раздел для расчёта экспозиции ФДТ:", reply_markup=main_menu_markup())

# Выбор калькулятора
@bot.message_handler(func=lambda message: message.text in ["🌸 Кожа/Шейка/Влагалище", "🩺 Цервикальный канал", "🔬 Урология/Эндоскопия", "📞 Контакты"])
def choose_option(message):
    text = message.text

    if text == "🌸 Кожа/Шейка/Влагалище":
        bot.send_message(message.chat.id, "Введите диаметр поражённой зоны в см (например, 2-7):")
        bot.register_next_step_handler(message, fdt_skin_calc)
    elif text == "🩺 Цервикальный канал":
        bot.send_message(message.chat.id, "Введите длину диффузора в см (например, 2-6):")
        bot.register_next_step_handler(message, fdt_cervix_calc)
    elif text == "🔬 Урология/Эндоскопия":
        bot.send_message(message.chat.id, "Введите длину диффузора в см (например, 2-7):")
        bot.register_next_step_handler(message, fdt_uro_calc)
    elif text == "📞 Контакты":
        bot.send_message(message.chat.id,
                         "📬 Все вопросы по расчетам ФДТ:\n\n"
                         "Telegram: @MSL72Rph\n"
                         "Email: v.kopylov@radapharma.ru",
                         reply_markup=main_menu_markup())

# Кожа/Шейка/Влагалище
def fdt_skin_calc(message):
    try:
        diameter = float(message.text)
        dose = 300  # Дж/см² (можно менять 200-400)
        laser_power = 2500  # мощность прибора Вт (пример)
        T_min, area, Ps = calculate_exposure(dose, diameter, laser_power)
        bot.send_message(message.chat.id,
                         f"📏 Диаметр: {diameter} см\n"
                         f"📐 Площадь: {area} см²\n"
                         f"⚡ Плотность мощности: {round(Ps,2)} Вт/см²\n"
                         f"⏱ Время экспозиции: {T_min} мин",
                         reply_markup=main_menu_markup())
    except:
        bot.send_message(message.chat.id, "❌ Введите число корректно.", reply_markup=main_menu_markup())

# Цервикальный канал
def fdt_cervix_calc(message):
    try:
        length = float(message.text)
        dose = 300
        laser_power = 2500
        diameter = 1  # диаметр диффузора 1 см
        T_min, area, Ps = calculate_exposure(dose, diameter, laser_power)
        T_min *= length / 4  # корректировка по длине диффузора
        bot.send_message(message.chat.id,
                         f"📏 Длина диффузора: {length} см\n"
                         f"📐 Площадь: {area} см²\n"
                         f"⚡ Плотность мощности: {round(Ps,2)} Вт/см²\n"
                         f"⏱ Время экспозиции: {round(T_min,2)} мин",
                         reply_markup=main_menu_markup())
    except:
        bot.send_message(message.chat.id, "❌ Введите число корректно.", reply_markup=main_menu_markup())

# Урология/Эндоскопия
def fdt_uro_calc(message):
    try:
        length = float(message.text)
        distance = 0.1  # см, можно оставить для инфо
        dose = 300
        laser_power = 2500
        diameter = 1
        T_min, area, Ps = calculate_exposure(dose, diameter, laser_power)
        T_min *= length / 4
        bot.send_message(message.chat.id,
                         f"📏 Длина диффузора: {length} см\n"
                         f"📏 Расстояние до опухоли: {distance} см\n"
                         f"📐 Площадь: {area} см²\n"
                         f"⚡ Плотность мощности: {round(Ps,2)} Вт/см²\n"
                         f"⏱ Время экспозиции: {round(T_min,2)} мин",
                         reply_markup=main_menu_markup())
    except:
        bot.send_message(message.chat.id, "❌ Введите число корректно.", reply_markup=main_menu_markup())

# Запуск бота
if __name__ == "__main__":
    print("🤖 FDT_CalcBot запущен...")
    bot.infinity_polling()
