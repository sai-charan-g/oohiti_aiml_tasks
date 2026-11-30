# Day 7: SQL Foundations and Weekly Checkpoint

A SQLite relational database implementation with 8 queries covering filtering, sorting, joins, aggregations, subqueries, and window functions.

---

## Schema & Tables

### Customers Table
- `customer_id` (PRIMARY KEY)
- `name` (TEXT)
- `city` (TEXT)

### Orders Table
- `order_id` (PRIMARY KEY)
- `customer_id` (FOREIGN KEY -> customers.customer_id)
- `product` (TEXT)
- `amount` (REAL)
- `order_date` (TEXT)

---

## 8 SQL Queries Implemented

1. **WHERE:** Filter orders where `amount > 200`.
2. **ORDER BY & LIMIT:** Fetch top 3 highest value orders.
3. **INNER JOIN:** Combine `orders` and `customers` to show who bought which product.
4. **LEFT JOIN:** Return all customers, including those with zero orders (`Charlie White`).
5. **GROUP BY:** Aggregate total spend per customer.
6. **HAVING:** Filter aggregated groups where total customer spend exceeds 500.
7. **Subquery:** Select orders whose price is above the overall average order value.
8. **Window Function:** Rank orders by amount using `RANK() OVER (ORDER BY amount DESC)`.

---

## Detailed Explanation of Two Query Results

### 1. Explanation: Query 4 (LEFT JOIN)
```sql
SELECT customers.name, orders.product, orders.amount
FROM customers
LEFT JOIN orders ON customers.customer_id = orders.customer_id;
```
- **Result:**
  ```text
  ('John Doe', 'Laptop', 1000.0)
  ('John Doe', 'Mouse', 25.0)
  ('Jane Smith', 'Headphones', 80.0)
  ('Jane Smith', 'Phone', 600.0)
  ('Bob Johnson', 'Desk Chair', 150.0)
  ('Bob Johnson', 'Monitor', 250.0)
  ('Alice Brown', 'Keyboard', 50.0)
  ('Charlie White', None, None)
  ```
- **Explanation:** An `INNER JOIN` only returns rows where keys match in both tables. A `LEFT JOIN` preserves all rows from the left table (`customers`) regardless of whether they have a matching record in the right table (`orders`). Customer `Charlie White` has not placed any orders yet, so his order fields return as `None` (NULL). This is useful for identifying inactive customers.

### 2. Explanation: Query 7 (Subquery)
```sql
SELECT order_id, product, amount
FROM orders
WHERE amount > (SELECT AVG(amount) FROM orders);
```
- **Result:**
  ```text
  (101, 'Laptop', 1000.0)
  (103, 'Phone', 600.0)
  ```
- **Explanation:** The inner subquery `(SELECT AVG(amount) FROM orders)` dynamically computes the mean order value across all 7 orders ($307.86). The outer query then filters all orders strictly greater than this threshold. Only `Laptop` ($1,000) and `Phone` ($600) exceed the benchmark.

---

## Week 1 Retrospective

- **Day 1 (Python Basics):** Built interactive CLI student analyzer with loops, variables, and conditionals.
- **Day 2 (OOP & Errors):** Refactored logic into a reusable `Student` class with 6 test cases and `try-except` handling.
- **Day 3 (File Handling & Pipelines):** Built a CSV validation pipeline separating clean data from error logs in JSON.
- **Day 4 (Pandas Analysis):** Analyzed multi-month sales data with grouping, filtering, and answered 5 business questions.
- **Day 5 (Data Cleaning & Joins):** Resolved missing data and duplicates across two datasets with documented imputation decisions.
- **Day 6 (Visualization):** Generated 3 charts (bar, line trend, pie) with Seaborn and Matplotlib for non-technical stakeholders.
- **Day 7 (SQL & Checkpoint):** Modeled a relational schema in SQLite and executed 8 queries covering joins, subqueries, and window functions.

---

## How to Run

1. Open terminal and navigate to Day 7:
   ```bash
   cd "Week 1/Day 7"
   ```
2. Run the script:
   ```bash
   python main.py
   ```
The script will initialize the SQLite database, execute all 8 queries, and display their results.
