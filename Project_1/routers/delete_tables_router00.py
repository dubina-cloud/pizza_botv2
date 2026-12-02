# from aiogram import Router
# import sqlite3
#
# router = Router()
# def connect():
#     conn = sqlite3.connect("DataBase1.db")
#     return conn
# def deleteTable():
#     conn = connect()
#     cursor = conn.cursor()
#     cursor.execute("""
#     DROP TABLE IF EXISTS orders""")
#     conn.commit()
#     conn.close()
#     print("Table was deleted successfully")
# deleteTable()