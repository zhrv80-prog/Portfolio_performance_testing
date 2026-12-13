import os

BASE_URL = os.getenv("JUICE_SHOP_URL", "http://localhost:3000")
TEST_USER_EMAIL = os.getenv("JUICE_SHOP_EMAIL", "test@test.com")
TEST_USER_PASSWORD = os.getenv("JUICE_SHOP_PASSWORD", "Test1234!")