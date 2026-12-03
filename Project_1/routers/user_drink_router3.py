
from aiogram import Router, Dispatcher, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command
import sqlite3
from aiogram.utils.keyboard import InlineKeyboardBuilder
router = Router()
def connect():
    conn = sqlite3.connect("DataBase1.db", timeout=10)
    return conn

@router.message(F.text == "Напитки")
async def word(message: Message):
    kb_builder = InlineKeyboardBuilder()
    kb_builder.button(text="Кока кола с ананасами (500)", callback_data = f"coca_p")
    kb_builder.button(text="Кока кола с апельсинами (250)", callback_data="coca_o")
    kb_builder.button(text="Кока кола с кокосами (1000)", callback_data="coca_c")
    kb_builder.adjust(1,1)
    await message.answer("Выберите напиток", reply_markup=kb_builder.as_markup())

@router.callback_query(F.data == "coca_p")
async def pizza_p(callback: CallbackQuery):
    await callback.answer()
    await callback.message.answer("Вы выбрали кока кола с ананасами")
    insertData("Кока кола_ананас", 250)

@router.callback_query(F.data == "coca_o")
async def pizza_o(callback: CallbackQuery):
    await callback.answer()
    await callback.message.answer("Вы выбрали кока кола с апельсинами")
    insertData("Кока кола_апельсин", 500)

@router.callback_query(F.data == "coca_c")
async def pizza_c(callback: CallbackQuery):
    await callback.answer()
    await callback.message.answer("Вы выбрали кока кола с кокосами")
    insertData("Кока кола_кокос",1000)

def insertData(order_drink_name, order_drink_price):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE orders
        SET
            order_drink_name = ?,
            order_drink_price = ?,
            order_drink_quantity = COALESCE(order_drink_quantity, 0) + 1,
            order_drink_total_price =
                ? * (COALESCE(order_drink_quantity, 0) + 1)

        WHERE rowid = (
            SELECT MAX(rowid)
            FROM orders
        )
    """, (order_drink_name, order_drink_price, order_drink_price))

    conn.commit()
    conn.close()


