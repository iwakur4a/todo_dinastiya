import asyncio
import logging
import os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher

from handlers.start import router
from database.db import init_db
from database.reminders import add_reminder, get_due_reminders

load_dotenv()

TOKEN = os.getenv("TOKEN")


# Запускает бота, создаёт таблицы базы данных и включает обработчики.
async def main():
    await init_db()
    asd = await get_due_reminders(1)
    print(asd)
    bot = Bot(token=TOKEN)
    dp = Dispatcher()
    dp.include_router(router)

    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.DEBUG)
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("exit")