import asyncio
import logging
from aiogram import Bot, Dispatcher

from handlers import main_router, categories_router

BOT_TOKEN = "Вставь свой токен, и проверь работает ли"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

dp.include_router(main_router)
dp.include_router(categories_router)

async def main():
    logging.basicConfig(level=logging.INFO)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())