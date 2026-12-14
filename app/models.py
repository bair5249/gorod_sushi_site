from sqlalchemy import Column, Integer, String, Float
from .database import Base


class Dish(Base):
    __tablename__ = "dishes"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)          # название: «Филадельфия»
    description = Column(String)                # описание
    price = Column(Float)                       # цена в рублях
    category = Column(String, default="роллы")  # роллы / пицца / напитки