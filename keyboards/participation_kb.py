from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def get_participation_keyboard():
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Онлайн"), KeyboardButton(text="Офлайн")]
        ],
        resize_keyboard=True,
        one_time_keyboard=True
    )
    return keyboard