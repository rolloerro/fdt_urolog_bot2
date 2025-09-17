#!/bin/bash

# -----------------------------
# Скрипт для запуска Python-ботов (3 "нервных" бота)
# -----------------------------

PYTHON_NERVOUS_BOTS=("Iron_nerves_bot" "net_panic_bot" "panictab_bot")

echo "🔹 Останавливаем старые процессы нервных Python-ботов..."
for bot in "${PYTHON_NERVOUS_BOTS[@]}"; do
    pid_file="$HOME/bots/$bot/run.pid"
    if [[ -f "$pid_file" ]]; then
        pid=$(cat "$pid_file")
        kill -TERM "$pid" 2>/dev/null || true
        sleep 2
        kill -0 "$pid" 2>/dev/null && kill -KILL "$pid" 2>/dev/null || true
        rm -f "$pid_file"
        echo "🛑 Python $bot остановлен -> $pid"
    fi
done

echo "🔹 Создаем папки logs для нервных Python-ботов..."
for bot in "${PYTHON_NERVOUS_BOTS[@]}"; do
    mkdir -p "$HOME/bots/$bot/logs"
done

echo "🔹 Запускаем нервные Python-боты..."
for bot in "${PYTHON_NERVOUS_BOTS[@]}"; do
    run_file="$HOME/bots/$bot/${bot}.py"
    if [[ -f "$run_file" ]]; then
        cd "$HOME/bots/$bot"
        source venv/bin/activate 2>/dev/null
        nohup python3 "$run_file" > logs/"$bot".log 2>&1 &
        echo $! > run.pid
        echo "🚀 Python $bot запущен (PID $(cat run.pid))"
    else
        echo "⚠️ Файл запуска не найден для $bot, пропускаем"
    fi
done

echo "✅ Нервные Python-боты обработаны. Логи: ~/bots/*/logs/"
