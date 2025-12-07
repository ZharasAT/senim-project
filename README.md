# Senim Test API
Небольшой backend-сервис на FastAPI с аутентификацией по JWT и системой отчётов.

## Функциональность
### Аутентификация (JWT)
Доступные эндпоинты:
- POST /auth/register - регистрация пользователя
- POST /auth/login - получение JWT
- GET /auth/me - профиль текущего пользователя

Особенности:
- пароли хранятся в хэшированном виде (bcrypt через Passlib);
- выдается JWT-токен c sub и role;
- роли: admin, staff (админа можно создать вручную через SQLite или при старте).

### Отчёты (Reports)
- POST /reports - создать отчёт
  Поля: category, message
  Также сохраняются user_id и created_at.
- GET /reports
  - admin — видит все отчёты
  - staff — видит только свои
Валидация:
- message не может быть пустым.

## Структура проекта
app/
 - main.py          # Точка входа FastAPI
 - database.py      # Подключение к SQLite + SessionLocal
 - models.py        # SQLAlchemy модели (User, Report)
 - schemas.py       # Pydantic-схемы
 - auth.py          # JWT логика и работа с пользователями
 - reports.py       # Маршруты и логика отчетов
 - __init__.py
app.db                # База данных (SQLite)
requirements.txt
README.md

## Установка и запуск
1. Установить зависимости
```bash

    pip install -r requirements.txt

```

2. Запустить приложение
```bash

    uvicorn app.main:app --reload

```

3. Открыть Swagger UI
```bash

    http://127.0.0.1:8000/docs

```

Примечания
- По умолчанию создается роль staff.
- Чтобы создать администратора, можно вручную изменить записть в таблице users:
```sql

    UPDATE users SET role="admin" WHERE id=1;

```
