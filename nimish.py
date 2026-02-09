import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "data", "exam.db")

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

#print(cur.execute("SELECT * FROM sessions").fetchall())
cur.execute("ALTER TABLE sessions ADD COLUMN benford_score REAL")
conn.commit()
conn.close()