from fastapi import FastAPI, Depends, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from .database import Base, engine, get_db
from . import models

Base.metadata.create_all(bind=engine)  # создаёт таблицы, если их нет

app = FastAPI()
templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <html>
        <head>
            <style>
                body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background: #f5f5f5; color: #333; text-align: center; padding: 40px; }
                h1 { color: #d32f2f; margin-bottom: 10px; }
                .subtitle { color: #666; margin-top: 0; font-size: 1.2rem; }
                .btn { display: inline-block; margin-top: 30px; padding: 12px 24px; background: #d32f2f; color: white; text-decoration: none; border-radius: 6px; font-weight: bold; }
                .btn:hover { background: #b71c1c; }
            </style>
        </head>
        <body>
            <h1>🍣 Город Суши</h1>
            <p class="subtitle">Свежайшие роллы и пицца с доставкой</p>
            <a href="/docs" class="btn">Посмотреть API</a>
        </body>
    </html>
    """