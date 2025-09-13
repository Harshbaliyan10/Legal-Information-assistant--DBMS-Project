import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",   # Add your MySQL password if any
        database="nyaay"
    )
