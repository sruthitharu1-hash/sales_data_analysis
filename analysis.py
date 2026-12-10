import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Create Sales Dataset
data = {
    "Product": ["Laptop", "Mobile", "Headphones", "Laptop", "Tablet",
                "Mobile", "Headphones", "Tablet", "Laptop", "Mobile",
                "Tablet", "Headphones"],
    "Category": ["Electronics", "Electronics", "Accessories",
                 "Electronics", "Electronics", "Electronics",
                 "Accessories", "Electronics", "Electronics",
                 "Electronics", "Electronics", "Accessories"],
    "Region": ["Chennai", "Chennai", "Bangalore", "Mumbai",
               "Chennai", "Bangalore", "Mumbai", "Chennai",
               "Bangalore", "Mumbai", "Chennai", "Bangalore"],
    "Sales": [50000, 20000, 5000, 55000, 25000, 22000,
              6000, 27000, 52000, 21000, 26000, 5500],
    "Quantity": [2, 4, 5, 2, 3, 4, 6, 3, 2, 4, 3, 5]
}

df = pd.DataFrame(data)

# 2. Display Dataset
print("\n--- SALES DATASET ---")
print(df)

# 3. Dataset Information
print("\n--- DATASET INFORMATION ---")
print(df.info())

# 4. Statistical Analysis
print("\n--- STATISTICAL SUMMARY ---")
print(df.describe())

# 5. Check Missing Values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# 6. Check Duplicate Values
print("\n--- DUPLICATE VALUES ---")
print(df.duplicated().sum())

# 7. Total Sales
print("\n--- TOTAL SALES ---")
print(df["Sales"].sum())

# 8. Sales by Product
print("\n--- PRODUCT-WISE SALES ---")
print(df.groupby("Product")["Sales"].sum())

# 9. Region-wise Sales
print("\n--- REGION-WISE SALES ---")
print(df.groupby("Region")["Sales"].sum())

# 10. Create Visualizations
sns.set_theme(style="whitegrid")

# Product Sales Chart
plt.figure(figsize=(8, 5))
df.groupby("Product")["Sales"].sum().plot(
    kind="bar", color="skyblue"
)
plt.title("Product-wise Sales Analysis")
plt.xlabel("Products")
plt.ylabel("Sales")
plt.tight_layout()
plt.show()

# Region Sales Chart
plt.figure(figsize=(8, 5))
df.groupby("Region")["Sales"].sum().plot(
    kind="bar", color="orange"
)
plt.title("Region-wise Sales Analysis")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.tight_layout()
plt.show()

# Sales Distribution
plt.figure(figsize=(8, 5))
sns.histplot(df["Sales"], bins=6, kde=True)
plt.title("Sales Distribution")
plt.xlabel("Sales")
plt.tight_layout()
plt.show()

# 11. Final Insights
print("\n--- KEY FINDINGS ---")
print("Total Sales:", df["Sales"].sum())
print("Best Selling Product:",
      df.groupby("Product")["Sales"].sum().idxmax())
print("Top Sales Region:",
      df.groupby("Region")["Sales"].sum().idxmax())

print("\nEDA ANALYSIS COMPLETED SUCCESSFULLY!")