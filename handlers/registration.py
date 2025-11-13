from aiogram import types, Router, F
from aiogram.fsm.context import FSMContext
from states.registration_states import RegistrationForm
from keyboards.participation_kb import get_participation_keyboard
from filters.email_filter import validate_email_with_feedback
from utils.validators import validate_name, validate_date

router = Router()


@router.message(RegistrationForm.name)
async def process_name(message: types.Message, state: FSMContext):
    name = message.text.strip()
    is_valid, error_msg = validate_name(name)

    if not is_valid:
        await message.answer(f"{error_msg}. Попробуйте еще раз:")
        return

    await state.update_data(name=name)
    await message.answer("Введите ваш email:")
    await state.set_state(RegistrationForm.email)


@router.message(RegistrationForm.email)
async def process_email(message: types.Message, state: FSMContext):
    email = message.text.strip().lower()

    is_valid, error_msg = validate_email_with_feedback(email)

    if not is_valid:
        await message.answer(f"{error_msg}. Введите действительный email:")
        return

    await state.update_data(email=email)
    await message.answer("Введите дату мероприятия (например: 25.12.2024):")
    await state.set_state(RegistrationForm.event_date)


@router.message(RegistrationForm.event_date)
async def process_event_date(message: types.Message, state: FSMContext):
    event_date = message.text.strip()
    is_valid, error_msg = validate_date(event_date)

    if not is_valid:
        await message.answer(f"{error_msg}. Введите дату в формате ДД.ММ.ГГГГ:")
        return

    await state.update_data(event_date=event_date)
    await message.answer("Выберите тип участия:", reply_markup=get_participation_keyboard())
    await state.set_state(RegistrationForm.participation_type)


@router.message(RegistrationForm.participation_type, F.text.in_(["Онлайн", "Офлайн"]))
async def process_participation_type(message: types.Message, state: FSMContext):
    participation_type = message.text.strip()

    data = await state.get_data()

    confirmation_message = (
        "🎉 Регистрация завершена! 🎉\n\n"
        f"📋 Ваши данные:\n"
        f"• Имя: {data['name']}\n"
        f"• Email: {data['email']}\n"
        f"• Дата мероприятия: {data['event_date']}\n"
        f"• Тип участия: {participation_type}\n\n"
        "Спасибо за регистрацию! Мы свяжемся с вами для подтверждения."
    )

    await message.answer(confirmation_message, reply_markup=types.ReplyKeyboardRemove())
    await state.clear()


@router.message(RegistrationForm.participation_type)
async def process_wrong_participation_type(message: types.Message):
    await message.answer("Пожалуйста, выберите тип участия с помощью клавиатуры:")