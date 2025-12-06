from fastapi import APIRouter, HTTPException, status, Query
from models import Transaction, TransactionCreate, Customer
from db import SessionDep
from sqlmodel import select

router = APIRouter()

@router.post("/transactions", tags=['transactions'])
async def create_transaction(transaction_data: TransactionCreate, session: SessionDep):
    transaction_data_dict = transaction_data.model_dump()
    customer = session.get(Customer, transaction_data_dict.get("customer_id"))
    if not customer:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Customer doesn't exist")
    transaction_db = Transaction.model_validate(transaction_data_dict)
    session.add(transaction_db)
    session.commit()
    session.refresh(transaction_db)
    print(transaction_db)
    return transaction_db

@router.get("/transactions", tags=['transactions'])
async def list_transaction(
    session: SessionDep, 
    skip: int = Query(0, description="registros a omitir"),
    limit: int = Query(10, description="cantidad de registros a mostrar")
):
    query = select(Transaction).offset(skip).limit(limit)
    transactions = session.exec(query).all()
    return transactions