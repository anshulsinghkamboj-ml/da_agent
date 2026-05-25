import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Configure matplotlib to use Agg backend for headless execution
plt.matplotlib.use("Agg")
import matplotlib

# Assume the DataFrame is loaded into 'df'
# Since the data loading step is not provided, we assume 'df' is the active DataFrame.

# --- Data Preprocessing ---
# 1. Convert 'date' column to datetime objects
df['date'] = pd.to_datetime(df['date'])

# 2. Set 'date' as index for easier time-series analysis (optional but helpful)
df_ts = df.set_index('date').sort_index()

# --- Analysis 1: Overall Sales Trend Over Time ---
plt.figure(figsize=(12, 6))
# Resample to Monthly (ME) to show overall trend
monthly_sales = df_ts['sales'].resample('ME').sum()
monthly_profit = df_ts['profit'].resample('ME').sum()

plt.plot(monthly_sales, label='Total Sales', marker='o', linestyle='-')
plt.plot(monthly_profit, label='Total Profit', marker='o', linestyle='--')
plt.title('Monthly Trend of Total Sales and Profit')
plt.xlabel('Date')
plt.ylabel('Total Value')
plt.legend()
plt.grid(True, alpha=0.3)
plt.savefig('/workspace/outputs/monthly_sales_profit_trend.png')
plt.close()

print("--- Sales Performance Analysis Summary ---")
print("The monthly sales and profit trend shows the overall performance trajectory.")

# --- Analysis 2: Top Performing Product by Total Sales ---
product_sales = df.groupby('product')['sales'].sum().sort_values(ascending=False)
top_product = product_sales.index[0]
top_product_sales = product_sales.iloc[0]

print("\n[Product Performance]")
print(f"The top performing product by total sales is {top_product} with sales of {top_product_sales:,}.")

plt.figure(figsize=(10, 6))
sns.barplot(y=product_sales.index, x=product_sales.values, palette="viridis")
plt.title('Total Sales by Product')
plt.xlabel('Total Sales')
plt.ylabel('Product')
plt.tight_layout()
plt.savefig('/workspace/outputs/sales_by_product_bar_chart.png')
plt.close()


# --- Analysis 3: Sales Distribution by Region ---
region_sales = df.groupby('region')['sales'].sum().sort_values(ascending=False)
top_region = region_sales.index[0]
top_region_sales = region_sales.iloc[0]

print("\n[Regional Performance]")
print(f"The highest sales region is {top_region} with total sales of {top_region_sales:,}.")

plt.figure(figsize=(10, 6))
sns.barplot(x=region_sales.index, y=region_sales.values, palette="plasma")
plt.title('Total Sales by Region')
plt.xlabel('Region')
plt.ylabel('Total Sales')
plt.tight_layout()
plt.savefig('/workspace/outputs/sales_by_region_bar_chart.png')
plt.close()


# --- Analysis 4: Sales Heatmap by Product and Region ---
plt.figure(figsize=(12, 8))
# Pivot table of average sales (or sum, depending on desired insight. Sum is better for total performance)
sales_pivot = df.groupby(['product', 'region'])['sales'].sum().unstack(fill_value=0)

# Use heatmap to visualize interaction
sns.heatmap(sales_pivot, annot=True, fmt=",.0f", cmap="YlGnBu", linewidths=.5, cbar_y=True)
plt.title('Sales Performance Heatmap (Product vs Region)')
plt.xlabel('Region')
plt.ylabel('Product')
plt.tight_layout()
plt.savefig('/workspace/outputs/sales_product_region_heatmap.png')
plt.close()

print("\n[Cross-Functional Analysis]")
print("The heatmap provides a detailed view of sales synergy between products and regions.")
print("High values indicate strong performance combinations (e.g., Laptop in North).")
# Note: Specific textual insights on the heatmap require assuming which combination is 'best',
# but the visualization itself serves the purpose of analysis.
# We will rely on the derived print statements above for actionable insights.