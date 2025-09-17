#!/bin/bash

# -----------------------------
# Скрипт для запуска всех Node.js-ботов
# -----------------------------

NODE_BOTS=("fdt_skin_bot_original" "fdt_urolog_bot_original" "radachlorin_bot" "radapharmaprice_bot")

echo "🔹 Останавливаем старые процессы Node.js-ботов..."
for bot in "${NODE_BOTS[@]}"; do
    pid_file="$HOME/bots/$bot/run.pid"
    if [[ -f "$pid_file" ]]; then
        pid=$(cat "$pid_file")
        kill -TERM "$pid" 2>/dev/null || true
        sleep 2
        kill -0 "$pid" 2>/dev/null && kill -KILL "$pid" 2>/dev/null || true
        rm -f "$pid_file"
        echo "🛑 Node.js $bot остановлен -> $pid"
    fi
done

echo "🔹 Создаем папки logs для Node.js-ботов..."
for bot in "${NODE_BOTS[@]}"; do
    mkdir -p "$HOME/bots/$bot/logs"
done

echo "🔹 Запускаем Node.js-ботов..."
for bot in "${NODE_BOTS[@]}"; do
    run_file="$HOME/bots/$bot/bot.js"
    if [[ -f "$run_file" ]]; then
        cd "$HOME/bots/$bot"
        nohup node "$run_file" > logs/"$bot".log 2>&1 &
        echo $! > run.pid
        echo "🚀 Node.js $bot запущен (PID $(cat run.pid))"
    else
        echo "⚠️ Файл запуска не найден для $bot, пропускаем"
    fi
done

echo "✅ Все Node.js-боты обработаны. Логи: ~/bots/*/logs/"
