from aiogram import types, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from states.registration_states import RegistrationForm

router = Router()

@router.message(Command("start"))
async def cmd_start(message: types.Message, state: FSMContext):
    await message.answer("Добро пожаловать на регистрацию на мероприятие!")
    await message.answer("Введите ваше имя:")
    await state.set_state(RegistrationForm.name)