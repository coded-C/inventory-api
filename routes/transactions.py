from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import models
from routes import schemas
from database import get_db

router = APIRouter(prefix="/transactions", tags=["Transactions"])


@router.post("/sale")
def create_sale(data: schemas.TransctionCreate, db: Session = Depends(get_db)):
    product = db.query(models.Product).filter(
        models.Product.id == data.product_id).first()

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    if product.quantity < data.quantity:
        raise HTTPException(
            status_code=409, detail="Not enough stock")

    product.quantity -= data.quantity

    transaction = models.Transaction(
        product_id=data.product_id,
        quantity_change=-data.quantity,
        type="sale"
    )

    db.add(transaction)
    db.commit()

    return {"message": "Sale recorded"}


@router.post("/restock")
def restock(data: schemas.TransctionCreate, db: Session = Depends(get_db)):
    product = db.query(models.Product).filter(
        models.Product.id == data.product_id).first()

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    product.quantity += data.quantity

    transaction = models.Transaction(
        product_id=data.product_id,
        quantity_change=data.quantity,
        type="restock"
    )

    db.add(transaction)
    db.commit()

    return {"message": "Stock updated"}


@router.get("/", response_model=list[schemas.TransactionResponse])
def get_transactions(db: Session = Depends(get_db)):
    transactions = db.query(models.Transaction).all()
    return transactions
