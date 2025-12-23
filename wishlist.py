import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
np.random.seed(1)
data = {
    "User_ID": np.random.randint(1001, 1020, 50),
    "Item": np.random.choice(
        ["Mobile", "Laptop", "Headphones", "Smartwatch", "Shoes", "Backpack"], 50
    ),
    "Category": np.random.choice(
        ["Electronics", "Fashion", "Accessories"], 50
    ),
    "Price": np.random.randint(500, 80000, 50),
    "Month": np.random.choice(
        ["Jan", "Feb", "Mar", "Apr", "May"], 50
    )
}

df = pd.DataFrame(data)
print("Sample Wishlist Data:\n")
print(df.head())
print("\nStatistical Summary:\n")
print(df.describe())

item_demand = df["Item"].value_counts()
print("\nItem Demand:\n")
print(item_demand)

plt.figure()
item_demand.plot(kind="bar")
plt.title("Most Wished Items")
plt.xlabel("Item")
plt.ylabel("Wishlist Count")
plt.show()

monthly_demand = df.groupby("Month").size()
print("\nMonthly Demand:\n")
print(monthly_demand)

plt.figure()
monthly_demand.plot(kind="bar")
plt.title("Monthly Wishlist Demand")
plt.xlabel("Month")
plt.ylabel("Total Wishlist Items")
plt.show()
