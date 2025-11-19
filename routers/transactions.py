from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import schemas, crud
from database import SessionLocal

router = APIRouter(prefix="/transactions", tags=["Transactions"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=schemas.Transaction)
def create(item: schemas.TransactionCreate, db: Session = Depends(get_db)):
    return crud.create_transaction(db, item)

@router.get("/", response_model=list[schemas.Transaction])
def list_transactions(db: Session = Depends(get_db)):
    return crud.get_transactions(db)

@router.delete("/{id}")
def delete(id: int, db: Session = Depends(get_db)):
    return crud.delete_transaction(db, id)
