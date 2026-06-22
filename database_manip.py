import sqlite3

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# ===============================
# 1. CREATE TABLE
# ===============================
cursor.execute("""
CREATE TABLE IF NOT EXISTS python_programming (
    id INTEGER PRIMARY KEY,
    name TEXT,
    grade INTEGER
)
""")

# ===============================
# 2. INSERT DATA
# ===============================
students = [
    (55, "Carl Davis", 61),
    (66, "Dennis Fredrickson", 88),
    (77, "Jane Richards", 78),
    (12, "Peyton Sawyer", 45),
    (2, "Lucas Brooke", 99)
]

cursor.executemany("""
INSERT OR REPLACE INTO python_programming (id, name, grade)
VALUES (?, ?, ?)
""", students)

# ===============================
# 3. SELECT grade between 60 and 80
# ===============================
cursor.execute("""
SELECT * FROM python_programming
WHERE grade BETWEEN 60 AND 80
""")

print("Students with grade between 60 and 80:")
for row in cursor.fetchall():
    print(row)

# ===============================
# 4. Update Carl Davis grade to 65
# ===============================
cursor.execute("""
UPDATE python_programming
SET grade = 65
WHERE name = 'Carl Davis'
""")

# ===============================
# 5. Delete Dennis Fredrickson
# ===============================
cursor.execute("""
DELETE FROM python_programming
WHERE name = 'Dennis Fredrickson'
""")

# ===============================
# 6. Update grade for id > 55
# ===============================
cursor.execute("""
UPDATE python_programming
SET grade = 80
WHERE id > 55
""")

# Save changes
conn.commit()
conn.close()