"""
Сценарии поведения пользователей для нагрузочного тестирования.
"""
import random

from locust import HttpUser, between, task

from config.settings import BASE_URL, TEST_USER_EMAIL, TEST_USER_PASSWORD


class BrowsingUser(HttpUser):
    """Пользователь, который просматривает товары (лёгкая нагрузка)."""
    host = BASE_URL
    wait_time = between(1, 3)  # пауза между действиями

    @task(3)
    def view_products(self):
        """Просмотр списка товаров."""
        self.client.get("/rest/products/search?q=", name="/rest/products/search")

    @task(2)
    def view_single_product(self):
        """Просмотр конкретного товара."""
        product_id = random.randint(1, 10)
        self.client.get(
            f"/rest/products/{product_id}/reviews",
            name="/rest/products/{id}/reviews",
        )


class BuyingUser(HttpUser):
    """Пользователь, который логинится и добавляет товары в корзину."""
    host = BASE_URL
    wait_time = between(2, 5)

    def on_start(self):
        """Логин при старте пользователя."""
        response = self.client.post(
            "/rest/user/login",
            json={"email": TEST_USER_EMAIL, "password": TEST_USER_PASSWORD},
            name="/rest/user/login",
        )
        if response.status_code == 200:
            self.token = response.json()["authentication"]["token"]
            self.headers = {"Authorization": f"Bearer {self.token}"}
        else:
            self.token = None
            self.headers = {}

    @task(2)
    def browse_cart(self):
        """Просмотр корзины."""
        if self.token:
            self.client.get("/rest/basket/1", headers=self.headers, name="/rest/basket/{id}")

    @task(1)
    def add_to_basket(self):
        """Добавление товара в корзину."""
        if self.token:
            product_id = random.randint(1, 10)
            self.client.post(
                "/api/BasketItems",
                json={"ProductId": product_id, "BasketId": 1, "quantity": 1},
                headers=self.headers,
                name="/api/BasketItems",
            )