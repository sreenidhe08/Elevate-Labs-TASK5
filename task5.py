# ============================================
# Task 5: Data Analysis on CSV Files
# Objective: Analyze sales data using Pandas
# ============================================

# Step 1: Import Required Libraries
import pandas as pd
import matplotlib.pyplot as plt

# Optional: Better visualization
plt.style.use('seaborn-v0_8')

# --------------------------------------------
# Step 2: Load CSV Data
# --------------------------------------------
# Replace 'sales_data.csv' with your actual CSV file path
df = pd.read_csv("data.csv")

# Preview first 5 rows
print("First 5 rows of the dataset:")
print(df.head())

# --------------------------------------------
# Step 3: Basic Data Exploration
# --------------------------------------------
print("\nShape of the dataset (rows, columns):", df.shape)
print("\nData Info:")
print(df.info())

print("\nSummary Statistics:")
print(df.describe())

print("\nMissing Values per Column:")
print(df.isnull().sum())

# --------------------------------------------
# Step 4: Data Cleaning (if needed)
# --------------------------------------------
# Example: Drop rows with missing values (if any)
df.dropna(inplace=True)

# Convert Date column to datetime
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

# Remove rows where Date could not be parsed
df = df.dropna(subset=['Date'])

# --------------------------------------------
# Step 5: Grouping and Aggregation
# --------------------------------------------

# 5.1 Total Sales by Product
total_sales_by_product = df.groupby('Product')['Sales'].sum()
print("\nTotal Sales by Product:")
print(total_sales_by_product)

# 5.2 Total Sales by Region
total_sales_by_region = df.groupby('Region')['Sales'].sum()
print("\nTotal Sales by Region:")
print(total_sales_by_region)

# 5.3 Monthly Sales Trend
monthly_sales = df.groupby(df['Date'].dt.to_period('M'))['Sales'].sum()
print("\nMonthly Sales Trend:")
print(monthly_sales)

# --------------------------------------------
# Step 6: Visualization
# --------------------------------------------

# 6.1 Bar Chart: Sales by Product
plt.figure(figsize=(8,5))
total_sales_by_product.plot(kind='bar', color='skyblue', edgecolor='black')
plt.title("Total Sales by Product", fontsize=14)
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 6.2 Pie Chart: Sales by Region
plt.figure(figsize=(6,6))
total_sales_by_region.plot(kind='pie', autopct='%1.1f%%', startangle=90, colors=['#ff9999','#66b3ff','#99ff99','#ffcc99'])
plt.title("Sales Distribution by Region", fontsize=14)
plt.ylabel("")
plt.tight_layout()
plt.show()

# 6.3 Line Chart: Monthly Sales Trend
plt.figure(figsize=(8,5))
monthly_sales.plot(kind='line', marker='o', color='green')
plt.title("Monthly Sales Trend", fontsize=14)
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.grid(True)
plt.tight_layout()
plt.show()

# --------------------------------------------
# Step 7: Save Cleaned Data
# --------------------------------------------
df.to_csv("cleaned_sales_data.csv", index=False)
print("\nCleaned data saved to 'cleaned_sales_data.csv'")

print("\n--- Data Analysis Completed Successfully ---")
