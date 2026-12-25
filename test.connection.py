
import mysql.connector
import os

try:
    conn = mysql.connector.connect(
        host="localhost",
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database="face_attendance"
    )

    print("Database Connected Successfully!")
    conn.close()

except mysql.connector.Error as err:
    print("Connection Failed:", err)
