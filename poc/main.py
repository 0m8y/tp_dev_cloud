from fastapi import FastAPI
import mysql.connector
import time
import os

app = FastAPI()

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = int(os.getenv("DB_PORT", 3306))
DB_NAME = os.getenv("DB_NAME", "instrumentsdb")
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "password")

@app.get("/instruments")
def get_instruments():
    conn = mysql.connector.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME
    )
    cursor = conn.cursor()

    cursor.execute("SELECT id, name, type, brand, price, stock_quantity FROM instruments")
    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    instruments = [
        {
            "id": row[0],
            "name": row[1],
            "type": row[2],
            "brand": row[3],
            "price": row[4],
            "stock_quantity": row[5]
        }
        for row in rows
    ]

    return instruments

@app.get("/cpu-load")
def generate_cpu_load():
    end_time = time.time() + 180
    while time.time() < end_time:
        for _ in range(1000):
            _ = [x**2 for x in range(100000)]
    return {"message": "CPU load simulated for 3 minutes"}
