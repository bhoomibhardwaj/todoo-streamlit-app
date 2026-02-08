import sqlite3

conn = sqlite3.connect("tasks.db")
c = conn.cursor()

c.execute("ALTER TABLE tasks ADD COLUMN priority TEXT DEFAULT 'Medium'")

conn.commit()
conn.close()

print("Priority column added")
