from aiogram import types, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext

router = Router()


@router.message(Command("cancel"))
async def cmd_cancel(message: types.Message, state: FSMContext):
    current_state = await state.get_state()
    if current_state is None:
        await message.answer("Регистрация не начата.")
        return

    await state.clear()
    await message.answer("Регистрация отменена.", reply_markup=types.ReplyKeyboardRemove())