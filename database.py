import sqlite3
import pandas as pd

def connect():
    con = sqlite3.connect("complaints.db")
    con.execute("""CREATE TABLE IF NOT EXISTS complaints(
        id INTEGER PRIMARY KEY,
        text TEXT,
        location TEXT,
        category TEXT,
        priority TEXT,
        status TEXT DEFAULT 'Pending',
        created TEXT DEFAULT CURRENT_TIMESTAMP)""")
    return con

def add_complaint(text, location, category, priority):
    with connect() as con:
        cur = con.execute(
            "INSERT INTO complaints(text, location, category, priority) "
            "VALUES(?,?,?,?)",
            (text, location, category, priority))
        return cur.lastrowid

def get_all():
    return pd.read_sql("SELECT * FROM complaints ORDER BY id DESC", connect())

def update_status(complaint_id, status):
    with connect() as con:
        con.execute("UPDATE complaints SET status=? WHERE id=?",
                    (status, complaint_id))

# test kosam
if __name__ == "__main__":
    new_id = add_complaint("big pothole", "bus stand", "Road", "Medium")
    update_status(new_id, "Resolved")
    print(get_all())