"""
Sales Data Analysis Project
============================
This script performs comprehensive data cleaning and exploratory data analysis (EDA)
on sales data to identify business trends, customer behavior, and product performance.

Author: Harshith
Email: mmharshith6@gmail.com
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Set plot style
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette("husl")

# ============================================================
# 1. DATA LOADING
# ============================================================
print("="*60)
print("SALES DATA ANALYSIS - DATA CLEANING & EDA")
print("="*60)

# Load the dataset
df = pd.read_csv('data/sales_data.csv')
print("\n✅ Data loaded successfully!")
print(f"Dataset shape: {df.shape}")
print(f"Number of rows: {df.shape[0]}")
print(f"Number of columns: {df.shape[1]}")

# ============================================================
# 2. DATA EXPLORATION
# ============================================================
print("\n" + "="*60)
print("2. DATA EXPLORATION")
print("="*60)

# Display first few rows
print("\n📊 First 5 rows of the dataset:")
print(df.head())

# Data types
print("\n📋 Data types:")
print(df.dtypes)

# Basic statistics
print("\n📈 Numerical columns statistics:")
print(df.describe())

# Missing values
print("\n❓ Missing values:")
missing_values = df.isnull().sum()
print(missing_values[missing_values > 0] if missing_values.sum() > 0 else "No missing values found!")

# ============================================================
# 3. DATA CLEANING
# ============================================================
print("\n" + "="*60)
print("3. DATA CLEANING")
print("="*60)

# Convert SaleDate to datetime
df['SaleDate'] = pd.to_datetime(df['SaleDate'])
print("✅ Converted SaleDate to datetime format")

# Extract useful date features
df['Year'] = df['SaleDate'].dt.year
df['Month'] = df['SaleDate'].dt.month
df['Day'] = df['SaleDate'].dt.day
df['DayOfWeek'] = df['SaleDate'].dt.day_name()
df['WeekNumber'] = df['SaleDate'].dt.isocalendar().week
df['MonthName'] = df['SaleDate'].dt.month_name()
print("✅ Extracted date features: Year, Month, Day, DayOfWeek, WeekNumber, MonthName")

# Validate TotalSale calculation
df['ExpectedTotal'] = df['Quantity'] * df['UnitPrice'] * (1 - df['Discount']/100)
df['Difference'] = abs(df['TotalSale'] - df['ExpectedTotal'])

# If difference is significant, flag it
incorrect_records = df[df['Difference'] > 1]
if len(incorrect_records) > 0:
    print(f"\n⚠️  Found {len(incorrect_records)} records with TotalSale calculation discrepancies")
else:
    print("\n✅ TotalSale calculations are correct")

# Add profit margin column (assuming 30% profit margin on average)
df['EstimatedCost'] = df['TotalSale'] * 0.7
df['Profit'] = df['TotalSale'] - df['EstimatedCost']
print("✅ Added EstimatedCost and Profit columns")

# Save cleaned data
df.to_csv('data/sales_data_cleaned.csv', index=False)
print("\n💾 Cleaned data saved to 'data/sales_data_cleaned.csv'")

# ============================================================
# 4. EXPLORATORY DATA ANALYSIS (EDA)
# ============================================================
print("\n" + "="*60)
print("4. EXPLORATORY DATA ANALYSIS")
print("="*60)

# 4.1 Category-wise Analysis
print("\n📊 CATEGORY-WISE ANALYSIS:")
category_sales = df.groupby('Category').agg({
    'TotalSale': ['sum', 'count', 'mean'],
    'Quantity': 'sum',
    'Profit': 'sum'
}).round(2)
category_sales.columns = ['TotalRevenue', 'NumberOfSales', 'AvgSaleValue', 'TotalQuantity', 'TotalProfit']
category_sales = category_sales.sort_values('TotalRevenue', ascending=False)
print(category_sales)

# 4.2 Region-wise Analysis
print("\n🌍 REGION-WISE ANALYSIS:")
region_sales = df.groupby('Region').agg({
    'TotalSale': ['sum', 'count', 'mean'],
    'Quantity': 'sum',
    'Profit': 'sum'
}).round(2)
region_sales.columns = ['TotalRevenue', 'NumberOfSales', 'AvgSaleValue', 'TotalQuantity', 'TotalProfit']
region_sales = region_sales.sort_values('TotalRevenue', ascending=False)
print(region_sales)

# 4.3 Customer Type Analysis
print("\n👥 CUSTOMER TYPE ANALYSIS:")
customer_sales = df.groupby('CustomerType').agg({
    'TotalSale': ['sum', 'count', 'mean'],
    'Quantity': 'sum',
    'Profit': 'sum'
}).round(2)
customer_sales.columns = ['TotalRevenue', 'NumberOfSales', 'AvgSaleValue', 'TotalQuantity', 'TotalProfit']
print(customer_sales)

# 4.4 Payment Method Analysis
print("\n💳 PAYMENT METHOD ANALYSIS:")
payment_sales = df.groupby('PaymentMethod').agg({
    'TotalSale': ['sum', 'count', 'mean'],
    'Quantity': 'sum'
}).round(2)
payment_sales.columns = ['TotalRevenue', 'NumberOfSales', 'AvgSaleValue', 'TotalQuantity']
payment_sales = payment_sales.sort_values('TotalRevenue', ascending=False)
print(payment_sales)

# 4.5 Top 10 Products by Revenue
print("\n🏆 TOP 10 PRODUCTS BY REVENUE:")
top_products = df.groupby('Product').agg({
    'TotalSale': 'sum',
    'Quantity': 'sum',
    'NumberOfSales': 'count'
}).round(2)
top_products = top_products.sort_values('TotalSale', ascending=False).head(10)
print(top_products)

# 4.6 Monthly Trends
print("\n📅 MONTHLY SALES TRENDS:")
monthly_sales = df.groupby('MonthName').agg({
    'TotalSale': 'sum',
    'NumberOfSales': 'count',
    'Profit': 'sum'
}).reindex(['January', 'February', 'March', 'April', 'May', 'June', 
            'July', 'August', 'September', 'October', 'November', 'December'])
monthly_sales = monthly_sales.dropna()
print(monthly_sales)

# 4.7 Day of Week Analysis
print("\n📆 DAY OF WEEK ANALYSIS:")
day_sales = df.groupby('DayOfWeek').agg({
    'TotalSale': 'sum',
    'NumberOfSales': 'count'
}).reindex(['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'])
day_sales = day_sales.dropna()
print(day_sales)

# ============================================================
# 5. SAVE ANALYSIS RESULTS
# ============================================================
print("\n" + "="*60)
print("5. SAVING ANALYSIS RESULTS")
print("="*60)

# Save summary statistics
summary_stats = {
    'Total Revenue': df['TotalSale'].sum(),
    'Total Profit': df['Profit'].sum(),
    'Total Number of Sales': len(df),
    'Average Sale Value': df['TotalSale'].mean(),
    'Total Quantity Sold': df['Quantity'].sum(),
    'Average Discount %': df['Discount'].mean(),
    'Top Region': region_sales.index[0],
    'Top Category': category_sales.index[0],
    'Top Product': top_products.index[0]
}

summary_df = pd.DataFrame(summary_stats.items(), columns=['Metric', 'Value'])
summary_df.to_csv('analysis_results/summary_statistics.csv', index=False)
print("✅ Summary statistics saved to 'analysis_results/summary_statistics.csv'")

print("\n" + "="*60)
print("✅ DATA CLEANING AND EDA COMPLETED SUCCESSFULLY!")
print("="*60)
print("\n📊 Key Insights:")
print(f"   • Total Revenue: ₹{df['TotalSale'].sum():,.2f}")
print(f"   • Total Profit: ₹{df['Profit'].sum():,.2f}")
print(f"   • Number of Transactions: {len(df)}")
print(f"   • Top Performing Region: {region_sales.index[0]}")
print(f"   • Top Product Category: {category_sales.index[0]}")
print(f"   • Best Selling Product: {top_products.index[0]}")
print("\n📁 Next Step: Run 'visualization.py' to generate charts and dashboards")
print("="*60)
