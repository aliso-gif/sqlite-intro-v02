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

# ---------- Шаг 3. Все записи ----------
print("Все записи:")
rows = con.execute(
    "SELECT * FROM equipment ORDER BY id"
).fetchall()
for row in rows:
    print(row)

# ---------- Шаг 4. Выбранная категория ----------
chosen_category = "Футбол"
print()
print(f"Выбранная категория ({chosen_category}):")
rows = con.execute(
    "SELECT * FROM equipment WHERE category = ?",
    (chosen_category,)
).fetchall()
for row in rows:
    print(row)

# ---------- Шаг 5. Числовой фильтр: value > 5 ----------
limit = 5
print()
print(f"Фильтр (количество больше {limit}):")
rows = con.execute(
    "SELECT * FROM equipment WHERE value > ?",
    (limit,)
).fetchall()
for row in rows:
    print(row)

# ---------- Шаг 6. Сортировка по value по убыванию ----------
print()
print("Сортировка (по количеству, по убыванию):")
rows = con.execute(
    "SELECT * FROM equipment ORDER BY value DESC, id ASC"
).fetchall()
for row in rows:
    print(row)

con.close()
