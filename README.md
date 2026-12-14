# GOROD_SUSHI_SITE

Сайт пиццерии/суши на FastAPI — мой первый проект для портфолио.

## Технологии
- Python + FastAPI
- Uvicorn (сервер)
- SQLAlchemy (работа с базой)
- Jinja2 (шаблоны)

## Как запустить
1. Создай виртуальное окружение: `python -m venv venv`
2. Активируй: `venv\Scripts\activate` (Windows)
3. Установи зависимости: `pip install -r requirements.txt`
4. Запусти: `uvicorn app.main:app --reload`
5. Открой: `http://127.0.0.1:8000`

## Статус
- [x] Настроен проект и структура папок
- [x] Подключён Git, первый коммит
- [ ] Страница меню с карточками роллов
- [ ] База данных для заказов