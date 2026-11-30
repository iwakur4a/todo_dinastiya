from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def build_reply_button():
    button = [[InlineKeyboardButton(text="скока выпила", callback_data="amount")]]

    keyboard = InlineKeyboardMarkup(inline_keyboard=button)
    return keyboard


def build_photo_button():
    button = [[InlineKeyboardButton(text="отправить фота", callback_data="photo")]]

    keyboard = InlineKeyboardMarkup(inline_keyboard=button)
    return keyboard
