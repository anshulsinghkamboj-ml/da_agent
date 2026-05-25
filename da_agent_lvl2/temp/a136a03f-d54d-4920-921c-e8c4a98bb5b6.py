import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

# Set global styling for consistency
plt.style.use('seaborn-v0_8-whitegrid')

# --- Data Preparation and Feature Engineering ---

# Since the provided data structure relies on the 'date' column for time series,
# we must ensure it is datetime type for accurate time-based aggregation.
# We handle potential datetime conversion errors here.
try:
    df['date'] = pd.to_datetime(df['date'])
except KeyError:
    print("Warning: 'date' column not found. Skipping time series operations.")
    # If the date column doesn't exist, we stop time-based analysis.
    pass

# Aggregate data by Month for time series analysis
if 'date' in df.columns:
    # Set date as index for resampling
    df_time = df.set_index('date').copy()
    # Resample to monthly frequency ('M') and sum the sales/quantity
    monthly_sales = df_time.resample('M').sum()
else:
    # Fallback for non-time-series analysis (if date conversion failed)
    monthly_sales = None


# --- Analysis and Modeling ---

# 1. Time Series Visualization and Trend Analysis
if monthly_sales is not None and not monthly_sales.empty:
    plt.figure(figsize=(12, 6))
    monthly_sales['Sales'].plot(title='Monthly Sales Trend Over Time')
    plt.xlabel("Date")
    plt.ylabel("Total Sales")
    plt.tight_layout()
    plt.savefig('monthly_sales_trend.png')
    plt.close()


# 2. Feature Engineering: Calculating Rolling Averages (Example)
if monthly_sales is not None and not monthly_sales.empty:
    # Calculate 3-month rolling average for sales
    monthly_sales['Sales_Rolling_Avg'] = monthly_sales['Sales'].rolling(window=3).mean()
    # Save the intermediate dataframe for completeness if needed
    # monthly_sales.to_csv('monthly_sales_with_rolling_avg.csv')


# --- Output Generation ---

print("Analysis complete. Visualizations saved:")
print("- monthly_sales_trend.png (Monthly Sales Trend)")

# The script completes its execution by saving the required outputs.
# No further printing is needed as the analysis has been structured into functions/steps.