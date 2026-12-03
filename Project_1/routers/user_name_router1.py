
from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command
from aiogram.utils.keyboard import ReplyKeyboardBuilder
import sqlite3
from aiogram.fsm.context import FSMContext
from states.user_state import User
import random

router = Router()

@router.message(Command("start"))
async def start(message: Message, state: FSMContext):
    kb_builder = ReplyKeyboardBuilder()
    kb_builder.button(text = "Пиццы")
    kb_builder.button(text="Напитки")
    kb_builder.button(text="Заказы")

    await message.answer("Чтобы покупать напишите своё имя, место проживание и номер телефона",
                         reply_markup=kb_builder.as_markup(
                             resize_keyboard=True
                         ))
    await message.answer("Также прошу писать ваше имя, место проживание и номер телефона в отдельных сообщениях")
    await message.answer("Вы имеете право только заказывать один вид пиццы и напитка (извините)")
    await message.answer("Хочу упомянуть то что заказ, еду или напиток отменить нельзя!")
    await state.set_state(User.username)

@router.message(User.username)
async def user_name(message: Message, state: FSMContext):
    await state.update_data(username=message.text)
    await message.answer("Теперь напишите место проживание")
    await state.set_state(User.userplace)

@router.message(User.userplace)
async def user_name(message: Message, state: FSMContext):
    await state.update_data(userplace=message.text)
    await message.answer("Теперь напишите номер телефона")
    await state.set_state(User.usernumber)


@router.message(User.usernumber)
async def user(message: Message, state: FSMContext):
    await state.update_data(usernumber=message.text)
    user_data = await state.get_data()
    await message.answer(f"Ваш юзер: {user_data.get('username')}\n"
                         f"Ваше место проживание: {user_data.get('userplace')}\n"
                         f"Ваш номер телефона: {user_data.get('usernumber')}")
    insertData(
               (user_data.get('username'),
               user_data.get('usernumber'),
                user_data.get('userplace'))
               )
    await state.clear()

def connect():
    conn = sqlite3.connect("DataBase1.db", timeout=10)
    return conn
def insertData(single_data):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("""
    INSERT INTO orders (order_user_name ,order_number, order_place) VALUES ( ?, ?, ?)
    """, single_data)
    conn.commit()
    conn.close()


