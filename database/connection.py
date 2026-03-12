import sqlite3

def get_connection():
    return sqlite3.connect("cafeteria.db", check_same_thread=False)
