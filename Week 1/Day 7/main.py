import sqlite3

conn = sqlite3.connect("store.db")
cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS orders")
cursor.execute("DROP TABLE IF EXISTS customers")

cursor.execute("""
CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY,
    name TEXT,
    city TEXT
)
""")

cursor.execute("""
CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    product TEXT,
    amount REAL,
    order_date TEXT
)
""")

customers_data = [
    (1, "John Doe", "New York"),
    (2, "Jane Smith", "Los Angeles"),
    (3, "Bob Johnson", "Chicago"),
    (4, "Alice Brown", "Houston"),
    (5, "Charlie White", "Miami")
]

orders_data = [
    (101, 1, "Laptop", 1000.0, "2024-01-10"),
    (102, 1, "Mouse", 25.0, "2024-01-12"),
    (103, 2, "Phone", 600.0, "2024-01-15"),
    (104, 3, "Monitor", 250.0, "2024-01-18"),
    (105, 4, "Keyboard", 50.0, "2024-01-20"),
    (106, 2, "Headphones", 80.0, "2024-01-22"),
    (107, 3, "Desk Chair", 150.0, "2024-01-25")
]

cursor.executemany("INSERT INTO customers VALUES (?, ?, ?)", customers_data)
cursor.executemany("INSERT INTO orders VALUES (?, ?, ?, ?, ?)", orders_data)
conn.commit()

print("Query 1: Orders with amount > 200")
cursor.execute("SELECT * FROM orders WHERE amount > 200")
for row in cursor.fetchall():
    print(row)
print()

print("Query 2: Top 3 Highest Amount Orders")
cursor.execute("SELECT * FROM orders ORDER BY amount DESC LIMIT 3")
for row in cursor.fetchall():
    print(row)
print()

print("Query 3: INNER JOIN Orders with Customers")
cursor.execute("""
SELECT orders.order_id, customers.name, orders.product, orders.amount
FROM orders
INNER JOIN customers ON orders.customer_id = customers.customer_id
""")
for row in cursor.fetchall():
    print(row)
print()

print("Query 4: LEFT JOIN Customers with Orders")
cursor.execute("""
SELECT customers.name, orders.product, orders.amount
FROM customers
LEFT JOIN orders ON customers.customer_id = orders.customer_id
""")
for row in cursor.fetchall():
    print(row)
print()

print("Query 5: Total Amount Spent by Each Customer")
cursor.execute("""
SELECT customers.name, SUM(orders.amount)
FROM customers
JOIN orders ON customers.customer_id = orders.customer_id
GROUP BY customers.name
""")
for row in cursor.fetchall():
    print(row)
print()

print("Query 6: Customers Who Spent Over 500")
cursor.execute("""
SELECT customers.name, SUM(orders.amount)
FROM customers
JOIN orders ON customers.customer_id = orders.customer_id
GROUP BY customers.name
HAVING SUM(orders.amount) > 500
""")
for row in cursor.fetchall():
    print(row)
print()

print("Query 7: Orders Above Average Order Amount")
cursor.execute("""
SELECT order_id, product, amount
FROM orders
WHERE amount > (SELECT AVG(amount) FROM orders)
""")
for row in cursor.fetchall():
    print(row)
print()

print("Query 8: Order Ranking by Amount (Window Function)")
cursor.execute("""
SELECT order_id, product, amount,
       RANK() OVER (ORDER BY amount DESC)
FROM orders
""")
for row in cursor.fetchall():
    print(row)

conn.close()
