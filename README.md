# Backend Django — Стартовый шаблон для практикантов

Шаблон для изучения Django + Django REST Framework с базой данных SQLite.

## Стек

- Python 3.10+
- Django 4.2
- Django REST Framework 3.15
- SQLite (встроенная БД)
- python-decouple (переменные окружения)

## Быстрый старт

### 1. Создание виртуального окружения

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 2. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 3. Настройка переменных окружения

```bash
# Скопируй .env.example в .env
copy .env.example .env   # Windows
cp .env.example .env     # macOS/Linux

# Отредактируй .env — замени SECRET_KEY на случайную строку
```

### 4. Применение миграций

```bash
python manage.py migrate
```

### 5. Создание суперпользователя (для /admin)

```bash
python manage.py createsuperuser
```

### 6. Запуск сервера

```bash
python manage.py runserver
```

API доступно на `http://127.0.0.1:8000/`

---

## Структура проекта

```
backend-django/
├── config/                 # Настройки проекта
│   ├── settings.py         # Конфигурация Django
│   ├── urls.py             # Главный роутер URL
│   └── wsgi.py             # WSGI-точка входа
├── apps/                   # Django-приложения
│   └── users/              # Приложение "Пользователи"
│       ├── models.py       # Модель Profile
│       ├── serializers.py  # DRF-сериализатор
│       ├── views.py        # API-представления
│       ├── urls.py         # URL-маршруты приложения
│       └── admin.py        # Регистрация в /admin
├── manage.py
├── requirements.txt
├── .env.example
└── .gitignore
```

---

## API Эндпоинты

| Метод  | URL                   | Описание                    |
|--------|-----------------------|-----------------------------|
| GET    | `/api/users/`         | Список всех профилей        |
| POST   | `/api/users/`         | Создать профиль             |
| GET    | `/api/users/{id}/`    | Получить профиль по ID      |
| PUT    | `/api/users/{id}/`    | Полное обновление профиля   |
| PATCH  | `/api/users/{id}/`    | Частичное обновление        |
| DELETE | `/api/users/{id}/`    | Удалить профиль             |

### Пример запроса (POST `/api/users/`)

```json
{
  "username": "john_doe",
  "full_name": "John Doe",
  "email": "john@example.com",
  "role": "intern",
  "bio": "Учусь разрабатывать на Django"
}
```

### Доступные значения `role`

- `intern` — Практикант
- `developer` — Разработчик
- `mentor` — Ментор

---

## Полезные команды Django

```bash
# Создать новое приложение
python manage.py startapp название_приложения

# Создать миграцию после изменения models.py
python manage.py makemigrations

# Применить миграции
python manage.py migrate

# Открыть Django Shell (интерактивный Python с контекстом проекта)
python manage.py shell

# Проверить ошибки конфигурации
python manage.py check
```

---

## Правила работы

- Не коммить файл `.env` и `db.sqlite3` — они в `.gitignore`
- После изменения `models.py` всегда запускай `makemigrations` + `migrate`
- Называй ветки в формате: `feature/название-задачи` или `fix/что-починил`
- Перед коммитом убедись, что `python manage.py check` не выдаёт ошибок

---

## Полезные ссылки

- [Документация Django](https://docs.djangoproject.com/ru/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [Встроенная документация API](http://127.0.0.1:8000/api/users/) — DRF Browsable API
