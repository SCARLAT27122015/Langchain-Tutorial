import sqlite3


# Conectar a la base de datos (se creará si no existe)
conn = sqlite3.connect('Sales_DB/salesdb.db')
cursor = conn.cursor()


cursor.execute("""
    CREATE TABLE IF NOT EXISTS orders (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        customer_name TEXT NOT NULL,
        product_name TEXT NOT NULL,
        quantity INTEGER NOT NULL,
        price REAL NOT NULL,
        total REAL NOT NULL
    )

""")

# Insertar algunos datos de ejemplo
orders_data = [
    ('Juan Perez', 'Laptop', 1, 1200.00, 1200.00),
    ('Maria Garcia', 'Mouse', 2, 25.00, 50.00),
    ('Carlos Rodriguez', 'Teclado', 1, 75.00, 75.00),
    ('Ana Martinez', 'Monitor', 2, 300.00, 600.00),
    ('Luis Hernandez', 'Webcam', 3, 45.00, 135.00),
]


cursor.executemany("""
        INSERT INTO orders (customer_name, product_name, quantity, price, total) VALUES (?, ?, ?, ?, ?)
    """, orders_data)

conn.commit()
conn.close()