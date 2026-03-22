import sqlite3

# ==============================
# TASK 1 — ROSTER DATABASE
# ==============================

# Database yaratish va ulanish
conn1 = sqlite3.connect("roster.db")
cur1 = conn1.cursor()

# Jadval yaratish
cur1.execute("""
CREATE TABLE IF NOT EXISTS Roster (
    Name TEXT,
    Species TEXT,
    Age INTEGER
)
""")

# Ma'lumot qo'shish
cur1.executemany("""
INSERT INTO Roster (Name, Species, Age)
VALUES (?, ?, ?)
""", [
    ("Benjamin Sisko", "Human", 40),
    ("Jadzia Dax", "Trill", 300),
    ("Kira Nerys", "Bajoran", 29)
])

# Update
cur1.execute("""
UPDATE Roster
SET Name = "Ezri Dax"
WHERE Name = "Jadzia Dax"
""")

# Query (Bajoran)
print("Bajoran characters:")
cur1.execute("""
SELECT Name, Age FROM Roster
WHERE Species = "Bajoran"
""")
for row in cur1.fetchall():
    print(row)

# Delete (Age > 100)
cur1.execute("""
DELETE FROM Roster
WHERE Age > 100
""")

# Bonus: Rank ustuni qo'shish
cur1.execute("""
ALTER TABLE Roster
ADD COLUMN Rank TEXT
""")

# Rank yangilash
cur1.execute('UPDATE Roster SET Rank = "Captain" WHERE Name = "Benjamin Sisko"')
cur1.execute('UPDATE Roster SET Rank = "Lieutenant" WHERE Name = "Ezri Dax"')
cur1.execute('UPDATE Roster SET Rank = "Major" WHERE Name = "Kira Nerys"')

# Advanced Query (Age DESC)
print("\nRoster sorted by Age (DESC):")
cur1.execute("""
SELECT * FROM Roster
ORDER BY Age DESC
""")
for row in cur1.fetchall():
    print(row)

conn1.commit()
conn1.close()


# ==============================
# TASK 2 — LIBRARY DATABASE
# ==============================

conn2 = sqlite3.connect("library.db")
cur2 = conn2.cursor()

# Jadval yaratish
cur2.execute("""
CREATE TABLE IF NOT EXISTS Books (
    Title TEXT,
    Author TEXT,
    Year_Published INTEGER,
    Genre TEXT
)
""")

# Insert
cur2.executemany("""
INSERT INTO Books (Title, Author, Year_Published, Genre)
VALUES (?, ?, ?, ?)
""", [
    ("To Kill a Mockingbird", "Harper Lee", 1960, "Fiction"),
    ("1984", "George Orwell", 1949, "Dystopian"),
    ("The Great Gatsby", "F. Scott Fitzgerald", 1925, "Classic")
])

# Update
cur2.execute("""
UPDATE Books
SET Year_Published = 1950
WHERE Title = "1984"
""")

# Query (Dystopian)
print("\nDystopian books:")
cur2.execute("""
SELECT Title, Author FROM Books
WHERE Genre = "Dystopian"
""")
for row in cur2.fetchall():
    print(row)

# Delete (Year < 1950)
cur2.execute("""
DELETE FROM Books
WHERE Year_Published < 1950
""")

# Bonus: Rating ustuni qo'shish
cur2.execute("""
ALTER TABLE Books
ADD COLUMN Rating REAL
""")

# Rating yangilash
cur2.execute('UPDATE Books SET Rating = 4.8 WHERE Title = "To Kill a Mockingbird"')
cur2.execute('UPDATE Books SET Rating = 4.7 WHERE Title = "1984"')
cur2.execute('UPDATE Books SET Rating = 4.5 WHERE Title = "The Great Gatsby"')

# Advanced Query (Year ASC)
print("\nBooks sorted by Year (ASC):")
cur2.execute("""
SELECT * FROM Books
ORDER BY Year_Published ASC
""")
for row in cur2.fetchall():
    print(row)

conn2.commit()
conn2.close()

print("\nAll tasks completed successfully!")