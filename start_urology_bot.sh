#!/bin/bash

BOT_DIR=~/bots/fdt_urolog_bot_original
LOG_DIR="$BOT_DIR/logs"
START_FILE="$BOT_DIR/bot.js"   # <-- реальный файл запуска

# Проверка наличия файла запуска
if [ ! -f "$START_FILE" ]; then
  echo "❌ Файл запуска $START_FILE не найден!"
  exit 1
fi

# Создаём папку для логов, если нет
mkdir -p "$LOG_DIR"

# Запускаем бота в фоне с логами
nohup node "$START_FILE" > "$LOG_DIR/bot.log" 2>&1 &

echo "✅ Бот запущен! Логи: $LOG_DIR/bot.log"
