import os
from dotenv import load_dotenv
from enum import IntEnum
from datetime import datetime, date

load_dotenv()

BOT_TOKEN = os.getenv("TOKEN")
DB_PATH = "data_base.db"
CHECK_INTERVAL = 30


class Kind(IntEnum):
    SOFT = 777
    STRICT = 666


class ScheduleType(IntEnum):
    NO_REPEAT = 17106
    EVERY_N_TIME = 171
    EVERY_DAY = 847


WATER_GOAL_ML = 2000

day = date.today()
created_at = datetime.now()


now_str = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
os.makedirs("photos", exist_ok=True)
file_path = f"photos/{now_str}.jpg"
