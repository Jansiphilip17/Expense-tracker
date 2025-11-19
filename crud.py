from sqlalchemy.orm import Session
import models, schemas

def create_transaction(db: Session, item: schemas.TransactionCreate):
    db_item = models.Transaction(**item.dict())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item


def get_transactions(db: Session):
    return db.query(models.Transaction).all()


def delete_transaction(db: Session, transaction_id: int):
    item = db.query(models.Transaction).filter(models.Transaction.id == transaction_id).first()
    if item:
        db.delete(item)
        db.commit()
    return item
