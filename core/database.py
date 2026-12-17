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
            country TEXT NOT NULL, created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            version TEXT NOT NULL DEFAULT '', notes TEXT NOT NULL DEFAULT ''
        )""")
        columns = {row[1] for row in db.execute("PRAGMA table_info(cars)")}
        if "version" not in columns:
            db.execute("ALTER TABLE cars ADD COLUMN version TEXT NOT NULL DEFAULT ''")
        if "notes" not in columns:
            db.execute("ALTER TABLE cars ADD COLUMN notes TEXT NOT NULL DEFAULT ''")

def list_cars():
    with connect() as db:
        return db.execute("SELECT id, make, model, year, mileage, fuel, price, country, created_at, version, notes FROM cars ORDER BY id DESC").fetchall()

def add_car(make, model, year, mileage, fuel, price, country, version="", notes=""):
    with connect() as db:
        db.execute("INSERT INTO cars(make, model, year, mileage, fuel, price, country, version, notes) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                   (make, model, year, mileage, fuel, price, country, version, notes))


def list_reference_cars():
    """Return manually curated reference listings, with their provenance."""
    path = DB_PATH.parent / "data" / "reference_cars.csv"
    if not path.exists():
        return []
    import csv
    with path.open(newline="", encoding="utf-8-sig") as source:
        return list(csv.DictReader(source))
