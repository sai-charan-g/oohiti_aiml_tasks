import pandas as pd

df = pd.read_csv("sales_data.csv")

# calculate total sales per row
df["TotalSales"] = df["Price"] * df["Quantity"]

# extract month from date
df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.month_name()

print("Sales Data Analysis")
print()

# Question 1: Total Revenue
total_revenue = df["TotalSales"].sum()
print("1. Total Overall Revenue:")
print("$", total_revenue)
print()

# Question 2: Top Products by Revenue
top_products = df.groupby("Product")["TotalSales"].sum().sort_values(ascending=False).head(3)
print("2. Top 3 Products by Revenue:")
print(top_products)
print()

# Question 3: Category Performance
category_sales = df.groupby("Category")["TotalSales"].sum().sort_values(ascending=False)
print("3. Sales Performance by Category:")
print(category_sales)
print()

# Question 4: Monthly Sales
monthly_sales = df.groupby("Month")["TotalSales"].sum()
print("4. Monthly Sales:")
print(monthly_sales)
print()

# Question 5: Product with Highest Quantity Sold
quantity_sold = df.groupby("Product")["Quantity"].sum().sort_values(ascending=False)
print("5. Total Quantity Sold per Product:")
print(quantity_sold)
print("Most sold product by volume:", quantity_sold.index[0], "with", quantity_sold.iloc[0], "units")
