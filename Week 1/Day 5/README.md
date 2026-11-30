# Day 5: Data Cleaning and Dataset Merging

A Pandas data cleaning and merging pipeline that combines two raw relational datasets (`orders_raw.csv` and `customers_raw.csv`), resolves duplicates and missing values, documents cleaning decisions, and produces a clean analysis-ready dataset.

---

## Data-Quality Summary

### 1. Before vs After Record Counts

| Dataset | Raw Count | Cleaned Count | Changes |
| :--- | :--- | :--- | :--- |
| **Orders** | 9 rows | 8 rows | 1 duplicate order removed |
| **Customers** | 7 rows | 6 rows | 1 duplicate customer removed |
| **Merged Output** | - | 8 rows | Combined on `customer_id` |

---

### 2. Cleaning Decisions & Assumptions

1. **Duplicate Records:**
   - **Order ID 1** appeared twice in `orders_raw.csv` with identical data -> dropped using `drop_duplicates()`.
   - **Customer C105** appeared twice in `customers_raw.csv` -> dropped using `drop_duplicates()`.
2. **Missing Values (Orders):**
   - **Order ID 7** had a missing `amount`.
   - **Decision:** Imputed with the median order amount ($250.0) rather than deleting the order, ensuring no loss of valid sales records.
3. **Missing Values (Customers):**
   - **Customer C103 (Bob Johnson)** had an empty `city`.
   - **Decision:** Imputed with `"Unknown"` to retain the customer and their associated order.
4. **Join Strategy:**
   - Performed an `inner` merge on primary/foreign key `customer_id`. Every order matched a valid customer.
5. **Validation:**
   - Verified that total remaining null values across all columns is `0`.

---

## How to Run

1. Open terminal in the Day 5 folder:
   ```bash
   cd "Week 1/Day 5"
   ```
2. Run the script:
   ```bash
   python main.py
   ```

Output file `cleaned_orders.csv` will be generated.
