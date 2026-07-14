from itertools import product

from fastapi import HTTPException
from sqlalchemy.orm import Session 
from models import Product
from schemas import ProductCreate, ProductUpdate

def get_products(db: Session):
    return db.query(Product).all()

def get_product_detail(product_id:int, db: Session):
    product = db.query(Product).filter(Product.id == product_id).first()

    if product is None:
        raise HTTPException(
            status_code=404,
            detail= 'Product not found'
        )
    return product

def create_product(product: ProductCreate, db: Session):
    new_product = Product(
        name = product.name,
        price = product.price
    )

    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product

def update_product(product_id:int, product: ProductUpdate, db: Session):
    db_product = db.query(Product).filter(Product.id == product_id).first()

    if db_product is None:
        raise HTTPException(status_code=404, detail="Product not found")

    db_product.name = product.name
    db_product.price = product.price

    db.commit()
    db.refresh(db_product)
    return db_product

def delete_product(product_id: int, db: Session):
    db_product = db.query(Product).filter(Product.id == product_id).first()

    if db_product is None:
        raise HTTPException(
            status_code=404, 
            detail="Product not found"
        )

    db.delete(db_product)
    db.commit()
    return {
        "message": "Delete product successfully"
        }