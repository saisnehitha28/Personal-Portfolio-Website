import sqlite3

conn = sqlite3.connect("portfolio.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS projects(
id INTEGER PRIMARY KEY AUTOINCREMENT,
title TEXT,
technology TEXT
)
""")

conn.commit()
conn.close()