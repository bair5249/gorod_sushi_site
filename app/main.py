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
def home(request: Request, db: Session = Depends(get_db)):
    dishes = db.query(models.Dish).all()
    return templates.TemplateResponse(
        request,
        "index.html",
        {"dishes": dishes},
    )
