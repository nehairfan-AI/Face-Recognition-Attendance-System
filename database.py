import mysql.connector
import os

conn = mysql.connector.connect(
    host="localhost",
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database="face_attendance"
)

print("Database Connected Successfully!")

conn.close()