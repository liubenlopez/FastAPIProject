from fastapi import APIRouter
from models import Plan
from db import SessionDep
from sqlmodel import select

router = APIRouter()

@router.post('/plans', tags=['plans'])
async def create_plan(plan_data: Plan, session: SessionDep):
    plan_db = Plan.model_validate(plan_data.model_dump())
    session.add(plan_db)
    session.commit()
    session.refresh(plan_db)
    return plan_db

@router.get("/plans", tags=['plans'])
async def list_plan(session: SessionDep):
    query = select(Plan)
    plans_db = session.exec(query).all()
    return plans_db