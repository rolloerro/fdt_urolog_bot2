#!/bin/bash

PY_BOTS=("fdt_bot" "fdt_ginecolog_bot" "fdt_practic_bot" "fdt_assessment_bot" "FDT_CalcBot" "net_panic_bot" "Iron_nerves_bot")

echo "🔹 Запускаем Python-ботов..."

for BOT in "${PY_BOTS[@]}"; do
    cd ~/bots/$BOT || continue
    mkdir -p logs
    source venv/bin/activate 2>/dev/null
    nohup python3 ${BOT}.py > logs/${BOT}.log 2>&1 &
    echo $! > run.pid
    echo "🚀 $BOT запущен (PID $(cat run.pid))"
done

echo "✅ Все Python-боты стартованы!"
