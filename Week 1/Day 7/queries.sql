CREATE TABLE IF NOT EXISTS customers (
    customer_id INTEGER PRIMARY KEY,
    name TEXT,
    city TEXT
);

CREATE TABLE IF NOT EXISTS orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    product TEXT,
    amount REAL,
    order_date TEXT,
    FOREIGN KEY (customer_id) REFERENCES customers (customer_id)
);

SELECT * FROM orders WHERE amount > 200;

SELECT * FROM orders ORDER BY amount DESC LIMIT 3;

SELECT orders.order_id, customers.name, orders.product, orders.amount
FROM orders
INNER JOIN customers ON orders.customer_id = customers.customer_id;

SELECT customers.name, orders.product, orders.amount
FROM customers
LEFT JOIN orders ON customers.customer_id = orders.customer_id;

SELECT customers.name, SUM(orders.amount) AS total_spent
FROM customers
JOIN orders ON customers.customer_id = orders.customer_id
GROUP BY customers.name;

SELECT customers.name, SUM(orders.amount) AS total_spent
FROM customers
JOIN orders ON customers.customer_id = orders.customer_id
GROUP BY customers.name
HAVING SUM(orders.amount) > 500;

SELECT order_id, product, amount
FROM orders
WHERE amount > (SELECT AVG(amount) FROM orders);

SELECT order_id, product, amount,
       RANK() OVER (ORDER BY amount DESC) as price_rank
FROM orders;
