from aiogram import Bot
from apscheduler.schedulers.asyncio import AsyncIOScheduler

from app.keyboard import build_reply_button
from database.requests import get_user_id, get_interval


async def send_reminder(bot: Bot):
    users_id = await get_user_id()
    for user_id in users_id:
        await bot.send_message(user_id, "пора пить воду", reply_markup=build_reply_button())


async def get_interval_from_db():
    intervals = await get_interval()
    interval = 0
    for i in intervals:
        if i > 0:
            interval = i
    return interval


async def setup_scheduler(bot):
    interval = await get_interval_from_db()
    scheduler = AsyncIOScheduler()
    scheduler.add_job(send_reminder,
                      trigger="interval",
                      minutes=interval,
                      args=[bot],
                      id="water")
    return scheduler


async def edit_interval(scheduler, interval):
    intervals = await get_interval()
    for i in intervals:
        if i > 0:
            interval = i
    if interval > 0:
        scheduler.reschedule_job("water", trigger="interval", minutes=interval)
    else:
        scheduler.pause_job("water")
