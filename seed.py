from app.database import Base, engine, SessionLocal
from app import models

Base.metadata.create_all(bind=engine)

dishes = [
    {"name": "Филадельфия", "description": "Лосось, сливочный сыр, огурец", "price": 390, "category": "роллы"},
    {"name": "Калифорния", "description": "Снежный краб, авокадо, икра тобико", "price": 350, "category": "роллы"},
    {"name": "Запечённый с лососем", "description": "Рис, лосось, сырный соус, кунжут", "price": 320, "category": "роллы"},
    {"name": "Пепперони", "description": "Томатный соус, моцарелла, салями", "price": 450, "category": "пицца"},
    {"name": "Четыре сыра", "description": "Моцарелла, дорблю, пармезан, чеддер", "price": 520, "category": "пицца"},
]

db = SessionLocal()
for item in dishes:
    db.add(models.Dish(**item))
db.commit()
db.close()

print("Меню добавлено:", len(dishes), "блюд")
