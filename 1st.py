import pandas as pd

# Load data
df = pd.read_csv("Sample - Superstore.csv", encoding='latin1')

# Basic info
print(" DATA OVERVIEW ")
print(df.info())

# Sales Analysis
print("\n SALES BY CATEGORY ")
category_sales = df.groupby("Category")["Sales"].sum()
print(category_sales)

# Profit Analysis
print("\n PROFIT BY CATEGORY ")
category_profit = df.groupby("Category")["Profit"].sum()
print(category_profit)

# Discount Analysis
df["Discount_Percentage"] = df["Discount"] * 100
print("\n DISCOUNT VS PROFIT ")
discount_affect = df.groupby("Category")[["Profit", "Discount_Percentage"]].mean()
print(discount_affect)

# Time Analysis
df["Order Date"] = pd.to_datetime(df["Order Date"])
print("\n SALES TREND OVER TIME ")
time = df.groupby(df["Order Date"].dt.year)["Sales"].sum()
print(time)

import matplotlib.pyplot as plt

category_sales.plot(kind="bar")

plt.title("Sales by Category", fontsize=14)
plt.xlabel("Category")
plt.ylabel("Sales")
plt.xticks(rotation=0)  # makes labels straight

plt.tight_layout()  # fixes spacing
plt.show()