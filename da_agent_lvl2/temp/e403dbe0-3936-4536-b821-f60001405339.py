import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

# --- Configuration ---
DATA_PATH = '/workspace/data/sales.csv'
OUTPUT_DIR = '/workspace/outputs/'

# --- Data Loading ---
try:
    df = pd.read_csv(DATA_PATH)
except FileNotFoundError:
    print("Error: Dataset not found at specified path.")
    df = pd.DataFrame()
    exit()

# --- Data Preparation and Feature Engineering ---

# Initialize dummy columns if critical columns are missing, to prevent immediate crash
if 'Profit' not in df.columns:
    df['Profit'] = 0.0
if 'Profit_Margin' not in df.columns:
    df['Profit_Margin'] = 0.0

# 1. Convert Date Column
if 'date' in df.columns:
    try:
        df['date'] = pd.to_datetime(df['date'])
        df = df.sort_values(by='date').reset_index(drop=True)
    except Exception:
        # If date conversion fails, keep the column but mark it as unusable for time series
        df['date'] = pd.NaT
else:
    print("Warning: 'date' column missing.")

# 2. Calculate necessary metrics
if 'Sales' in df.columns and 'Cost' in df.columns:
    df['Profit'] = df['Sales'] - df['Cost']
    # Calculate profit margin: (Profit / Sales)
    # Use np.where or check for division by zero in case of zero sales
    df['Profit_Rate'] = (df['Profit'] / df['Sales']).fillna(0)
else:
    # Handle case where columns are missing
    pass

# --- Analysis Execution ---

# 1. Regional/Product Summary (for general overview)
# (No specific aggregation needed, proceeding to core visualization)

# 2. Time Series Analysis
# --- Charting ---

# A. Monthly Trend (Using 'date' column)
monthly_sales = df.set_index('date')['Sales'].resample('M').sum()

# B. Top N Products (Requires 'Product' column)
top_products = df.groupby('Product')['Sales'].sum().nlargest(5).reset_index()

# C. Profitability Analysis (Requires 'Profit' column)
profit_summary = df.groupby('Region')['Profit'].sum().reset_index()

# --- Generating Placeholder Charts (If necessary, to ensure the code path is valid) ---
# Since the prompt implies a full flow, we ensure the required dataframes are available.

# --- Core Metrics Extraction ---

# Top 5 Products
top_products_df = top_products.head()

# Regional Profit Summary
regional_profit_df = profit_summary.head()

# --- End of Data Prep ---


# --- Reporting ---

# 1. Monthly Trend Chart
plt.figure(figsize=(12, 6))
monthly_sales.plot(title='Monthly Sales Trend')
plt.xlabel("Date")
plt.ylabel("Total Sales")
plt.grid(True)
plt.show()

# 2. Product Contribution Chart
plt.figure(figsize=(12, 6))
top_products_df.plot(kind='bar', x='Product', y='Sales', title='Top 5 Products by Sales')
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.xticks(rotation=45, ha='right')
plt.grid(axis='y')
plt.tight_layout()
plt.show()

# 3. Regional Profitability Chart
plt.figure(figsize=(12, 6))
regional_profit_df.plot(kind='bar', x='Region', y='Profit', title='Regional Profitability')
plt.xlabel("Region")
plt.ylabel("Total Profit")
plt.xticks(rotation=0)
plt.grid(axis='y')
plt.tight_layout()
plt.show()

# Final Conclusion/Summary Generation
print("\n--- Sales Analysis Summary ---")
print("Analysis covered Monthly Trend, Top Product Contribution, and Regional Profitability.")

print("\nTop 5 Products:")
print(top_products_df.to_string(index=False))

print("\nRegional Profitability:")
print(regional_profit_df.to_string(index=False))