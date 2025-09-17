# InvestBotik

Веб‑сервис на FastAPI + Telegram бот (WebApp) для учёта инвестиций: пользователи, счета, портфели, операции (пополнения, выводы, покупки/продажи), котировки MOEX и расчёт PnL.

## Запуск

1. Python 3.11+
2. Установить зависимости:

```bash
pip install -r requirements.txt
```

3. Создать файл `.env` по аналогии с переменными:

- `APP_NAME=InvestBotik`
- `ENV=dev`
- `SECRET_KEY=change_this_secret`
- `DATABASE_URL=sqlite+aiosqlite:///./investbotik.db`
- `TELEGRAM_BOT_TOKEN=<ваш_токен>`
- `BASE_URL=http://localhost:8000`

4. Запустить API:

```bash
uvicorn app.main:app --reload
```

5. Запустить Telegram бота в отдельном терминале:

```bash
python -m bot.bot
```

Откройте `http://localhost:8000` в браузере. В боте нажмите «Открыть InvestBotik».

## Структура

- `app/` — FastAPI приложение (роуты, шаблоны, статика)
- `services/` — интеграции и внешние сервисы (MOEX)
- `bot/` — Telegram бот (aiogram v3)

## Дальше

- Добавить модели БД, CRUD и схемы
- Импорт и хранение ~300 российских акций (MOEX)
- Страницы: акции, счёта, портфели, операции
- Расчёт прибыли/убытка по счетам, портфелям и в целом
- Авторизация пользователей
