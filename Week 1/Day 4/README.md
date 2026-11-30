# Day 4: Sales Data Analysis with Pandas

## Dataset Source
- Synthetic sales dataset created in `sales_data.csv`.
- Includes 15 orders spanning January to March 2024 across Electronics, Accessories, and Furniture categories.
- Columns: `OrderID`, `Date`, `Product`, `Category`, `Price`, `Quantity`.

---

## 5 Business Questions & Findings

### 1. What is the total overall revenue?
- **Finding:** The total sales revenue across all orders is **$7,930**.
- **Pandas Method:** `df['TotalSales'].sum()`

### 2. What are the top 3 products by revenue?
- **Finding:**
  1. **Laptop:** $4,800
  2. **Monitor:** $1,200
  3. **Desk Chair:** $900
- **Pandas Method:** `df.groupby("Product")["TotalSales"].sum().sort_values(ascending=False).head(3)`

### 3. How did each category perform?
- **Finding:**
  1. **Electronics:** $6,000 (Dominates with ~75.6% of all revenue)
  2. **Accessories:** $1,030
  3. **Furniture:** $900
- **Pandas Method:** `df.groupby("Category")["TotalSales"].sum().sort_values(ascending=False)`

### 4. What is the monthly sales trend?
- **Finding:**
  - **January:** $2,410
  - **February:** $2,100 (Slight drop)
  - **March:** $3,420 (Highest revenue month, +62.8% growth from February)
- **Pandas Method:** `df.groupby("Month")["TotalSales"].sum()`

### 5. Which product had the highest sales volume (quantity sold)?
- **Finding:** **Mouse** was the highest volume product with **13 units** sold, followed by Keyboard (9 units).
- **Pandas Method:** `df.groupby("Product")["Quantity"].sum().sort_values(ascending=False)`

---

## How to Run

1. Open terminal in Day 4 folder:
   ```bash
   cd "Week 1/Day 4"
   ```
2. Run the script:
   ```bash
   python main.py
   ```
