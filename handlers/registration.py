from aiogram import types, Router, F, Bot
from aiogram.fsm.context import FSMContext
from states.registration_states import RegistrationForm
from keyboards.participation_kb import get_participation_keyboard, get_contact_method_keyboard, \
    get_share_contact_keyboard
from filters.email_filter import validate_email_with_feedback
from utils.validators import validate_name, validate_date
from utils.notifications import send_to_admin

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
    await state.update_data(participation_type=participation_type)

    await message.answer("Выберите предпочтительный способ связи:", reply_markup=get_contact_method_keyboard())
    await state.set_state(RegistrationForm.contact_method)


@router.message(RegistrationForm.contact_method)
async def process_contact_method(message: types.Message, state: FSMContext):
    contact_method = message.text.strip()
    await state.update_data(contact_method=contact_method)

    if contact_method == "Телефон":
        await message.answer("Пожалуйста, отправьте ваш номер телефона:", reply_markup=get_share_contact_keyboard())
    else:
        await message.answer(
            "Пожалуйста, напишите ваши контакты для связи (username, номер телефона или другой способ):",
            reply_markup=types.ReplyKeyboardRemove())

    await state.set_state(RegistrationForm.contacts)


@router.message(RegistrationForm.contacts, F.content_type.in_({types.ContentType.CONTACT}))
async def process_contact_shared(message: types.Message, state: FSMContext, bot: Bot):
    contact = message.contact
    phone_number = contact.phone_number

    await state.update_data(contacts=phone_number)
    await finish_registration(message, state, bot)


@router.message(RegistrationForm.contacts)
async def process_contacts_text(message: types.Message, state: FSMContext, bot: Bot):
    contacts = message.text.strip()

    if len(contacts) < 3:
        await message.answer("Контакты слишком короткие. Пожалуйста, введите еще раз:")
        return

    await state.update_data(contacts=contacts)
    await finish_registration(message, state, bot)


async def finish_registration(message: types.Message, state: FSMContext, bot: Bot):
    data = await state.get_data()
    data['user_id'] = message.from_user.id

    confirmation_message = (
        "🎉 Регистрация завершена! 🎉\n\n"
        f"📋 Ваши данные:\n"
        f"• Имя: {data['name']}\n"
        f"• Email: {data['email']}\n"
        f"• Дата мероприятия: {data['event_date']}\n"
        f"• Тип участия: {data['participation_type']}\n"
        f"• Способ связи: {data['contact_method']}\n"
        f"• Контакты: {data['contacts']}\n\n"
        "Спасибо за регистрацию! Мы свяжемся с вами в ближайшее время."
    )

    await message.answer(confirmation_message, reply_markup=types.ReplyKeyboardRemove())

    username = message.from_user.username or "Не указан"
    await send_to_admin(bot, data, username)

    await state.clear()


@router.message(RegistrationForm.participation_type)
async def process_wrong_participation_type(message: types.Message):
    await message.answer("Пожалуйста, выберите тип участия с помощью клавиатуры:")


@router.message(RegistrationForm.contact_method)
async def process_wrong_contact_method(message: types.Message):
    await message.answer("Пожалуйста, выберите способ связи с помощью клавиатуры:")