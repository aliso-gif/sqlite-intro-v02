import sqlite3
from pathlib import Path

# База данных app.db хранится рядом с main.py
folder = Path(__file__).resolve().parent
con = sqlite3.connect(folder / "app.db")

# ---------- Шаг 1. Создание таблицы ----------
con.execute("""
CREATE TABLE IF NOT EXISTS equipment (
    id INTEGER PRIMARY KEY,
    name TEXT,
    category TEXT,
    value INTEGER
)
""")

# ---------- Шаг 2. Исходные данные (вымышленные) ----------
# name - название инвентаря, category - вид спорта, value - количество единиц
data = [
    ("Футбольный мяч", "Футбол", 12),
    ("Футбольные ворота", "Футбол", 2),
    ("Манишки", "Футбол", 15),
    ("Волейбольный мяч", "Волейбол", 8),
    ("Волейбольная сетка", "Волейбол", 3),
    ("Баскетбольный мяч", "Баскетбол", 10),
    ("Баскетбольное кольцо", "Баскетбол", 4),
    ("Насос для мячей", "Футбол", 5),
    ("Конусы разметочные", "Футбол", 20),
    ("Свисток судейский", "Баскетбол", 6),
]

count = con.execute("SELECT COUNT(*) FROM equipment").fetchone()[0]

if count == 0:
    con.executemany(
        "INSERT INTO equipment (name, category, value) "
        "VALUES (?, ?, ?)",
        data
    )
    con.commit()

con.close()
