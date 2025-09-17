from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
#from fastapi.middleware.sessions import SessionMiddleware
from pydantic import BaseModel
from app.core.config import settings
from app.core.database import engine, Base
from app.middleware.telegram import TelegramWebAppMiddleware
from app.routers import pages
import asyncio
import os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message, WebAppInfo, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram_fastapi_server import SimpleRequestHandler  # For FastAPI webhook handling

load_dotenv()  # Load env vars

app = FastAPI(title=settings.app_name)

# Add middlewares
#app.add_middleware(SessionMiddleware, secret_key=settings.secret_key)
#app.add_middleware(TelegramWebAppMiddleware)

app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")

app.include_router(pages.router)

# Aiogram setup
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
BASE_URL = "https://speymell.pythonanywhere.com"  # Your PA domain (update in .env or settings if needed)
bot = Bot(TOKEN)
dp = Dispatcher()

# Register your /start handler from bot.py
async def on_start(message: Message):
    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🚀 Открыть InvestBotik",
                    web_app=WebAppInfo(url=BASE_URL),
                )
            ],
            [
                InlineKeyboardButton(
                    text="📊 Dashboard",
                    web_app=WebAppInfo(url=f"{BASE_URL}/dashboard"),
                ),
                InlineKeyboardButton(
                    text="📈 Акции",
                    web_app=WebAppInfo(url=f"{BASE_URL}/stocks"),
                )
            ]
        ]
    )
    
    user_name = message.from_user.first_name or message.from_user.username or "Пользователь"
    
    await message.answer(
        f"👋 Добро пожаловать в InvestBotik, {user_name}!\n\n"
        "📱 Откройте веб‑приложение для:\n"
        "• Просмотра и покупки акций\n"
        "• Управления счетами\n"
        "• Отслеживания портфелей\n"
        "• Анализа прибыли и убытков\n\n"
        "Нажмите кнопку ниже для входа:",
        reply_markup=kb,
    )

dp.message.register(on_start, CommandStart())

# Integrate aiogram with FastAPI for webhooks
webhook_path = "/telegram/webhook"  # Custom path for Telegram updates
SimpleRequestHandler(dispatcher=dp, bot=bot).register(app, path=webhook_path)

# Startup/shutdown events
@app.on_event("startup")
async def startup_event():
    """Initialize database and set webhook"""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    
    # Set Telegram webhook
    webhook_url = f"{BASE_URL}{webhook_path}"
    await bot.set_webhook(url=webhook_url, drop_pending_updates=True)

@app.on_event("shutdown")
async def shutdown_event():
    """Clean up webhook"""
    await bot.delete_webhook()

class HealthResponse(BaseModel):
    status: str

@app.get("/health", response_model=HealthResponse)
async def health() -> HealthResponse:
    return HealthResponse(status="ok")