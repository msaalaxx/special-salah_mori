from aiogram import Bot

ADMIN_ID = 5824318458


async def send_to_admin(bot: Bot, user_data: dict, username: str = "Не указан"):
    message = (
        "📋 Новая регистрация на мероприятие!\n\n"
        f"👤 Пользователь: @{username}\n"
        f"📛 Имя: {user_data['name']}\n"
        f"📧 Email: {user_data['email']}\n"
        f"📅 Дата: {user_data['event_date']}\n"
        f"🎯 Тип: {user_data['participation_type']}\n"
        f"📞 Способ связи: {user_data['contact_method']}\n"
        f"👤 Контакты: {user_data['contacts']}\n"
        f"🆔 ID пользователя: {user_data.get('user_id', 'Не указан')}"
    )

    await bot.send_message(chat_id=ADMIN_ID, text=message)