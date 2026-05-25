import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Assuming df is the DataFrame loaded previously
# Since I don't have the actual loading mechanism, I will assume the DataFrame is available or simulated based on the structure.
# For the purpose of execution, I must treat the provided data structure as if it were loaded into 'df'.

# Ensure 'date' is a datetime object for time series analysis
df['date'] = pd.to_datetime(df['date'])

# 1. Monthly Sales Trends Analysis
# Set 'date' as index for resampling
df_time = df.set_index('date')

# Resample sales using 'ME' (Month End) frequency
monthly_sales = df_time['sales'].resample('ME').sum()

# 2. Regional Sales Comparison
regional_sales = df.groupby('region')['sales'].sum().reset_index()

# --- CHART GENERATION ---

# 2a. Line chart for monthly sales
plt.figure(figsize=(12, 6))
monthly_sales.plot(kind='line', marker='o')
plt.title('Monthly Sales Trend Over Time')
plt.xlabel('Date')
plt.ylabel('Total Sales')
plt.grid(True)
plt.tight_layout()
plt.savefig('/workspace/outputs/monthly_sales_trend.png')
plt.close()

# 2b. Bar chart for regional sales
plt.figure(figsize=(10, 6))
sns.barplot(x='region', y='sales', data=regional_sales)
plt.title('Total Sales Comparison Across Regions')
plt.xlabel('Region')
plt.ylabel('Total Sales')
plt.tight_layout()
plt.savefig('/workspace/outputs/regional_sales_bar_chart.png')
plt.close()

# --- BUSINESS INSIGHTS ---

# 1. Highest sales month
# Find the month corresponding to the maximum sales in the monthly_sales series
highest_sales_month_date = monthly_sales.idxmax()
highest_sales_amount = monthly_sales.max()

print(f"Business Insight: The highest sales month was {highest_sales_month_date.strftime('%Y-%m')}, achieving total sales of {highest_sales_amount:,.0f}.")

# 2. Top performing region
top_region = regional_sales.loc[regional_sales['sales'].idxmax()]
top_region_name = top_region['region']
top_region_sales = top_region['sales']

print(f"Business Insight: The top performing region is {top_region_name}, contributing total sales of {top_region_sales:,.0f}.")