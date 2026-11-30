import pandas as pd

df = pd.read_csv("sales_data.csv")

df["TotalSales"] = df["Price"] * df["Quantity"]

df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.month_name()

print("Sales Data Analysis")
print()

total_revenue = df["TotalSales"].sum()
print("1. Total Overall Revenue:")
print("$", total_revenue)
print()

top_products = df.groupby("Product")["TotalSales"].sum().sort_values(ascending=False).head(3)
print("2. Top 3 Products by Revenue:")
print(top_products)
print()

category_sales = df.groupby("Category")["TotalSales"].sum().sort_values(ascending=False)
print("3. Sales Performance by Category:")
print(category_sales)
print()

monthly_sales = df.groupby("Month")["TotalSales"].sum()
print("4. Monthly Sales:")
print(monthly_sales)
print()

quantity_sold = df.groupby("Product")["Quantity"].sum().sort_values(ascending=False)
print("5. Total Quantity Sold per Product:")
print(quantity_sold)
print("Most sold product by volume:", quantity_sold.index[0], "with", quantity_sold.iloc[0], "units")
