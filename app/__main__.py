import asyncio
import logging
from aiogram import Bot, Dispatcher
from app.config import settings
from app.db import init_db
from app.handlers.menu import router

async def main():
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    if not settings.bot_token or settings.bot_token.startswith("PUT_"):
        raise RuntimeError("Set BOT_TOKEN in .env before starting the bot.")
    await init_db()
    bot = Bot(settings.bot_token)
    dp = Dispatcher()
    dp.include_router(router)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
