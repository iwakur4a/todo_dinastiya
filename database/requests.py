from sqlalchemy import select, func, update

from database.models import async_session
from database.models import Users, WaterBase


async def add_user_id(user_id):
    async with async_session() as session:
        water = await session.scalar(
            select(Users)
            .where(Users.user_id == user_id)
        )
        if not water:
            session.add(Users(user_id=user_id))
            await session.commit()


async def check_photo(photo_file_id):
    async with async_session() as session:
        photo = await session.scalar(
            select(WaterBase)
            .where(WaterBase.photo_file_id == photo_file_id)
        )

        if not photo:
            return True
        else:
            return False


async def add_water(user_id, amount_ml, photo_file_id, day, created_at):
    async with async_session() as session:
        session.add(WaterBase(user_id=user_id,
                              amount_ml=amount_ml,
                              photo_file_id=photo_file_id,
                              day=day,
                              created_at=created_at))
        await session.commit()


async def get_today_total(user_id, day):
    async with async_session() as session:
        today = select(func.coalesce(func.sum(WaterBase.amount_ml), 0)).where(
            WaterBase.day == day, WaterBase.user_id == user_id)
        total = await session.scalar(today)

    return total


async def update_interval(user_id, interval):
    async with async_session() as session:
        stmt = (update(Users).where(Users.user_id == user_id).values(interval=interval))
        await session.execute(stmt)
        await session.commit()


async def get_user_id():
    async with async_session() as session:
        user_id = await session.execute(select(Users.user_id))
        return list(user_id.scalars().all())


async def get_interval():
    async with async_session() as session:
        interval = await session.execute(select(Users.interval))
        return list(interval.scalars().all())
