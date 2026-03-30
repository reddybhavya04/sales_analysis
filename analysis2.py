import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("sales_data.csv")

# Profit
df["Profit"] = df["Sales"] - df["Cost"]

print("Full Data:\n", df)

# Filter: only Hyderabad
hyd = df[df["City"] == "Hyderabad"]
print("\nHyderabad Data:\n", hyd)

# Total profit by product
grouped = df.groupby("Product")["Profit"].sum()
print("\nProfit by Product:\n", grouped)

# Graph
grouped.plot(kind="bar")
plt.title("Profit by Product")
plt.show()