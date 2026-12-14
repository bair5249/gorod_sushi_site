import uuid
from fastapi import FastAPI, Depends, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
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
@app.get("/order/{dish_id}", response_class=HTMLResponse)
def order_form(dish_id: int, request: Request, db: Session = Depends(get_db)):
    dish = db.query(models.Dish).get(dish_id)
    if dish is None:
        raise HTTPException(status_code=404, detail="Блюдо не найдено")
    return templates.TemplateResponse(request, "order.html", {"dish": dish})


@app.post("/order")
def create_order(
    dish_id: int = Form(...),
    customer_name: str = Form(min_length=2, max_length=50),
    phone: str = Form(min_length=6, max_length=20),
    db: Session = Depends(get_db),
):
    dish = db.query(models.Dish).get(dish_id)
    if dish is None:
        raise HTTPException(status_code=404, detail="Блюдо не найдено")
    order = models.Order(customer_name=customer_name, phone=phone, dish_id=dish_id)
    db.add(order)
    db.commit()
    return RedirectResponse(url=f"/success/{order.id}", status_code=303)

@app.get("/success/{order_id}", response_class=HTMLResponse)
def order_success(order_id: int, request: Request, db: Session = Depends(get_db)):
    order = db.query(models.Order).get(order_id)
    if order is None:
        raise HTTPException(status_code=404, detail="Заказ не найден")
    return templates.TemplateResponse(request, "success.html", {"order": order})

