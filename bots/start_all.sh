#!/bin/bash
# ==============================================
# Скрипт запуска всех 11 Java-ботов с компиляцией
# ==============================================

echo "▶️ Останавливаем все текущие Java-боты..."
pkill -f 'java -jar' 2>/dev/null
sleep 2

# =============================
# Компиляция всех ботов через Maven
# =============================
bots=(
    fdt_bot
    fdt_assessment
    fdt_practice
    fdt_gynecolog_bot
    fdt_price_bot
    fdt_calcbot
    net_panic_bot
    iron_nerves
    panictab_bot
    urolog_bot
    radachlorin_bot
)

echo "🔹 Компиляция всех ботов..."
for bot in "${bots[@]}"; do
    echo "   Подготавливаем $bot..."
    cd $bot
    mvn clean package
    cd ..
done

# =============================
# Запуск всех ботов в фоне
# =============================
echo "▶️ Запускаем всех 11 ботов..."
for bot in "${bots[@]}"; do
    echo "   Запускаем $bot..."
    java -jar $bot/target/$bot.jar &
done

wait
echo "✅ Все 11 ботов запущены! Логи пишутся в ~/bots/*/logs/"
