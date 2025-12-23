# Online Shopping Wishlist Analysis
# Minor 1 – Pandas Project

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# -------------------------------
# 1. Create Sample Wishlist Data
# -------------------------------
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

# -------------------------------
# 2. Display Data
# -------------------------------
print("Sample Wishlist Data:\n")
print(df.head())

# -------------------------------
# 3. Statistics Report
# -------------------------------
print("\nStatistical Summary:\n")
print(df.describe())

# -------------------------------
# 4. Demand Analysis
# -------------------------------
item_demand = df["Item"].value_counts()
print("\nItem Demand:\n")
print(item_demand)

# -------------------------------
# 5. Bar Chart – Item Demand
# -------------------------------
plt.figure()
item_demand.plot(kind="bar")
plt.title("Most Wished Items")
plt.xlabel("Item")
plt.ylabel("Wishlist Count")
plt.show()

# -------------------------------
# 6. Monthly Demand Analysis
# -------------------------------
monthly_demand = df.groupby("Month").size()
print("\nMonthly Demand:\n")
print(monthly_demand)

# -------------------------------
# 7. Bar Chart – Monthly Demand
# -------------------------------
plt.figure()
monthly_demand.plot(kind="bar")
plt.title("Monthly Wishlist Demand")
plt.xlabel("Month")
plt.ylabel("Total Wishlist Items")
plt.show()
