#!/bin/bash
# Остановка медботов если они запущены
pkill -f FDT_CalcBot.py
pkill -f fdt_bot.py
pkill -f price_bot.py
pkill -f fdt_ginecolog_bot.py

# Запуск ботов в фоне
nohup python3 FDT_CalcBot.py > logs/FDT_CalcBot.log 2>&1 &
nohup python3 fdt_bot.py > logs/fdt_bot.log 2>&1 &
#!/bin/bash
# Остановка медботов если они запущены
pkill -f FDT_CalcBot.py
pkill -f fdt_bot.py
pkill -f price_bot.py
pkill -f fdt_ginecolog_bot.py

# Запуск ботов в фоне
nohup python3 FDT_CalcBot.py > logs/FDT_CalcBot.log 2>&1 &
nohup python3 fdt_bot.py > logs/fdt_bot.log 2>&1 &
nohup python3 price_bot.py > logs/price_bot.log 2>&1 &
nohup python3 fdt_ginecolog_bot.py > logs/fdt_ginecolog_bot.log 2>&1 &

echo "✅ Все медботы запущены."
nohup python3 price_bot.py > logs/price_bot.log 2>&1 &
nohup python3 fdt_ginecolog_bot.py > logs/fdt_ginecolog_bot.log 2>&1 &

echo "✅ Все медботы запущены."
#!/bin/bash
# Остановка старых процессов
for bot in FDT_CalcBot.py fdt_bot.py price_bot.py fdt_ginecolog_bot.py; do
    pkill -f $bot
done

# Создание папки логов
mkdir -p logs

# Запуск ботов
nohup python3 FDT_CalcBot.py > logs/FDT_CalcBot.log 2>&1 &
nohup python3 fdt_bot.py > logs/fdt_bot.log 2>&1 &
nohup python3 price_bot.py > logs/price_bot.log 2>&1 &
nohup python3 fdt_ginecolog_bot.py > logs/fdt_ginecolog_bot.log 2>&1 &

echo "✅ Все медботы запущены."
