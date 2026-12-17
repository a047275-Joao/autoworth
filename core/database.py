import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parents[1] / "autoworth.db"

def connect():
    return sqlite3.connect(DB_PATH)

def init_db():
    with connect() as db:
        db.execute("""CREATE TABLE IF NOT EXISTS cars (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            make TEXT NOT NULL, model TEXT NOT NULL, year INTEGER NOT NULL,
            mileage INTEGER NOT NULL, fuel TEXT NOT NULL, price REAL NOT NULL,
            country TEXT NOT NULL, created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )""")

def list_cars():
    with connect() as db:
        return db.execute("SELECT id, make, model, year, mileage, fuel, price, country, created_at FROM cars ORDER BY id DESC").fetchall()

def add_car(make, model, year, mileage, fuel, price, country):
    with connect() as db:
        db.execute("INSERT INTO cars(make, model, year, mileage, fuel, price, country) VALUES (?, ?, ?, ?, ?, ?, ?)",
                   (make, model, year, mileage, fuel, price, country))
