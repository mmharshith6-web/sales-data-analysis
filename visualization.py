"""
Sales Data Visualization & Dashboard
======================================
This script creates comprehensive visualizations and saves them for 
Power BI integration and business reporting.

Author: Harshith
Email: mmharshith6@gmail.com
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os
from datetime import datetime

# Create output directory for visualizations
os.makedirs('visualizations', exist_ok=True)
os.makedirs('analysis_results', exist_ok=True)

# Set style
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette("husl")
font_size = 12

# Load cleaned data
df = pd.read_csv('data/sales_data_cleaned.csv')
df['SaleDate'] = pd.to_datetime(df['SaleDate'])

print("="*60)
print("SALES DATA VISUALIZATION & DASHBOARD")
print("="*60)
print("\n🎨 Generating visualizations...\n")

# ============================================================
# 1. CATEGORY-WISE SALES ANALYSIS
# ============================================================
fig, axes = plt.subplots(2, 2, figsize=(16, 12))
fig.suptitle('Category-Wise Sales Analysis', fontsize=20, fontweight='bold', y=0.98)

# 1.1 Total Revenue by Category
category_revenue = df.groupby('Category')['TotalSale'].sum().sort_values(ascending=False)
colors = sns.color_palette("husl", len(category_revenue))
axes[0, 0].barh(category_revenue.index, category_revenue.values, color=colors, edgecolor='black', alpha=0.8)
axes[0, 0].set_xlabel('Total Revenue (₹)', fontsize=13, fontweight='bold')
axes[0, 0].set_ylabel('Category', fontsize=13, fontweight='bold')
axes[0, 0].set_title('Total Revenue by Category', fontsize=14, fontweight='bold')
axes[0, 0].tick_params(axis='both', labelsize=11)
for i, v in enumerate(category_revenue.values):
    axes[0, 0].text(v + 1000, i, f'₹{v:,.0f}', va='center', fontsize=10, fontweight='bold')

# 1.2 Quantity Sold by Category
category_quantity = df.groupby('Category')['Quantity'].sum().sort_values(ascending=False)
axes[0, 1].bar(category_quantity.index, category_quantity.values, color=colors, edgecolor='black', alpha=0.8)
axes[0, 1].set_xlabel('Quantity Sold', fontsize=13, fontweight='bold')
axes[0, 1].set_ylabel('Category', fontsize=13, fontweight='bold')
axes[0, 1].set_title('Quantity Sold by Category', fontsize=14, fontweight='bold')
axes[0, 1].tick_params(axis='x', rotation=45, labelsize=11)
axes[0, 1].tick_params(axis='y', labelsize=11)
for i, v in enumerate(category_quantity.values):
    axes[0, 1].text(i, v + 5, f'{v:,}', ha='center', fontsize=10, fontweight='bold')

# 1.3 Profit by Category
category_profit = df.groupby('Category')['Profit'].sum().sort_values(ascending=False)
axes[1, 0].barh(category_profit.index, category_profit.values, color=colors, edgecolor='black', alpha=0.8)
axes[1, 0].set_xlabel('Total Profit (₹)', fontsize=13, fontweight='bold')
axes[1, 0].set_ylabel('Category', fontsize=13, fontweight='bold')
axes[1, 0].set_title('Total Profit by Category', fontsize=14, fontweight='bold')
axes[1, 0].tick_params(axis='both', labelsize=11)
for i, v in enumerate(category_profit.values):
    axes[1, 0].text(v + 1000, i, f'₹{v:,.0f}', va='center', fontsize=10, fontweight='bold')

# 1.4 Average Sale Value by Category
category_avg = df.groupby('Category')['TotalSale'].mean().sort_values(ascending=False)
axes[1, 1].bar(category_avg.index, category_avg.values, color=colors, edgecolor='black', alpha=0.8)
axes[1, 1].set_xlabel('Average Sale Value (₹)', fontsize=13, fontweight='bold')
axes[1, 1].set_ylabel('Category', fontsize=13, fontweight='bold')
axes[1, 1].set_title('Average Sale Value by Category', fontsize=14, fontweight='bold')
axes[1, 1].tick_params(axis='x', rotation=45, labelsize=11)
axes[1, 1].tick_params(axis='y', labelsize=11)
for i, v in enumerate(category_avg.values):
    axes[1, 1].text(i, v + 1000, f'₹{v:,.0f}', ha='center', fontsize=10, fontweight='bold')

plt.tight_layout()
plt.savefig('visualizations/01_category_analysis.png', dpi=300, bbox_inches='tight')
plt.close()
print("✅ Saved: 01_category_analysis.png")

# ============================================================
# 2. REGION-WISE SALES ANALYSIS
# ============================================================
fig, axes = plt.subplots(2, 2, figsize=(16, 12))
fig.suptitle('Region-Wise Sales Performance', fontsize=20, fontweight='bold', y=0.98)

region_data = df.groupby('Region').agg({
    'TotalSale': 'sum',
    'Quantity': 'sum',
    'Profit': 'sum',
    'OrderID': 'count'
}).sort_values('TotalSale', ascending=False)

colors_region = sns.color_palette("Set2", 4)

# 2.1 Revenue by Region
axes[0, 0].pie(region_data['TotalSale'].values, labels=region_data.index, 
               autopct='%1.1f%%', colors=colors_region, startangle=90,
               textprops={'fontsize': 13, 'fontweight': 'bold'})
axes[0, 0].set_title('Revenue Distribution by Region', fontsize=14, fontweight='bold')

# 2.2 Quantity by Region
axes[0, 1].bar(region_data.index, region_data['Quantity'].values, color=colors_region, edgecolor='black', alpha=0.8)
axes[0, 1].set_xlabel('Region', fontsize=13, fontweight='bold')
axes[0, 1].set_ylabel('Quantity Sold', fontsize=13, fontweight='bold')
axes[0, 1].set_title('Quantity Sold by Region', fontsize=14, fontweight='bold')
axes[0, 1].tick_params(axis='both', labelsize=11)
for i, v in enumerate(region_data['Quantity'].values):
    axes[0, 1].text(i, v + 5, f'{v:,}', ha='center', fontsize=11, fontweight='bold')

# 2.3 Profit by Region
axes[1, 0].barh(region_data.index, region_data['Profit'].values, color=colors_region, edgecolor='black', alpha=0.8)
axes[1, 0].set_xlabel('Total Profit (₹)', fontsize=13, fontweight='bold')
axes[1, 0].set_ylabel('Region', fontsize=13, fontweight='bold')
axes[1, 0].set_title('Profit by Region', fontsize=14, fontweight='bold')
axes[1, 0].tick_params(axis='both', labelsize=11)
for i, v in enumerate(region_data['Profit'].values):
    axes[1, 0].text(v + 1000, i, f'₹{v:,.0f}', va='center', fontsize=11, fontweight='bold')

# 2.4 Number of Transactions
axes[1, 1].bar(region_data.index, region_data['OrderID'].values, color=colors_region, edgecolor='black', alpha=0.8)
axes[1, 1].set_xlabel('Region', fontsize=13, fontweight='bold')
axes[1, 1].set_ylabel('Number of Transactions', fontsize=13, fontweight='bold')
axes[1, 1].set_title('Transaction Count by Region', fontsize=14, fontweight='bold')
axes[1, 1].tick_params(axis='both', labelsize=11)
for i, v in enumerate(region_data['OrderID'].values):
    axes[1, 1].text(i, v + 0.5, f'{v}', ha='center', fontsize=11, fontweight='bold')

plt.tight_layout()
plt.savefig('visualizations/02_region_analysis.png', dpi=300, bbox_inches='tight')
plt.close()
print("✅ Saved: 02_region_analysis.png")

# ============================================================
# 3. CUSTOMER TYPE & PAYMENT ANALYSIS
# ============================================================
fig, axes = plt.subplots(1, 3, figsize=(18, 6))
fig.suptitle('Customer Type & Payment Method Analysis', fontsize=20, fontweight='bold', y=0.98)

# 3.1 Customer Type Revenue
customer_revenue = df.groupby('CustomerType')['TotalSale'].sum()
colors_cust = sns.color_palette("pastel", len(customer_revenue))
axes[0].pie(customer_revenue.values, labels=customer_revenue.index, autopct='%1.1f%%',
            colors=colors_cust, startangle=90, textprops={'fontsize': 14, 'fontweight': 'bold'})
axes[0].set_title('Revenue by Customer Type', fontsize=15, fontweight='bold')

# 3.2 Payment Method Distribution
payment_count = df.groupby('PaymentMethod')['OrderID'].count().sort_values(ascending=False)
colors_pay = sns.color_palette("muted", len(payment_count))
axes[1].barh(payment_count.index, payment_count.values, color=colors_pay, edgecolor='black', alpha=0.8)
axes[1].set_xlabel('Number of Transactions', fontsize=13, fontweight='bold')
axes[1].set_ylabel('Payment Method', fontsize=13, fontweight='bold')
axes[1].set_title('Payment Method Usage', fontsize=15, fontweight='bold')
axes[1].tick_params(axis='both', labelsize=11)
for i, v in enumerate(payment_count.values):
    axes[1].text(v + 1, i, f'{v}', va='center', fontsize=11, fontweight='bold')

# 3.3 Average Sale by Customer Type & Payment
customer_payment_avg = df.groupby(['CustomerType', 'PaymentMethod'])['TotalSale'].mean().unstack()
customer_payment_avg.plot(kind='bar', ax=axes[2], edgecolor='black', alpha=0.8)
axes[2].set_xlabel('Customer Type', fontsize=13, fontweight='bold')
axes[2].set_ylabel('Average Sale Value (₹)', fontsize=13, fontweight='bold')
axes[2].set_title('Avg Sale Value by Customer Type & Payment', fontsize=15, fontweight='bold')
axes[2].tick_params(axis='x', rotation=0, labelsize=11)
axes[2].tick_params(axis='y', labelsize=11)
axes[2].legend(title='Payment Method', fontsize=10, title_fontsize=11)

plt.tight_layout()
plt.savefig('visualizations/03_customer_payment_analysis.png', dpi=300, bbox_inches='tight')
plt.close()
print("✅ Saved: 03_customer_payment_analysis.png")

# ============================================================
# 4. TOP 10 PRODUCTS ANALYSIS
# ============================================================
fig, axes = plt.subplots(1, 2, figsize=(18, 7))
fig.suptitle('Top 10 Products Performance Analysis', fontsize=20, fontweight='bold', y=0.98)

top_products = df.groupby('Product').agg({
    'TotalSale': 'sum',
    'Quantity': 'sum'
}).sort_values('TotalSale', ascending=False).head(10)

colors_prod = sns.color_palette("viridis", 10)

# 4.1 Top 10 Products by Revenue
axes[0].barh(top_products.index, top_products['TotalSale'].values, color=colors_prod, edgecolor='black', alpha=0.8)
axes[0].set_xlabel('Total Revenue (₹)', fontsize=13, fontweight='bold')
axes[0].set_ylabel('Product', fontsize=13, fontweight='bold')
axes[0].set_title('Top 10 Products by Revenue', fontsize=15, fontweight='bold')
axes[0].tick_params(axis='y', labelsize=11)
for i, v in enumerate(top_products['TotalSale'].values):
    axes[0].text(v + 2000, i, f'₹{v:,.0f}', va='center', fontsize=10, fontweight='bold')
axes[0].invert_yaxis()

# 4.2 Top 10 Products by Quantity
top_products_qty = top_products.sort_values('Quantity', ascending=False)
axes[1].bar(top_products_qty.index, top_products_qty['Quantity'].values, color=colors_prod, edgecolor='black', alpha=0.8)
axes[1].set_xlabel('Quantity Sold', fontsize=13, fontweight='bold')
axes[1].set_ylabel('Product', fontsize=13, fontweight='bold')
axes[1].set_title('Top 10 Products by Quantity Sold', fontsize=15, fontweight='bold')
axes[1].tick_params(axis='x', labelsize=11)
axes[1].tick_params(axis='y', rotation=45, labelsize=10)
for i, v in enumerate(top_products_qty['Quantity'].values):
    axes[1].text(i, v + 2, f'{v:,}', ha='center', fontsize=10, fontweight='bold')

plt.tight_layout()
plt.savefig('visualizations/04_top_products_analysis.png', dpi=300, bbox_inches='tight')
plt.close()
print("✅ Saved: 04_top_products_analysis.png")

# ============================================================
# 5. TIME-SERIES ANALYSIS
# ============================================================
fig, axes = plt.subplots(2, 2, figsize=(16, 12))
fig.suptitle('Time-Series Sales Trends', fontsize=20, fontweight='bold', y=0.98)

# 5.1 Daily Sales Trend
daily_sales = df.groupby('SaleDate')['TotalSale'].sum()
axes[0, 0].plot(daily_sales.index, daily_sales.values, color='steelblue', linewidth=2, marker='o', markersize=4)
axes[0, 0].set_xlabel('Date', fontsize=13, fontweight='bold')
axes[0, 0].set_ylabel('Total Sales (₹)', fontsize=13, fontweight='bold')
axes[0, 0].set_title('Daily Sales Trend', fontsize=15, fontweight='bold')
axes[0, 0].tick_params(axis='x', rotation=45, labelsize=10)
axes[0, 0].tick_params(axis='y', labelsize=11)
axes[0, 0].fill_between(daily_sales.index, daily_sales.values, alpha=0.3, color='steelblue')

# 5.2 Sales by Day of Week
day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
day_sales = df.groupby('DayOfWeek')['TotalSale'].sum().reindex(day_order)
colors_day = sns.color_palette("coolwarm", len(day_sales))
axes[0, 1].bar(day_sales.index, day_sales.values, color=colors_day, edgecolor='black', alpha=0.8)
axes[0, 1].set_xlabel('Day of Week', fontsize=13, fontweight='bold')
axes[0, 1].set_ylabel('Total Sales (₹)', fontsize=13, fontweight='bold')
axes[0, 1].set_title('Sales by Day of Week', fontsize=15, fontweight='bold')
axes[0, 1].tick_params(axis='x', rotation=45, labelsize=11)
axes[0, 1].tick_params(axis='y', labelsize=11)
for i, v in enumerate(day_sales.values):
    axes[0, 1].text(i, v + 5000, f'₹{v:,.0f}', ha='center', fontsize=9, fontweight='bold')

# 5.3 Monthly Sales Trend
month_order = ['January', 'February', 'March', 'April', 'May', 'June', 
               'July', 'August', 'September', 'October', 'November', 'December']
monthly_sales = df.groupby('MonthName')['TotalSale'].sum().reindex(month_order).dropna()
colors_month = sns.color_palette("autumn", len(monthly_sales))
axes[1, 0].bar(monthly_sales.index, monthly_sales.values, color=colors_month, edgecolor='black', alpha=0.8)
axes[1, 0].set_xlabel('Month', fontsize=13, fontweight='bold')
axes[1, 0].set_ylabel('Total Sales (₹)', fontsize=13, fontweight='bold')
axes[1, 0].set_title('Monthly Sales Trend', fontsize=15, fontweight='bold')
axes[1, 0].tick_params(axis='x', rotation=45, labelsize=11)
axes[1, 0].tick_params(axis='y', labelsize=11)
for i, v in enumerate(monthly_sales.values):
    axes[1, 0].text(i, v + 5000, f'₹{v:,.0f}', ha='center', fontsize=10, fontweight='bold')

# 5.4 Week Number Trend
weekly_sales = df.groupby('WeekNumber')['TotalSale'].sum()
axes[1, 1].plot(weekly_sales.index, weekly_sales.values, color='green', linewidth=2, marker='s', markersize=4)
axes[1, 1].set_xlabel('Week Number', fontsize=13, fontweight='bold')
axes[1, 1].set_ylabel('Total Sales (₹)', fontsize=13, fontweight='bold')
axes[1, 1].set_title('Weekly Sales Trend', fontsize=15, fontweight='bold')
axes[1, 1].tick_params(axis='both', labelsize=11)
axes[1, 1].fill_between(weekly_sales.index, weekly_sales.values, alpha=0.3, color='green')

plt.tight_layout()
plt.savefig('visualizations/05_time_series_analysis.png', dpi=300, bbox_inches='tight')
plt.close()
print("✅ Saved: 05_time_series_analysis.png")

# ============================================================
# 6. DISCOUNT & PROFIT ANALYSIS
# ============================================================
fig, axes = plt.subplots(2, 2, figsize=(16, 12))
fig.suptitle('Discount & Profit Analysis', fontsize=20, fontweight='bold', y=0.98)

# 6.1 Discount Distribution
axes[0, 0].hist(df['Discount'], bins=15, color='coral', edgecolor='black', alpha=0.7)
axes[0, 0].set_xlabel('Discount (%)', fontsize=13, fontweight='bold')
axes[0, 0].set_ylabel('Frequency', fontsize=13, fontweight='bold')
axes[0, 0].set_title('Discount Distribution', fontsize=15, fontweight='bold')
axes[0, 0].tick_params(axis='both', labelsize=11)
axes[0, 0].axvline(df['Discount'].mean(), color='red', linestyle='--', linewidth=2, label=f'Avg: {df["Discount"].mean():.1f}%')
axes[0, 0].legend(fontsize=11)

# 6.2 Profit vs Discount Scatter
axes[0, 1].scatter(df['Discount'], df['Profit'], alpha=0.6, color='purple', edgecolor='black')
axes[0, 1].set_xlabel('Discount (%)', fontsize=13, fontweight='bold')
axes[0, 1].set_ylabel('Profit (₹)', fontsize=13, fontweight='bold')
axes[0, 1].set_title('Profit vs Discount Relationship', fontsize=15, fontweight='bold')
axes[0, 1].tick_params(axis='both', labelsize=11)

# 6.3 Profit by Category
category_profit = df.groupby('Category')['Profit'].sum().sort_values(ascending=False)
axes[1, 0].pie(category_profit.values, labels=category_profit.index, autopct='%1.1f%%',
               colors=sns.color_palette("pastel", len(category_profit)), startangle=90,
               textprops={'fontsize': 12, 'fontweight': 'bold'})
axes[1, 0].set_title('Profit Distribution by Category', fontsize=15, fontweight='bold')

# 6.4 Average Discount by Region
region_discount = df.groupby('Region')['Discount'].mean().sort_values(ascending=False)
axes[1, 1].barh(region_discount.index, region_discount.values, color='teal', edgecolor='black', alpha=0.8)
axes[1, 1].set_xlabel('Average Discount (%)', fontsize=13, fontweight='bold')
axes[1, 1].set_ylabel('Region', fontsize=13, fontweight='bold')
axes[1, 1].set_title('Average Discount by Region', fontsize=15, fontweight='bold')
axes[1, 1].tick_params(axis='both', labelsize=11)
for i, v in enumerate(region_discount.values):
    axes[1, 1].text(v + 0.2, i, f'{v:.1f}%', va='center', fontsize=11, fontweight='bold')

plt.tight_layout()
plt.savefig('visualizations/06_discount_profit_analysis.png', dpi=300, bbox_inches='tight')
plt.close()
print("✅ Saved: 06_discount_profit_analysis.png")

# ============================================================
# 7. COMPREHENSIVE DASHBOARD SUMMARY
# ============================================================
fig = plt.figure(figsize=(20, 10))
fig.suptitle('SALES DASHBOARD - KEY METRICS', fontsize=22, fontweight='bold', y=0.98)

# Create grid
gs = fig.add_gridspec(3, 4, hspace=0.3, wspace=0.3)

# Key Metrics (Top Row)
ax1 = fig.add_subplot(gs[0, 0])
ax1.text(0.5, 0.5, f"₹{df['TotalSale'].sum():,.0f}", ha='center', va='center', fontsize=24, fontweight='bold', color='steelblue')
ax1.text(0.5, 0.2, 'TOTAL REVENUE', ha='center', va='center', fontsize=12, fontweight='bold', color='gray')
ax1.set_xlim(0, 1)
ax1.set_ylim(0, 1)
ax1.axis('off')
ax1.patch.set_facecolor('#f0f8ff')
ax1.patch.set_alpha(0.5)

ax2 = fig.add_subplot(gs[0, 1])
ax2.text(0.5, 0.5, f"₹{df['Profit'].sum():,.0f}", ha='center', va='center', fontsize=24, fontweight='bold', color='green')
ax2.text(0.5, 0.2, 'TOTAL PROFIT', ha='center', va='center', fontsize=12, fontweight='bold', color='gray')
ax2.set_xlim(0, 1)
ax2.set_ylim(0, 1)
ax2.axis('off')
ax2.patch.set_facecolor('#f0fff0')
ax2.patch.set_alpha(0.5)

ax3 = fig.add_subplot(gs[0, 2])
ax3.text(0.5, 0.5, f"{len(df):,}", ha='center', va='center', fontsize=24, fontweight='bold', color='coral')
ax3.text(0.5, 0.2, 'TRANSACTIONS', ha='center', va='center', fontsize=12, fontweight='bold', color='gray')
ax3.set_xlim(0, 1)
ax3.set_ylim(0, 1)
ax3.axis('off')
ax3.patch.set_facecolor('#fff5ee')
ax3.patch.set_alpha(0.5)

ax4 = fig.add_subplot(gs[0, 3])
ax4.text(0.5, 0.5, f"{df['Quantity'].sum():,}", ha='center', va='center', fontsize=24, fontweight='bold', color='purple')
ax4.text(0.5, 0.2, 'ITEMS SOLD', ha='center', va='center', fontsize=12, fontweight='bold', color='gray')
ax4.set_xlim(0, 1)
ax4.set_ylim(0, 1)
ax4.axis('off')
ax4.patch.set_facecolor('#faf0ff')
ax4.patch.set_alpha(0.5)

# Top Region
ax5 = fig.add_subplot(gs[1, 0])
top_region = df.groupby('Region')['TotalSale'].sum().idxmax()
top_region_val = df.groupby('Region')['TotalSale'].sum().max()
ax5.text(0.5, 0.6, top_region, ha='center', va='center', fontsize=18, fontweight='bold', color='steelblue')
ax5.text(0.5, 0.3, f'₹{top_region_val:,.0f}', ha='center', va='center', fontsize=14, fontweight='bold', color='gray')
ax5.text(0.5, 0.1, 'TOP REGION', ha='center', va='center', fontsize=11, fontweight='bold', color='darkgray')
ax5.set_xlim(0, 1)
ax5.set_ylim(0, 1)
ax5.axis('off')

# Top Category
ax6 = fig.add_subplot(gs[1, 1])
top_cat = df.groupby('Category')['TotalSale'].sum().idxmax()
top_cat_val = df.groupby('Category')['TotalSale'].sum().max()
ax6.text(0.5, 0.6, top_cat, ha='center', va='center', fontsize=18, fontweight='bold', color='green')
ax6.text(0.5, 0.3, f'₹{top_cat_val:,.0f}', ha='center', va='center', fontsize=14, fontweight='bold', color='gray')
ax6.text(0.5, 0.1, 'TOP CATEGORY', ha='center', va='center', fontsize=11, fontweight='bold', color='darkgray')
ax6.set_xlim(0, 1)
ax6.set_ylim(0, 1)
ax6.axis('off')

# Top Product
ax7 = fig.add_subplot(gs[1, 2])
top_prod = df.groupby('Product')['TotalSale'].sum().idxmax()
top_prod_val = df.groupby('Product')['TotalSale'].sum().max()
ax7.text(0.5, 0.6, top_prod, ha='center', va='center', fontsize=16, fontweight='bold', color='coral')
ax7.text(0.5, 0.3, f'₹{top_prod_val:,.0f}', ha='center', va='center', fontsize=14, fontweight='bold', color='gray')
ax7.text(0.5, 0.1, 'TOP PRODUCT', ha='center', va='center', fontsize=11, fontweight='bold', color='darkgray')
ax7.set_xlim(0, 1)
ax7.set_ylim(0, 1)
ax7.axis('off')

# Avg Discount
ax8 = fig.add_subplot(gs[1, 3])
avg_disc = df['Discount'].mean()
ax8.text(0.5, 0.6, f"{avg_disc:.1f}%", ha='center', va='center', fontsize=22, fontweight='bold', color='purple')
ax8.text(0.5, 0.3, 'AVERAGE', ha='center', va='center', fontsize=12, fontweight='bold', color='gray')
ax8.text(0.5, 0.1, 'DISCOUNT', ha='center', va='center', fontsize=11, fontweight='bold', color='darkgray')
ax8.set_xlim(0, 1)
ax8.set_ylim(0, 1)
ax8.axis('off')

# Revenue by Region (Mini Chart)
ax9 = fig.add_subplot(gs[2, :2])
region_data = df.groupby('Region')['TotalSale'].sum().sort_values(ascending=False)
colors_r = sns.color_palette("Set2", len(region_data))
bars = ax9.barh(region_data.index, region_data.values, color=colors_r, edgecolor='black', alpha=0.8)
ax9.set_xlabel('Total Revenue (₹)', fontsize=12, fontweight='bold')
ax9.set_ylabel('Region', fontsize=12, fontweight='bold')
ax9.set_title('Revenue by Region', fontsize=14, fontweight='bold')
ax9.tick_params(axis='both', labelsize=10)
for i, v in enumerate(region_data.values):
    ax9.text(v + 2000, i, f'₹{v:,.0f}', va='center', fontsize=9, fontweight='bold')

# Payment Method Distribution (Mini Chart)
ax10 = fig.add_subplot(gs[2, 2:])
payment_data = df.groupby('PaymentMethod')['OrderID'].count().sort_values(ascending=False)
colors_p = sns.color_palette("muted", len(payment_data))
bars = ax10.bar(payment_data.index, payment_data.values, color=colors_p, edgecolor='black', alpha=0.8)
ax10.set_xlabel('Number of Transactions', fontsize=12, fontweight='bold')
ax10.set_ylabel('Payment Method', fontsize=12, fontweight='bold')
ax10.set_title('Payment Method Usage', fontsize=14, fontweight='bold')
ax10.tick_params(axis='x', rotation=45, labelsize=10)
ax10.tick_params(axis='y', labelsize=10)
for i, v in enumerate(payment_data.values):
    ax10.text(i, v + 1, f'{v}', ha='center', fontsize=10, fontweight='bold')

plt.savefig('visualizations/07_dashboard_summary.png', dpi=300, bbox_inches='tight')
plt.close()
print("✅ Saved: 07_dashboard_summary.png")

# ============================================================
# 8. SAVE DETAILED ANALYSIS REPORTS
# ============================================================
print("\n" + "="*60)
print("📊 GENERATING ANALYSIS REPORTS")
print("="*60)

# 8.1 Category-wise detailed report
category_report = df.groupby('Category').agg({
    'TotalSale': ['sum', 'mean', 'count'],
    'Quantity': 'sum',
    'Profit': 'sum',
    'Discount': 'mean'
}).round(2)
category_report.columns = ['TotalRevenue', 'AvgSaleValue', 'NumTransactions', 'TotalQuantity', 'TotalProfit', 'AvgDiscount']
category_report['ProfitMargin'] = ((category_report['TotalProfit'] / category_report['TotalRevenue']) * 100).round(2)
category_report.to_csv('analysis_results/category_wise_report.csv')
print("✅ Saved: category_wise_report.csv")

# 8.2 Region-wise detailed report
region_report = df.groupby('Region').agg({
    'TotalSale': ['sum', 'mean', 'count'],
    'Quantity': 'sum',
    'Profit': 'sum',
    'Discount': 'mean'
}).round(2)
region_report.columns = ['TotalRevenue', 'AvgSaleValue', 'NumTransactions', 'TotalQuantity', 'TotalProfit', 'AvgDiscount']
region_report['ProfitMargin'] = ((region_report['TotalProfit'] / region_report['TotalRevenue']) * 100).round(2)
region_report.to_csv('analysis_results/region_wise_report.csv')
print("✅ Saved: region_wise_report.csv")

# 8.3 Product-wise detailed report
product_report = df.groupby('Product').agg({
    'TotalSale': 'sum',
    'Quantity': 'sum',
    'OrderID': 'count',
    'Discount': 'mean'
}).round(2)
product_report.columns = ['TotalRevenue', 'TotalQuantity', 'NumSales', 'AvgDiscount']
product_report = product_report.sort_values('TotalRevenue', ascending=False)
product_report.to_csv('analysis_results/product_wise_report.csv')
print("✅ Saved: product_wise_report.csv")

# 8.4 Monthly trend report
monthly_report = df.groupby('MonthName').agg({
    'TotalSale': 'sum',
    'OrderID': 'count',
    'Profit': 'sum'
}).reindex(['January', 'February', 'March', 'April', 'May', 'June', 
            'July', 'August', 'September', 'October', 'November', 'December']).dropna().round(2)
monthly_report.columns = ['TotalRevenue', 'NumTransactions', 'TotalProfit']
monthly_report.to_csv('analysis_results/monthly_trend_report.csv')
print("✅ Saved: monthly_trend_report.csv")

print("\n" + "="*60)
print("✅ ALL VISUALIZATIONS AND REPORTS GENERATED SUCCESSFULLY!")
print("="*60)
print("\n📁 Files created:")
print("   📊 visualizations/ (7 comprehensive charts)")
print("   📄 analysis_results/ (4 detailed reports)")
print("\n🎯 Next Steps:")
print("   1. Review visualizations in the 'visualizations' folder")
print("   2. Import data into Power BI for interactive dashboard")
print("   3. Use analysis reports for business insights")
print("="*60)
