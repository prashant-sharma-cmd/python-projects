import sqlite3

# Establish a connection and a cursor
connection = sqlite3.connect("data.db")
cursor = connection.cursor()

# Query All Data based on a connection
cursor.execute("SELECT * FROM events WHERE band='Lions'")
rows = cursor.fetchall()
print(rows)

# Query certain columns based on a connect
cursor.execute("SELECT band, date FROM events WHERE band='Lions'")
rows = cursor.fetchall()
print(rows)

# Insert new rows
new_rows = [('Cats', 'Cat City', '2088.09.15'),
            ('Dogs', 'Dog City', '2088.09.16')]
cursor.executemany("INSERT INTO events VALUES (?, ?, ?)", new_rows)
connection.commit()

# Query All Data
cursor.execute("SELECT * FROM events")
rows = cursor.fetchall()
print(rows)


