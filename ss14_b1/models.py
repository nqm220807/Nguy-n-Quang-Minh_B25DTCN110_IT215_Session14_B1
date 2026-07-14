from sqlalchemy import Column, Integer, String, Float
from database import Base

class Product(Base):
    __tablename__ = 'products'
    id = Column(Integer, autoincrement = True, primary_key=True, index=True)
    name = Column(String(200))
    price = Column(Float)
    