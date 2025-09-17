#!/bin/bash

# -----------------------------
# Скрипт для запуска Python-ботов (основные 6 ботов)
# -----------------------------

PYTHON_BOTS=("fdt_bot" "fdt_ginecolog_bot" "fdt_practic_bot" "fdt_assessment_bot" "FDT_CalcBot" "price_bot")

echo "🔹 Останавливаем старые процессы Python..."
for bot in "${PYTHON_BOTS[@]}"; do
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

echo "🔹 Создаем папки logs для Python-ботов..."
for bot in "${PYTHON_BOTS[@]}"; do
    mkdir -p "$HOME/bots/$bot/logs"
done

echo "🔹 Запускаем Python-ботов..."
for bot in "${PYTHON_BOTS[@]}"; do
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

echo "✅ Python-боты обработаны. Логи: ~/bots/*/logs/"
