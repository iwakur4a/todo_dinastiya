from aiogram import  Router, F
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from datetime import datetime, date
import os
import database.requests as db
import app.state as st
from services.scheduler import edit_interval, remove_nudge
from config import WATER_GOAL_ML

router = Router()


@router.message(Command('start'))
async def get_user_id(message: Message):
    user_id = message.from_user.id
    await db.add_user_id(user_id)
    await message.answer('pr')


@router.message(Command('interval'))
async def get_interval_from_user(message: Message, state: FSMContext):
    await message.answer("какои интервал (в минутах)")
    await state.set_state(st.Interval.wait_interval)


@router.message(st.Interval.wait_interval)
async def update_interval_for_user(message: Message, state: FSMContext, scheduler):
    if not message.text or not message.text.isdigit():
        await message.answer("тока число")
        return

    user_id = message.from_user.id
    interval = int(message.text)

    await db.update_interval(user_id, interval)
    await edit_interval(scheduler, interval)
    await state.clear()
    await message.answer(f"интервал установлен: {interval}")


@router.callback_query(F.data == "amount")
async def send_amount(callback: CallbackQuery, state: FSMContext, scheduler):
    await callback.message.answer("скока скока")
    await state.set_state(st.Form.amount)
    await callback.answer()
    await remove_nudge(scheduler)


@router.message(st.Form.amount, F.text)
async def send_photo(message: Message, state: FSMContext):
    await state.update_data(amount=message.text)
    await state.set_state(st.Form.photo)
    await message.answer("жду фотьо")


@router.message(st.Form.photo, F.photo)
async def get_photo(message: Message, state: FSMContext):
    await state.update_data(photo=message.photo[-1].file_unique_id)
    user_id = message.from_user.id
    data = await state.get_data()
    amount = data.get("amount")
    photo_id = data.get("photo")
    photo = message.photo[-1]
    succes = await db.check_photo(photo_id)

    day = date.today()
    created_at = datetime.now()

    if succes:
        now_str = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        os.makedirs("photos", exist_ok=True)
        file_path = f"photos/{now_str}.jpg"
        await message.bot.download(photo, destination=file_path)
        await db.add_water(user_id, amount, photo_id, day, created_at)
        total = await db.get_today_total(user_id, day)
        await message.answer(f"выпито {total}мл/{WATER_GOAL_ML}мл")
        await state.clear()
    else:
        await message.answer("неть), отправь новую")
