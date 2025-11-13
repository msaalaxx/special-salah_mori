from aiogram import types, Router

router = Router()

@router.message()
async def handle_other_messages(message: types.Message):
    await message.answer("Для начала регистрации используйте команду /start\nДля отмены регистрации - /cancel")