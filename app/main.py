from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
#from fastapi.middleware.sessions import SessionMiddleware
from pydantic import BaseModel
from app.core.config import settings
from app.core.database import engine, Base
#from app.middleware.telegram import TelegramWebAppMiddleware
from app.routers import pages
import asyncio

app = FastAPI(title=settings.app_name)

# Add session middleware
#app.add_middleware(SessionMiddleware, secret_key=settings.secret_key)

# Add Telegram WebApp middleware
#app.add_middleware(TelegramWebAppMiddleware)

app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")

app.include_router(pages.router)


@app.on_event("startup")
async def startup_event():
    """Initialize database tables"""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


class HealthResponse(BaseModel):
    status: str


@app.get("/health", response_model=HealthResponse)
async def health() -> HealthResponse:
    return HealthResponse(status="ok")
