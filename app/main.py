from typing import Annotated
from urllib.error import HTTPError
import zoneinfo
import time
from fastapi import FastAPI, Request, Depends, status, HTTPException
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from datetime import datetime
from models import Invoice
from db import SessionDep, create_all_tables
from sqlmodel import select
from typing import Annotated

from .routers import customers, transactions, plans

app = FastAPI(lifespan=create_all_tables)
app.include_router(customers.router)
app.include_router(transactions.router)
app.include_router(plans.router)

@app.middleware("http")
async def log_request_time(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    print(f">> Request: {request.url} completed in: {process_time:.4f} seconds")
    return response

security = HTTPBasic()

@app.get("/")
async def root(credentials: Annotated[HTTPBasicCredentials, Depends(security)]):
    print(credentials)
    if credentials.username == "asd" and credentials.password == "asd":
        return {"message": f"Hola {credentials.username}"}
    else:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)

country_time = {
    "CO": "America/Bogota",
    "MX": "America/Mexico_City",
    "AR": "America/Argentina/Buenos_Aires"
}

@app.get("/time/{iso_code}")
async def get_time_iso_code(iso_code: str):
    iso = iso_code.upper()
    timezone_str = country_time.get(iso)
    print(iso)
    print(timezone_str)
    tz = zoneinfo.ZoneInfo(timezone_str)
    return {"time": datetime.now(tz)}



# @app.post("/invoices")
# async def create_invoices(invoice_data: Invoice):
#     print(invoice_data)
#     return invoice_data