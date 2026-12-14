# Juice Shop Performance Testing

(IN PROGRESS)

Load and stress testing for [OWASP Juice Shop](https://owasp.org/www-project-juice-shop/) 
using [Locust](https://locust.io/), with CI/CD via Jenkins.

## 🎯 Цель

Определить пропускную способность и точку отказа локального экземпляра Juice Shop.

## 🛠 Стек

| Технология | Назначение |
| :--- | :--- |
| **Locust** | Нагрузочное тестирование |
| **Docker** | Запуск Juice Shop |
| **Jenkins** | CI/CD |

## 🚀 Запуск

### 1. Запустить Juice Shop
```bash
docker compose up -d