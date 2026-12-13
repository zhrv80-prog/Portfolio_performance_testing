"""
Точка входа для Locust.

Импортирует сценарии пользователей и профили нагрузки,
чтобы Locust мог их найти при запуске без флага `-f`.

Запуск:
    locust                          # интерактивный режим (веб-интерфейс)
    locust --headless -u 5 -r 1 -t 30s   # headless-режим
    locust --class-picker           # выбор класса в веб-интерфейсе

Документация:
    https://docs.locust.io/en/stable/configuration.html
"""
from scenarios.user_flows import BrowsingUser, BuyingUser  # noqa: F401
from scenarios.load_shapes import StepLoadShape, SpikeLoadShape  # noqa: F401