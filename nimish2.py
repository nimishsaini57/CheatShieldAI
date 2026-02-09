import sqlite3

conn = sqlite3.connect("exam.db")
cur = conn.cursor()

cur.execute("ALTER TABLE sessions ADD COLUMN benford_score REAL")
conn.commit()
conn.close()
