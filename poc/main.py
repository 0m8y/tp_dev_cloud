from fastapi import FastAPI
import sqlite3
import time

app = FastAPI()

DB_PATH = "../database/instruments.db"

@app.get("/instruments")
def get_instruments():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("SELECT id, name, type, brand, price, stock_quantity FROM instruments")
    rows = cursor.fetchall()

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
        [x**2 for x in range(10000)]
    return {"message": "CPU load simulated for 3 minutes"}
