#!/bin/bash

# -----------------------------
# Железобетонный старт всех ботов
# -----------------------------

# Списки ботов
PYTHON_BOTS=("fdt_bot" "fdt_ginecolog_bot" "fdt_practic_bot" "fdt_assessment_bot" "FDT_CalcBot" "net_panic_bot" "Iron_nerves_bot" "panictab_bot" "price_bot" "radachlorin_bot" "radapharmaprice_bot")
NODE_BOTS=("fdt_skin_bot_original" "fdt_urolog_bot_original")

# -----------------------------
# 1️⃣ Убиваем старые процессы
# -----------------------------
echo "🔹 Останавливаем старые процессы Python и Node.js..."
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

# -----------------------------
# 2️⃣ Создаем папки logs
# -----------------------------
echo "🔹 Создаем папки logs..."
for bot in "${PYTHON_BOTS[@]}"; do
    mkdir -p "$HOME/bots/$bot/logs"
done
for bot in "${NODE_BOTS[@]}"; do
    mkdir -p "$HOME/bots/$bot/logs"
done

# -----------------------------
# 3️⃣ Запуск Python-ботов
# -----------------------------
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

# -----------------------------
# 4️⃣ Запуск Node.js-ботов
# -----------------------------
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

echo "✅ Все боты обработаны. Логи: ~/bots/*/logs/, PID: ~/bots/*/run.pid"
