import sqlite3


# Conectar a la base de datos (se creará si no existe)
conn = sqlite3.connect('Sales_DB/salesdb.db')
cursor = conn.cursor()

cursor.execute("SELECT * FROM orders")
rows = cursor.fetchall()
for row in rows:
    print(row)

conn.close()