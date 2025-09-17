# import asyncio
# import os
# from aiogram import Bot, Dispatcher, F
# from aiogram.filters import CommandStart
# from aiogram.types import Message, WebAppInfo, InlineKeyboardMarkup, InlineKeyboardButton
# from dotenv import load_dotenv

# # Load environment variables
# load_dotenv()

# TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
# BASE_URL = os.getenv("BASE_URL", "http://localhost:8000")


# async def on_start(message: Message):
#     kb = InlineKeyboardMarkup(
#         inline_keyboard=[
#             [
#                 InlineKeyboardButton(
#                     text="🚀 Открыть InvestBotik",
#                     web_app=WebAppInfo(url=BASE_URL),
#                 )
#             ],
#             [
#                 InlineKeyboardButton(
#                     text="📊 Dashboard",
#                     web_app=WebAppInfo(url=f"{BASE_URL}/dashboard"),
#                 ),
#                 InlineKeyboardButton(
#                     text="📈 Акции",
#                     web_app=WebAppInfo(url=f"{BASE_URL}/stocks"),
#                 )
#             ]
#         ]
#     )
    
#     user_name = message.from_user.first_name or message.from_user.username or "Пользователь"
    
#     await message.answer(
#         f"👋 Добро пожаловать в InvestBotik, {user_name}!\n\n"
#         "📱 Откройте веб‑приложение для:\n"
#         "• Просмотра и покупки акций\n"
#         "• Управления счетами\n"
#         "• Отслеживания портфелей\n"
#         "• Анализа прибыли и убытков\n\n"
#         "Нажмите кнопку ниже для входа:",
#         reply_markup=kb,
#     )


# async def main():
#     if not TOKEN:
#         print("❌ Ошибка: TELEGRAM_BOT_TOKEN не установлен")
#         print("Создайте файл .env и добавьте: TELEGRAM_BOT_TOKEN=ваш_токен")
#         return
    
#     print(f"🤖 Запуск бота...")
#     print(f"🌐 WebApp URL: {BASE_URL}")
    
#     dp = Dispatcher()
#     bot = Bot(TOKEN)
#     dp.message.register(on_start, CommandStart())
    
#     try:
#         await dp.start_polling(bot)
#     except Exception as e:
#         print(f"❌ Ошибка запуска бота: {e}")


# if __name__ == "__main__":
#     asyncio.run(main())
