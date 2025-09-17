from datetime import datetime
from fastapi import APIRouter, Request, Depends
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.core.database import get_db
from app.core.auth import get_current_user, require_auth
from app.models.user import User
from app.models.account import Account
from app.models.portfolio import Portfolio
from typing import Optional


templates = Jinja2Templates(directory="app/templates")
router = APIRouter()


@router.get("/", response_class=HTMLResponse)
async def index(
    request: Request,
    current_user: Optional[User] = Depends(get_current_user)
):
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "year": datetime.utcnow().year,
            "title": "InvestBotik",
            "user": current_user,
        },
    )


@router.get("/dashboard", response_class=HTMLResponse)
async def dashboard(
    request: Request,
    current_user: User = Depends(require_auth),
    db: AsyncSession = Depends(get_db)
):
    # Get user's accounts and portfolios
    accounts_result = await db.execute(
        select(Account).where(Account.user_id == current_user.id, Account.is_active == True)
    )
    accounts = accounts_result.scalars().all()
    
    portfolios_result = await db.execute(
        select(Portfolio).where(Portfolio.user_id == current_user.id, Portfolio.is_active == True)
    )
    portfolios = portfolios_result.scalars().all()
    
    return templates.TemplateResponse(
        "dashboard.html",
        {
            "request": request,
            "year": datetime.utcnow().year,
            "title": "Dashboard - InvestBotik",
            "user": current_user,
            "accounts": accounts,
            "portfolios": portfolios,
        },
    )


@router.get("/stocks", response_class=HTMLResponse)
async def stocks(
    request: Request,
    current_user: Optional[User] = Depends(get_current_user)
):
    return templates.TemplateResponse(
        "stocks.html",
        {
            "request": request,
            "year": datetime.utcnow().year,
            "title": "Акции - InvestBotik",
            "user": current_user,
        },
    )


@router.get("/accounts", response_class=HTMLResponse)
async def accounts(
    request: Request,
    current_user: User = Depends(require_auth),
    db: AsyncSession = Depends(get_db)
):
    accounts_result = await db.execute(
        select(Account).where(Account.user_id == current_user.id, Account.is_active == True)
    )
    accounts = accounts_result.scalars().all()
    
    return templates.TemplateResponse(
        "accounts.html",
        {
            "request": request,
            "year": datetime.utcnow().year,
            "title": "Счета - InvestBotik",
            "user": current_user,
            "accounts": accounts,
        },
    )


@router.get("/portfolios", response_class=HTMLResponse)
async def portfolios(
    request: Request,
    current_user: User = Depends(require_auth),
    db: AsyncSession = Depends(get_db)
):
    portfolios_result = await db.execute(
        select(Portfolio).where(Portfolio.user_id == current_user.id, Portfolio.is_active == True)
    )
    portfolios = portfolios_result.scalars().all()
    
    return templates.TemplateResponse(
        "portfolios.html",
        {
            "request": request,
            "year": datetime.utcnow().year,
            "title": "Портфели - InvestBotik",
            "user": current_user,
            "portfolios": portfolios,
        },
    )
