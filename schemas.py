from datetime import date
from pydantic import BaseModel

class TransactionBase(BaseModel):
    title: str
    amount: float
    category: str
    date: date

class TransactionCreate(TransactionBase):
    pass

class Transaction(TransactionBase):
    id: int
    class Config:
        orm_mode = True
