import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
# -----------------------------
# Load Data
# -----------------------------
df = pd.read_csv("sales_data.csv")

# -----------------------------
# Data Cleaning
# -----------------------------
df['Date'] = pd.to_datetime(df['Date'])
# Create Revenue Column
df['Revenue'] = df['Quantity'] * df['Price']
# Extract Month
df['Month'] = df['Date'].dt.month_name()

# -----------------------------
# Basic Statistics
# -----------------------------
total_sales = df['Revenue'].sum()
avg_order_value = df['Revenue'].mean()
total_orders = df['Order_ID'].nunique() # Return number of unique elements in the object.Excludes NA values by default

print("========== SALES REPORT ==========")
print(f"Total Revenue: ₹{total_sales:,.0f}")
print(f"Average Order Value: ₹{avg_order_value:,.0f}")
print(f"Total Orders: {total_orders}")

# -----------------------------
# Regional Performance
# -----------------------------
region_sales = (
df.groupby('Region')['Revenue']
.sum()
.sort_values(ascending=False)
)
print("\nRegion Sales")
print(region_sales)

# -----------------------------
# Product Performance
# -----------------------------
product_sales = (
df.groupby('Product')['Revenue']
.sum()
.sort_values(ascending=False)
)
print("\nTop Products")
print(product_sales)


# -----------------------------
#* Dashboard Layout
# -----------------------------
sns.set_style("whitegrid")
fig, axes = plt.subplots(2, 2, figsize=(16, 10)) # plot is divided into 4 parts [(0,0),(0,1),(1,0),(1,1)]
# -----------------------------------
# 1 Monthly Revenue Trend
# -----------------------------------
monthly_sales = (
df.groupby('Month')['Revenue']
.sum()
)
sns.lineplot(
x=monthly_sales.index,
y=monthly_sales.values,
marker='*',
ax=axes[0,0]
)
axes[0,0].set_title("Monthly Revenue Trend")
axes[0,0].tick_params(axis='x', rotation=45)

# -----------------------------------
# 2 Region Revenue
# -----------------------------------
sns.barplot(
x=region_sales.index,
y=region_sales.values,
palette='viridis',
ax=axes[0,1]
)
axes[0,1].set_title("Revenue by Region")
axes[0,1].set_ylabel("Revenue")

# -----------------------------------
# 3 Category Revenue
# -----------------------------------
category_sales = (
df.groupby('Category')['Revenue']
.sum()
)
axes[1,0].pie(
category_sales.values,
labels=category_sales.index,
autopct='%1.1f%%'
)
axes[1,0].set_title("Category Contribution")

# -----------------------------------
# 4 Product Revenue
# -----------------------------------
sns.barplot(
x=product_sales.index,
y=product_sales.values,
palette='magma',
ax=axes[1,1]
)
axes[1,1].set_title("Top Products")
axes[1,1].tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.show()

# ================== analysis using numpy =========================

revenues = np.array(df['Revenue'])
print("\nNUMPY ANALYSIS")
print("Highest Sale:", np.max(revenues))
print("Lowest Sale:", np.min(revenues))
print("Average Revenue:", np.mean(revenues))
print("Median Revenue:", np.median(revenues))
print("Standard Deviation:", np.std(revenues))


# Correlation Analysis

plt.figure(figsize=(8,5))
corr = df[['Quantity','Price','Revenue']].corr()
sns.heatmap(
corr,
annot=True,
cmap='coolwarm'
)
plt.title("Correlation Matrix")
plt.show()

# Business Insights Section

best_region = region_sales.idxmax()
best_product = product_sales.idxmax()
print("\nBUSINESS INSIGHTS")
print(f"Best Performing Region: {best_region}")
print(f"Best Selling Product: {best_product}")
print(f"Total Revenue Generated: ₹{total_sales:,.0f}")
