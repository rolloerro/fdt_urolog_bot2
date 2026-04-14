#!/usr/bin/env python3
import os
import time
from dotenv import load_dotenv
import telebot
from telebot import types

# === Загрузка токена из .env ===
load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")
if not TOKEN:
    print("ERROR: BOT_TOKEN not found in .env")
    exit(1)

bot = telebot.TeleBot(TOKEN)

# === 10 техник ===
TECHNIQUES = [
    ("1. Дышите медленно", "Медленное дыхание: вдох 1–5, пауза 1, выдох 1–5. Выполняйте 1–3 минуты."),
    ("2. Признайте паническую атаку", "Скажите себе: «Это паническая атака, она пройдёт. Я в безопасности»."),
    ("3. Закройте глаза", "Закройте глаза, уменьшите количество стимулов. Сделайте 3 цикла дыхания."),
    ("4. Осознанность 5-4-3-2-1", "Назовите 5 вещей, которые видите; 4 — которые можете коснуться; 3 — что слышите; 2 — запаха; 1 — вкус."),
    ("5. Найдите «якорь»", "Сосредоточьтесь на одном предмете: опишите его вслух (цвет, форма, текстура)."),
    ("6. Мышечная релаксация", "Понемногу напрягайте и расслабляйте крупные группы мышц (ноги, живот, плечи)."),
    ("7. Мысленное спокойное место", "Представьте место, где вам комфортно. Проведите там 1–2 минуты."),
    ("8. Мягкая физическая активность", "Короткая прогулка 3–5 минут или лёгкая разминка — помогает снизить напряжение."),
    ("9. Обоняние", "Нюхните приятный запах (масло, мята, лимон) — быстро помогает успокоиться."),
    ("10. Ритмичный текст", "Повторяйте простой ритмичный текст синхронно с дыханием: например «Я в безопасности» (вдох/выдох)."),
]

# === Главное меню (статичное) ===
def main_menu():
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    kb.add(
        types.KeyboardButton("⚡ Срочно — паника"),
        types.KeyboardButton("🧰 10 техник"),
        types.KeyboardButton("ℹ️ Правда о ПА"),
        types.KeyboardButton("📋 План на день"),
        types.KeyboardButton("👨‍⚕️ Помощь / Контакты"),
        types.KeyboardButton("🔁 Сброс/Старт")
    )
    return kb

# Клавиатура после срочной помощи (простая)
def relief_kb():
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=3)
    kb.add(
        types.KeyboardButton("✅ Да"),
        types.KeyboardButton("➖ Немного"),
        types.KeyboardButton("❌ Пока нет"),
        types.KeyboardButton("🔁 Сброс/Старт")
    )
    return kb

WELCOME = (
    "🛡️ <b>НЕТ панике!</b>\n\n"
    "От панических атак не умирают. Выберите раздел ниже."
)

URGENT = (
    "⚡ <b>Быстрый протокол при панике</b>\n\n"
    "1) Напоминание: <b>от ПА не умирают</b>\n"
    "2) Дыхание 4-1-5: вдох 1-2-3-4 • пауза 1 • выдох 1-2-3-4-5 (60–120 сек)\n"
    "3) Заземление 5-4-3-2-1\n"
    "4) Скажите себе: «Прилив пройдёт»\n\n"
    "Стало легче?"
)

TRUTH = (
    "ℹ️ <b>Правда о панических атаках</b>\n\n"
    "• Это безопасный, но неприятный стресс-рефлекс. Пик — 5–10 минут.\n"
    "• Помогают: дыхание, заземление, мягкая активность, сон и поддержка специалиста."
)

PLAN = (
    "📋 <b>План на день</b>\n\n"
    "• Сон 7–9 часов, кофеин до обеда.\n"
    "• 10–20 мин прогулки, 2–3 минуты осознанности 2 раза в день.\n"
    "• Маленькие задачи + перерывы."
)

HELP = (
    "👨‍⚕️ Контакты и помощь\n\n"
    "Telegram: @MSL72Rph\n"
    "Если угрожает жизни — звоните экстренные службы."
)

# === Хендлеры ===
@bot.message_handler(commands=["start"])
def on_start(message):
    bot.send_message(message.chat.id, WELCOME, reply_markup=main_menu(), parse_mode="HTML")

@bot.message_handler(func=lambda m: m.text == "🔁 Сброс/Старт")
def on_reset(message):
    on_start(message)

@bot.message_handler(func=lambda m: m.text == "⚡ Срочно — паника")
def on_panic(message):
    bot.send_message(message.chat.id, URGENT, reply_markup=relief_kb(), parse_mode="HTML")

@bot.message_handler(func=lambda m: m.text in ["✅ Да", "➖ Немного", "❌ Пока нет"])
def on_relief_answer(message):
    if message.text == "✅ Да":
        bot.send_message(message.chat.id, "Отлично! Продолжайте дыхание и фокус ещё минуту.", reply_markup=main_menu())
    elif message.text == "➖ Немного":
        bot.send_message(message.chat.id, "Повторим дыхание 4-1-5 и заземление ещё минуту.", reply_markup=relief_kb())
    else:
        bot.send_message(message.chat.id, "Я с вами. Ещё минута дыхания, затем нажмите «🧰 10 техник».", reply_markup=main_menu())

@bot.message_handler(func=lambda m: m.text == "🧰 10 техник")
def on_tech_list(message):
    # Показываем краткий список техник и предлагаем ввести номер для подробности
    short = "\n".join([f"{i+1}. {t[0].split('. ',1)[1]}" for i,t in enumerate(TECHNIQUES)])
    intro = "🧰 <b>10 техник</b>\n\n" + short + "\n\nВведите номер (1-10) для подробной инструкции или нажмите «🔁 Сброс/Старт»."
    bot.send_message(message.chat.id, intro, parse_mode="HTML", reply_markup=main_menu())

# Приём номера техники: если пользователь пишет "1".."10" — показать деталь
@bot.message_handler(func=lambda m: m.text and m.text.strip().isdigit() and 1 <= int(m.text.strip()) <= 10)
def on_tech_number(message):
    idx = int(message.text.strip()) - 1
    title, text = TECHNIQUES[idx]
    bot.send_message(message.chat.id, f"<b>{title}</b>\n\n{text}", parse_mode="HTML", reply_markup=main_menu())

@bot.message_handler(func=lambda m: m.text == "ℹ️ Правда о ПА")
def on_truth(message):
    bot.send_message(message.chat.id, TRUTH, parse_mode="HTML")

@bot.message_handler(func=lambda m: m.text == "📋 План на день")
def on_plan(message):
    bot.send_message(message.chat.id, PLAN, parse_mode="HTML")

@bot.message_handler(func=lambda m: m.text == "👨‍⚕️ Помощь / Контакты")
def on_help(message):
    bot.send_message(message.chat.id, HELP)

@bot.message_handler(func=lambda m: True)
def fallback(message):
    bot.send_message(message.chat.id, "Выберите раздел ниже 👇", reply_markup=main_menu())

# === Запуск ===
print("🤖 NET PANIC Bot запущен…")
while True:
    try:
        bot.polling(none_stop=True, interval=0, timeout=30)
    except Exception as e:
        print("❌ Ошибка бота:", e)
        time.sleep(5)
