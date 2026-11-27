import asyncio

import aiosqlite
from config import DB_PATH, Kind, ScheduleType


async def add_reminder(user_id: int, *,
                       text: str,
                       kind: Kind,
                       schedule_type: ScheduleType,
                       time_of_day: str | None,
                       interval_minutes: int | None,
                       next_run: int):
    async with aiosqlite.connect(DB_PATH) as db:
        row = await db.execute_insert("INSERT INTO reminders (user_id, text, kind, schedule_type, time_of_day, interval_minutes, next_run) VALUES(?, ?, ?, ?, ?, ?, ?)",
                                      (user_id, text, kind, schedule_type, time_of_day, interval_minutes, next_run))
        await db.commit()
    return row[0]


async def get_due_reminders(now: int):
    async with aiosqlite.connect(DB_PATH) as db:
        db.row_factory = aiosqlite.Row
        async with db.execute("SELECT * FROM reminders WHERE active = ? AND next_run <= ?", (1, now)
                              ) as cursor:
            async for rows in cursor:
                rows = await cursor.fetchall()
                return [dict(rows) for row in rows]
