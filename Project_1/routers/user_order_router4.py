from aiogram import Router, Dispatcher, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command
import sqlite3
router = Router()

def connect():
    conn = sqlite3.connect("DataBase1.db", timeout=10)
    return conn

@router.message(F.text == "Заказы")
async def word(message: Message):
    await message(f"Итого: {numberst}")
    await message(f"{numbers}")


def get_many_data():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT order_food_total_price, order_drink_total_price, order_place, order_number  FROM orders WHERE id = ?
        """, (1,))
    orders = cursor.fetchall()
    conn.close()
    return orders
numbers = get_many_data()

def sum():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("""
    SELECT id, COALESCE(order_food_total_price, 0) + COALESCE(order_drink_total_price, 0)
    AS order_total_cost FROM orders
    """)
    orders = cursor.fetchall()
    conn.close()
    for row_id, total in orders:
        return total
numberst = sum()
