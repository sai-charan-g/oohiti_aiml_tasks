import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("sales_data.csv")
df["TotalSales"] = df["Price"] * df["Quantity"]
df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.month_name()

plt.figure(figsize=(6, 4))
category_sales = df.groupby("Category")["TotalSales"].sum().reset_index()
sns.barplot(x="Category", y="TotalSales", data=category_sales)
plt.title("Total Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales in USD ($)")
plt.tight_layout()
plt.savefig("chart1_category_sales.png")
plt.close()
print("Saved chart1_category_sales.png")

plt.figure(figsize=(6, 4))
months = ["January", "February", "March"]
monthly_sales = df.groupby("Month")["TotalSales"].sum().reindex(months)
plt.plot(monthly_sales.index, monthly_sales.values, marker="o", color="blue")
plt.title("Monthly Sales Trend (Q1 2024)")
plt.xlabel("Month")
plt.ylabel("Sales in USD ($)")
plt.grid(True)
plt.tight_layout()
plt.savefig("chart2_monthly_trend.png")
plt.close()
print("Saved chart2_monthly_trend.png")

plt.figure(figsize=(6, 6))
product_sales = df.groupby("Product")["TotalSales"].sum()
plt.pie(product_sales, labels=product_sales.index, autopct="%1.1f%%")
plt.title("Sales Distribution by Product")
plt.tight_layout()
plt.savefig("chart3_product_share.png")
plt.close()
print("Saved chart3_product_share.png")

print("All 3 charts generated successfully.")
