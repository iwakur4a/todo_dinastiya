import aiosqlite
from config import DB_PATH, Kind, ScheduleType


async def init_db():
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("""
CREATE TABLE IF NOT EXISTS reminders (
id INTEGER PRIMARY KEY,
user_id INTEGER NOT NULL,
text TEXT NOT NULL,
kind INTEGER NOT NULL,
schedule_type INTEGER NOT NULL,
time_of_day TEXT,
interval_minutes INTEGER,
next_run INTEGER NOT NULL,
active INTEGER NOT NULL DEFAULT 1,
last_nag_at INTEGER
)
""")
        await db.commit()
