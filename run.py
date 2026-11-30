import asyncio
import logging
import os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher

from app.handlers import router
from database.models import async_main
from services.scheduler import setup_scheduler

load_dotenv()

TOKEN = os.getenv("TOKEN")


# Запускает бота, создаёт таблицы базы данных и включает обработчики.
async def main():
    await async_main()
    bot = Bot(token=TOKEN)
    dp = Dispatcher()
    dp.include_router(router)
    scheduler = await setup_scheduler(bot)
    scheduler.start()

    await dp.start_polling(bot, scheduler=scheduler)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("exit")
