#Reflection 
#Reflection
#Reflection
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/clean_sales.csv", parse_dates= ["order_date"])


print(df.groupby("region")["revenue"].sum().reset_index())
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

monthly = df.groupby("month")['revenue'].sum().reset_index()


print("---Exercise 2---")

df['month'] = df['order_date'].dt.month

plt.plot(monthly["month"], monthly["revenue"],
          marker="o", color="#FF0000")
plt.title("Monthly Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q2_monthly_revenue.png")
plt.show()

