#!/bin/bash
# Запуск нагрузочного теста с параметрами

USERS=${1:-5}
SPAWN_RATE=${2:-1}
RUN_TIME=${3:-30s}
HOST=${4:-http://localhost:3000}

echo "🚀 Запуск Locust: users=$USERS, spawn_rate=$SPAWN_RATE, time=$RUN_TIME"
locust -f scenarios/user_flows.py \
    --headless \
    --users $USERS \
    --spawn-rate $SPAWN_RATE \
    --run-time $RUN_TIME \
    --host $HOST \
    --html reports/report.html