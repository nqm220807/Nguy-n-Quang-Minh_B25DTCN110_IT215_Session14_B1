from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
import schemas
import service

router = APIRouter(prefix='/products', tags=['Products'])

@router.get('/')
def show_products(db: Session = Depends(get_db)):
    return service.get_products(db)

@router.get('/{product_id}')
def show_detail_product(product_id:int, db: Session = Depends(get_db)):
    return service.get_product_detail(product_id, db)

@router.post('/')
def add_product(product: schemas.ProductCreate, db: Session = Depends(get_db)):
    return service.create_product(product, db)

@router.put('/{product_id}')
def edit_product(product_id:int, product: schemas.ProductUpdate, db: Session = Depends(get_db)):
    return service.update_product(product_id, product, db)

@router.delete('/{product_id}')
def remove_product(product_id:int, db: Session = Depends(get_db)):
    return service.delete_product(product_id, db)
