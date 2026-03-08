import pandas as pd
import matplotlib.pyplot as plt

print("Week 4 Day 5: Complete Sales Analysis\n")

df = pd.read_csv("sales_data.csv")

df["Date"] = pd.to_datetime(df["Date"])
df.fillna(0, inplace = True)

total_revenue = df["Total_Sales"].sum()

product_sales = df.groupby("Product")["Total_Sales"].sum()

best_product = product_sales.idxmax()

region_sales = df.groupby("Region")["Total_Sales"].sum()

print("/n====== Sales Analysis Summary =======")

print(f"\nTotal Revenue: {total_revenue:,}")
print("\nBest Selling Product: ", best_product)
print("\nSales by Region: \n")
for region, sales in region_sales.items():
    print(f"{region}: {sales:,}")

plt.bar(region_sales.index, region_sales.values)

plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")

plt.show()
