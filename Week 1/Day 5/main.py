import pandas as pd

orders = pd.read_csv("orders_raw.csv")
customers = pd.read_csv("customers_raw.csv")

print("Initial Data Shapes:")
print("Orders:", orders.shape)
print("Customers:", customers.shape)
print()

# 1. Check for duplicates
print("Duplicates found:")
print("Orders duplicates:", orders.duplicated().sum())
print("Customers duplicates:", customers.duplicated().sum())

# Remove duplicates
orders = orders.drop_duplicates()
customers = customers.drop_duplicates()
print("Duplicates removed.")
print()

# 2. Check for missing values
print("Missing values in Orders:")
print(orders.isna().sum())
print()
print("Missing values in Customers:")
print(customers.isna().sum())
print()

# Handle missing values
# In orders: fill missing amount with the median amount
median_amount = orders["amount"].median()
orders["amount"] = orders["amount"].fillna(median_amount)
print("Imputed missing order amount with median value:", median_amount)

# In customers: fill missing city with 'Unknown'
customers["city"] = customers["city"].fillna("Unknown")
print("Filled missing customer city with 'Unknown'")
print()

# 3. Merge datasets on customer_id
merged = pd.merge(orders, customers, on="customer_id", how="inner")
print("Merged Data Shape:", merged.shape)
print()

# 4. Validation checks
print("Validation Check:")
print("Remaining null values in merged dataset:")
print(merged.isna().sum())

# Save clean merged dataset
merged.to_csv("cleaned_orders.csv", index=False)
print()
print("Clean dataset saved to cleaned_orders.csv")
print()
print(merged)
