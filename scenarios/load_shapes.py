"""
Профили нагрузки для разных сценариев тестирования.
"""
from locust import LoadTestShape


class StepLoadShape(LoadTestShape):
    """
    Ступенчатый рост: 10 → 20 → 30 → 40 → 50 пользователей.
    Каждая ступень — 30 секунд.
    """
    stages = [
        {"duration": 30, "users": 10, "spawn_rate": 2},
        {"duration": 60, "users": 20, "spawn_rate": 2},
        {"duration": 90, "users": 30, "spawn_rate": 2},
        {"duration": 120, "users": 40, "spawn_rate": 2},
        {"duration": 150, "users": 50, "spawn_rate": 2},
    ]

    def tick(self):
        run_time = self.get_run_time()
        for stage in self.stages:
            if run_time < stage["duration"]:
                return (stage["users"], stage["spawn_rate"])
        return None  # остановить тест


class SpikeLoadShape(LoadTestShape):
    """
    Пиковая нагрузка: базовые 10 пользователей → резкий скачок до 100 → спад.
    """
    stages = [
        {"duration": 30, "users": 10, "spawn_rate": 1},
        {"duration": 60, "users": 100, "spawn_rate": 20},  # резкий скачок
        {"duration": 90, "users": 10, "spawn_rate": 5},   # спад
    ]

    def tick(self):
        run_time = self.get_run_time()
        for stage in self.stages:
            if run_time < stage["duration"]:
                return (stage["users"], stage["spawn_rate"])
        return None