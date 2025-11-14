import asyncio
import logging
from aiogram import Bot, Dispatcher

from handlers import start_router, registration_router, cancel_router, common_router

logging.basicConfig(level=logging.INFO)

# Вставляем данные напрямую
BOT_TOKEN = "8231697513:AAGH796mDnSWRljlyWy7J-fuim45Uls4LTk"
ADMIN_ID = 5824318458


async def main():
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    dp.include_router(start_router)
    dp.include_router(registration_router)
    dp.include_router(cancel_router)
    dp.include_router(common_router)

    logging.info("Бот запущен!")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())