#!/bin/bash

echo "🔹 Останавливаем все старые процессы Python и Node.js ботов..."

# Убиваем все Python-боты
pkill -f "python3" 2>/dev/null || true

# Убиваем все Node.js-боты
pkill -f "node" 2>/dev/null || true

# Удаляем все старые run.pid файлы
find ~/bots/*/ -name "run.pid" -exec rm -f {} \;

echo "✅ Все старые процессы остановлены."
