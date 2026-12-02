#Reflection 1: Yes they can tell the data. 
#Reflection 2: 
#Reflection 3: 
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#Exercise 1
df = pd.read_csv("data/clean_sales.csv", parse_dates= ["order_date"])


print(df.groupby("region")["revenue"].sum().reset_index())

df["month"] = df["order_date"].dt.month

print(df.info())

by_region = df.groupby('region').agg({'revenue': "sum", "order_id": "count"}).reset_index()

by_region["aov"] = by_region["revenue"] / by_region["order_id"]

print(by_region.sort_values("aov", ascending = False))


by_region = (df.groupby("region")["revenue"].sum()
             .reset_index().sort_values('revenue', ascending = False))

print(by_region)


plt.figure(figsize=(10, 6))
plt.bar(by_region["region"], by_region["revenue"], color="#0000FF" )
plt.title("Total Revenue by Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.show()
monthly = df.groupby("month")['revenue'].sum().reset_index()


#Exercise 2


plt.plot(monthly["month"], monthly["revenue"],
          marker="o", color="#FF0000")
plt.title("Monthly Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q2_monthly_revenue.png")
plt.show()

#Exercise 3
plt.figure(figsize=(10, 6))
plt.hist(df["revenue"], bins=20, color="#00FF00")
plt.title("Order Size Distribution")
plt.xlabel("Revenue ($)")
plt.ylabel("Frequency")
plt.savefig("charts/q3_order_size_distribution.png")
plt.show()

print("Mean order size:" + str(df["revenue"].mean()))
print("Median order size:" + str(df["revenue"].median()))

#Exercise 4

monthly_revenue = df.groupby("month")["revenue"].sum().reset_index()

plt.figure(figsize=(10, 6))
plt.plot(monthly_revenue["month"], monthly_revenue["revenue"],
         marker="o", color="blue")

plt.title("Total Revenue by Month")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.show()
plt.close()

plt.figure(figsize=(10, 6))
sns.histplot(df["revenue"], bins=20, color="#00FF00")
plt.title("Order Size Distribution")
plt.xlabel("Revenue ($)")
plt.ylabel("Frequency")
plt.savefig("charts/q3_order_size_distribution.png")
plt.show()

#Exercise 5

region_summary = df.groupby("region").agg(total_revenue = ("revenue", "sum"), 
                                           total_orders = ("order_id", "count"))

print(region_summary)
region_summary["aov"] = (region_summary["total_revenue"] / region_summary["total_orders"])

print(region_summary)

#Exercise 6 


#Chart 1: Total Revenue by Region
#Which region has the highest total revenue?
plt.bar(by_region["region"], by_region["revenue"])
plt.title("Total Revenue by Region")
plt.show()


#Chart 2: Monthly Revenue
#Which month has the highest revenue?
plt.plot(monthly["month"], monthly["revenue"])
plt.title("Monthly Revenue")
plt.show()

#Chart 3: Order Size Distribution
plt.hist(df["revenue"])
plt.title("Order Size Distribution")
plt.show()
