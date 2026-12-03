import os
import asyncio
import logging
from dotenv import load_dotenv
# _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ импорты для бота
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery, ReplyKeyboardMarkup
from aiogram.utils.keyboard import (ReplyKeyboardBuilder,
                                    InlineKeyboardBuilder)

# _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ иморты для роутера
from routers.user_name_router1 import router as user
from routers.user_food_router2 import router as user_food
from routers.user_drink_router3 import router as user_drink
from routers.user_order_router4 import router as user_order
# from routers.create_tables_router0 import router as sql
# from routers.delete_tables_router00 import router as dsql
# _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ настройка бота
load_dotenv()
MY_TOKEN = os.getenv("token")
bot = Bot(token=MY_TOKEN)
dp = Dispatcher()
logging.basicConfig(level=logging.INFO)
# _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ хендлеры
dp.include_router(user_food)
dp.include_router(user_drink)
dp.include_router(user_order)
dp.include_router(user)


# _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ создание таблиц
# dp.include_router(sql)
# _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ удаление таблиц
# dp.include_router(dsql)
# _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ запуск бота
async def main():
    await dp.start_polling(bot)
if __name__ == "__main__":
    asyncio.run(main())