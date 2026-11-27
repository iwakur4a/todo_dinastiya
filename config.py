import os
from dotenv import load_dotenv
from enum import IntEnum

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
