# Furniture Price Tracker

Система автоматического трекинга цен на мебель с крупных интернет-магазинов.

## Установка

### 1. Создание виртуального окружения

```bash
# Создание виртуального окружения
python -m venv venv

# Активация виртуального окружения
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate
```

### 2. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 3. Настройка конфигурации

```bash
# Скопировать пример конфигурации
copy .env.example .env

# Отредактировать .env файл с вашими настройками
```

### 4. Настройка базы данных

Убедитесь, что PostgreSQL установлен и запущен, затем создайте базу данных:

```sql
CREATE DATABASE furniture_tracker;
CREATE DATABASE furniture_tracker_dev;
CREATE DATABASE furniture_tracker_test;
```

## Запуск

```bash
python app.py
```

## Тестирование

```bash
pytest
```

## Структура проекта

```
furniture-price-tracker/
├── app/
│   ├── models/          # Модели данных
│   ├── parsers/         # Парсеры для каждого магазина
│   ├── scheduler/       # Планировщик задач
│   ├── web/            # Веб-интерфейс
│   └── utils/          # Утилиты
├── tests/              # Тесты
├── config/             # Конфигурация
├── logs/               # Логи (создается автоматически)
├── requirements.txt    # Зависимости
└── app.py             # Точка входа
```