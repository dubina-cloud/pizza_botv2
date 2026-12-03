import sqlite3
from aiogram.types import Message
from aiogram import Router, Dispatcher, F

router = Router()
def connect():
    conn = sqlite3.connect("DataBase1.db", timeout=10)
    return conn
def update_total_cost():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE orders
        SET order_total_cost =
            COALESCE(order_food_total_price, 0) +
            COALESCE(order_drink_total_price, 0)
    """)
    conn.commit()
    cursor.execute("""
        SELECT order_total_cost
        FROM orders
        ORDER BY rowid DESC
        LIMIT 1
    """)
    result = cursor.fetchone()
    conn.close()
    return result[0] if result else 0

def get_last_order():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT order_food_total_price,
               order_drink_total_price,
               order_total_cost
        FROM orders
        ORDER BY rowid DESC
        LIMIT 1
    """)

    result = cursor.fetchone()

    conn.close()
    return result


total = update_total_cost()

@router.message(F.text == "Заказы")
async def my_order(message: Message):
    update_total_cost()
    result = get_last_order()
    food_price, drink_price, total_cost= result

    await message.answer(
        f"Ваш заказ:\n\n"
        f"Стоимость еды: {food_price}\n"
        f"Стоимость напитков: {drink_price}\n"
        f"Общая стоимость: {total_cost}"
    )
