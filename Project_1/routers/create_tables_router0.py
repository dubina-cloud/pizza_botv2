# from aiogram import Router
# import sqlite3
#
# router = Router()
#
# def connect():
#     conn = sqlite3.connect("DataBase1.db")
#     return conn
#
# def createTableOrder():
#     conn = connect()
#     cursor = conn.cursor()
#     cursor.execute("""
#     CREATE TABLE IF NOT EXISTS orders (
#         order_user_id INTEGER PRIMARY KEY AUTOINCREMENT,
#         order_user_name TEXT,
#         order_food_name TEXT,
#         order_food_price INTEGER,
#         order_food_quantity INTEGER,
#         order_food_total_price INTEGER,
#         order_drink_name TEXT,
#         order_drink_price INTEGER,
#         order_drink_quantity INTEGER,
#         order_drink_total_price INTEGER,
#         order_total_cost INTEGER,
#         order_place TEXT,
#         order_number INTEGER
#     )""")
#     conn.commit()
#     conn.close()
#     print("Table was created successfully")
# createTableOrder()
