from aiogram import Bot
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from datetime import datetime, timedelta


from app.keyboard import build_reply_button
from database.requests import get_user_id, get_interval


async def send_reminder(bot: Bot, scheduler):
    users_id = await get_user_id()
    for user_id in users_id:
        await bot.send_message(user_id, "пора пить воду", reply_markup=build_reply_button())
    scheduler.pause_job("water")
    scheduler.add_job(nudge,
                      trigger="interval",
                      minutes=1,
                      start_date=datetime.now() + timedelta(minutes=5),
                      args=[bot],
                      id="nudge",
                      replace_existing=True,
                      )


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
                      minutes=999,
                      args=[bot, scheduler],
                      id="water",
                      )
    if interval > 0:
        scheduler.reschedule_job("water", trigger="interval", minutes=interval)
    return scheduler


async def edit_interval(scheduler, interval):
    interval = await get_interval_from_db()
    if interval > 0:
        scheduler.reschedule_job("water", trigger="interval", minutes=interval)
    else:
        scheduler.pause_job("water")


async def nudge(bot):
    users_id = await get_user_id()
    for user_id in users_id:
        await bot.send_message(user_id, "вооодаааа", reply_markup=build_reply_button())


async def pause_reminder(scheduler):
    scheduler.pause_job("water")


async def remove_nudge(scheduler: AsyncIOScheduler):
    interval = await get_interval_from_db()
    task = scheduler.get_job("nudge")
    if task:
        scheduler.remove_job("nudge")
        scheduler.reschedule_job("water", trigger="interval", minutes=interval)
