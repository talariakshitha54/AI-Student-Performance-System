import sqlite3

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS records (
    study_hours INT,
    attendance INT,
    previous_marks INT,
    assignments INT,
    prediction TEXT
)
""")

cursor.execute("""
INSERT INTO records VALUES (?, ?, ?, ?, ?)
""", (study_hours, attendance, previous_marks, assignments, prediction_text))

conn.commit()