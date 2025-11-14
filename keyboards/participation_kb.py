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

def get_contact_method_keyboard():
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Telegram"), KeyboardButton(text="WhatsApp")],
            [KeyboardButton(text="Телефон"), KeyboardButton(text="Email")],
            [KeyboardButton(text="Любой способ")]
        ],
        resize_keyboard=True,
        one_time_keyboard=True
    )
    return keyboard

def get_share_contact_keyboard():
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📱 Отправить контакт", request_contact=True)]
        ],
        resize_keyboard=True,
        one_time_keyboard=True
    )
    return keyboard