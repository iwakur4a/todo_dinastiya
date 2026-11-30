from typing import Optional
import datetime
from sqlalchemy import BigInteger, String, JSON, Date, DateTime
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine


engine = create_async_engine(url='sqlite+aiosqlite:///db.sqlite3')

async_session = async_sessionmaker(engine)


# Базовый класс для всех моделей SQLAlchemy.
class Base(DeclarativeBase):
    pass


class Users(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(unique=True)
    interval: Mapped[int] = mapped_column(default=0)


class WaterBase(Base):
    __tablename__ = "water"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column()
    amount_ml: Mapped[int] = mapped_column()
    photo_file_id: Mapped[str] = mapped_column()
    day: Mapped[datetime.date] = mapped_column(Date)
    created_at: Mapped[datetime.datetime] = mapped_column(DateTime(timezone=True))


# Создаёт таблицы базы данных при запуске приложения.
async def async_main():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
