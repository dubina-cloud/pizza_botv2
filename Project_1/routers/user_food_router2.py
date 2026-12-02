
from aiogram import Router, Dispatcher, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command
import sqlite3
from aiogram.utils.keyboard import InlineKeyboardBuilder
router = Router()
def connect():
    conn = sqlite3.connect("DataBase1.db", timeout=10)
    return conn

@router.message(F.text == "Пиццы")
async def word(message: Message):
    kb_builder = InlineKeyboardBuilder()
    kb_builder.button(text="Пицца с ананасами (500)", callback_data = f"pizza_p")
    kb_builder.button(text="Пицца с апельсинами (250)", callback_data="pizza_o")
    kb_builder.button(text="Пицца с кокосами (1000)", callback_data="pizza_c")
    kb_builder.adjust(1,1)
    await message.answer("Выберите пиццу", reply_markup=kb_builder.as_markup())

@router.callback_query(F.data == "pizza_p")
async def pizza_p(callback: CallbackQuery):
    await callback.answer()
    await callback.message.answer("Вы выбрали пиццу с ананасами")
    insertData("пицца_ананас", 250)

@router.callback_query(F.data == "pizza_o")
async def pizza_o(callback: CallbackQuery):
    await callback.answer()
    await callback.message.answer("Вы выбрали пиццу с апельсинами")
    insertData("пицца_апельсин", 500)

@router.callback_query(F.data == "pizza_c")
async def pizza_c(callback: CallbackQuery):
    await callback.answer()
    await callback.message.answer("Вы выбрали пиццу с кокосами")
    insertData("пицца_кокос",1000)

def insertData(order_food_name, order_food_price):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO orders(
            order_food_name,
            order_food_price,
            order_food_quantity,
            order_food_total_price
        )
        VALUES (?, ?, 1, ?)

        ON CONFLICT(order_user_id)
        DO UPDATE SET
            food_quantity = food_quantity + 1,
            food_total_price = food_price * (food_quantity + 1)
    """, (order_food_name, order_food_price, order_food_price))
    conn.commit()
    conn.close()


