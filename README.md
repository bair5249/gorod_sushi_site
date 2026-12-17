# Город Суши — сайт доставки

Учебный проект: сайт пиццерии/суши на FastAPI с настоящей базой данных PostgreSQL (в Docker), миграциями Alembic, пользователями и админкой.

## Стек

| Компонент | Технология |
|---|---|
| Backend | Python 3.11+, FastAPI |
| Шаблоны | Jinja2 |
| База данных | PostgreSQL 16 (контейнер Docker) |
| ORM | SQLAlchemy 2.x |
| Миграции | Alembic |
| Запуск | uvicorn (через run.py) |
| Админка | SQLAdmin (планируется) |
| Версионирование | Git |

## Архитектура

### Структура каталогов

```
gorod_sushi_site/
├── app/
│   ├── __init__.py
│   ├── main.py          # FastAPI-приложение, маршруты
│   ├── database.py      # engine, SessionLocal, Base
│   ├── models.py        # SQLAlchemy-модели (Dish, Order, User...)
│   └── templates/       # Jinja2-шаблоны страниц
├── migrations/          # Alembic-миграции
│   ├── env.py
│   └── versions/
├── seed.py              # наполнение базы тестовыми блюдами
├── run.py               # точка запуска uvicorn
├── docker-compose.yml   # Postgres 16 + volume
├── alembic.ini          # конфиг Alembic
├── requirements.txt     # зафиксированные зависимости (pip freeze)
├── README.md
└── .env                 # секреты (не в Git)
```

### Слои

1. **HTTP-слой** — `app/main.py`: маршруты FastAPI, отдают HTML через Jinja2 и принимают формы.
2. **Слой данных** — `app/models.py` + `app/database.py`: ORM-модели и подключение к базе.
3. **Миграции** — `migrations/`: схема базы управляется Alembic, а не `create_all`.
4. **Инфраструктура** — `docker-compose.yml`: база крутится в контейнере, данные живут в named volume.

### Модели данных (итоговый вид)

| Модель | Поля | Назначение |
|---|---|---|
| `Dish` | id, name, description, price, category | Блюда меню |
| `User` | id, email/username, hashed_password, role | Пользователи; role: user/admin |
| `Order` | id, user_id (FK → users), created_at, total | Заказ пользователя |
| `OrderItem` | id, order_id (FK → orders), dish_id (FK → dishes), quantity, price | Позиции заказа |

### Планируемые маршруты

| Маршрут | Назначение | Доступ |
|---|---|---|
| `/` | Главная / меню | все |
| `/register`, `/login`, `/logout` | Аккаунт | все / гость |
| `/cart` | Корзина пользователя | залогиненные |
| `/order` | Оформление заказа | залогиненные |
| `/admin` | Админка SQLAdmin | только role=admin |

## Дорожная карта

- [x] Базовый сайт: меню, заказ одного блюда на SQLite
- [x] Git, ветки, коммиты
- [x] Решение: откат корзины, перенос на PostgreSQL
- [ ] Этап 1. Postgres в Docker (docker-compose, psycopg2, строка подключения)
- [ ] Этап 2. Alembic: init, первая миграция, seed на Postgres
- [ ] Этап 3. Пользователи: модель User, регистрация/логин, роли; миграция на живой базе; SQLAdmin с правами админа
- [ ] Этап 4. Корзина: привязана к пользователю, Order + OrderItem, миграция на живой базе
- [ ] Этап 5. Причёсывание: секреты в .env, README по запуску

## Порядок этапов и почему

1. **Postgres раньше Alembic** — миграции настраиваем сразу под ту базу, с которой живём.
2. **Alembic раньше корзины** — смена схемы («заказ + позиции») делается миграцией на живой базе, а не удалением базы.
3. **Пользователи раньше корзины** — корзина привязывается к user_id с самого начала, без переделок.
4. **Админка вместе с пользователями** — права опираются на роль в users.

## Запуск проекта

```bash
# 1. Поднять базу
docker compose up -d

# 2. Активировать venv
.\venv\Scripts\Activate.ps1

# 3. Применить миграции
alembic upgrade head

# 4. Наполнить меню
python seed.py

# 5. Запустить сайт
python run.py
```

Сайт: http://127.0.0.1:8000

## Соглашения

- Схему создаёт и меняет только Alembic; `create_all` в коде не используется.
- Пароли хранятся только хешированными (bcrypt).
- Секреты и пароли — в `.env`, файл не коммитится.
- Каждая смена схемы моделей сопровождается миграцией и коммитом.
