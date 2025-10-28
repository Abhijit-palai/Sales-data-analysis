# ================================
# SALES DATA ANALYSIS PROJECT
# ================================

# Import required libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Optional: set better visualization style
sns.set(style="whitegrid")

# ================================
# 1️⃣ Load the Dataset
# ================================
# Example file name: 'SampleSuperstore.csv'
# (Download from Kaggle: https://www.kaggle.com/datasets/vivek468/superstore-dataset-final)
df = pd.read_csv("SampleSuperstore.csv",encoding="latin1")

# Display first few rows
print("Preview of the dataset:")
print(df.head())

# ================================
# 2️⃣ Basic Info and Cleaning
# ================================
print("\nDataset Info:")
print(df.info())

# Check missing values
print("\nMissing Values:")
print(df.isna().sum())

# Drop duplicate rows if any
df.drop_duplicates(inplace=True)

# Convert 'Order Date' to datetime if not already
df['Order Date'] = pd.to_datetime(df['Order Date'], errors='coerce')

# Drop rows with invalid dates
df = df.dropna(subset=['Order Date'])

# Create new columns for month and year
df['Month'] = df['Order Date'].dt.month
df['Year'] = df['Order Date'].dt.year

# ================================
# 3️⃣ Calculate Total Revenue per Month
# ================================
df['Revenue'] = df['Sales']  # Assuming 'Sales' is the revenue per order

monthly_revenue = df.groupby(['Year', 'Month'])['Revenue'].sum().reset_index()

print("\nTotal Revenue per Month:")
print(monthly_revenue.head())

# Plot revenue trend
plt.figure(figsize=(10,5))
sns.lineplot(data=monthly_revenue, x='Month', y='Revenue', hue='Year', marker='o')
plt.title('Total Monthly Revenue Over Time', fontsize=14)
plt.xlabel('Month')
plt.ylabel('Revenue')
plt.legend(title='Year')
plt.tight_layout()
plt.show()

# ================================
# 4️⃣ Top 10 Best-Selling Products
# ================================
top_products = df.groupby('Product Name')['Revenue'].sum().sort_values(ascending=False).head(10)
print("\nTop 10 Best-Selling Products:")
print(top_products)

# Plot
plt.figure(figsize=(10,6))
sns.barplot(x=top_products.values, y=top_products.index, palette='Blues_d')
plt.title('Top 10 Best-Selling Products', fontsize=14)
plt.xlabel('Total Revenue')
plt.ylabel('Product Name')
plt.tight_layout()
plt.show()

# ================================
# 5️⃣ Sales by Category and Region
# ================================
category_region = df.groupby(['Category', 'Region'])['Revenue'].sum().reset_index()

print("\nRevenue by Category and Region:")
print(category_region)

# Plot as a grouped bar chart
plt.figure(figsize=(10,6))
sns.barplot(data=category_region, x='Category', y='Revenue', hue='Region')
plt.title('Sales by Category and Region', fontsize=14)
plt.xlabel('Category')
plt.ylabel('Total Revenue')
plt.legend(title='Region')
plt.tight_layout()
plt.show()

# ================================
# 6️⃣ Optional Insights
# ================================
# Find region with highest total sales
region_sales = df.groupby('Region')['Revenue'].sum().sort_values(ascending=False)
print("\nRegion-wise Total Sales:")
print(region_sales)

# Category with highest profit margin (if Profit column exists)
if 'Profit' in df.columns:
    category_profit = df.groupby('Category')['Profit'].sum().sort_values(ascending=False)
    print("\nProfit by Category:")
    print(category_profit)

    plt.figure(figsize=(8,5))
    sns.barplot(x=category_profit.values, y=category_profit.index, palette='Greens_d')
    plt.title('Total Profit by Category')
    plt.xlabel('Total Profit')
    plt.ylabel('Category')
    plt.tight_layout()
    plt.show()

print("\n✅ Analysis Completed Successfully!")
