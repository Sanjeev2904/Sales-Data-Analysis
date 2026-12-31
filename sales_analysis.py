"""Explore a small retail sales dataset and create summary charts."""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "sales_data.csv"
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

# Load and prepare data
df = pd.read_csv(DATA_FILE)
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
df["Revenue"] = df["Quantity"] * df["Price"]
df["Month"] = df["Date"].dt.to_period("M").astype(str)

print("\n========== SALES DATA ANALYSIS ==========")
print(f"Rows analysed: {len(df)}")
print(f"Total revenue: Rs. {df['Revenue'].sum():,.2f}")
print(f"Total orders: {df['OrderID'].nunique():,}")
print(f"Units sold: {df['Quantity'].sum():,}")

product_sales = df.groupby("Product")["Revenue"].sum().sort_values(ascending=False)
city_sales = df.groupby("City")["Revenue"].sum().sort_values(ascending=False)
monthly_sales = df.groupby("Month")["Revenue"].sum().sort_index()

print("\nRevenue by product:")
print(product_sales.to_string())
print("\nRevenue by city:")
print(city_sales.to_string())
print("\nMonthly revenue:")
print(monthly_sales.to_string())

# Save a detailed output file
df.to_csv(OUTPUT_DIR / "analyzed_sales_data.csv", index=False)

# Create charts
charts = [
    (product_sales.sort_values(), "Revenue by Product", "Product", "Revenue (Rs.)",
     "product_revenue.png", "bar"),
    (city_sales.sort_values(), "Revenue by City", "City", "Revenue (Rs.)",
     "city_revenue.png", "bar"),
    (monthly_sales, "Monthly Revenue Trend", "Month", "Revenue (Rs.)",
     "monthly_revenue.png", "line"),
]

for series, title, xlabel, ylabel, filename, kind in charts:
    if kind == "line":
        ax = series.plot(kind=kind, marker="o", title=title, figsize=(9, 5))
    else:
        ax = series.plot(kind=kind, title=title, figsize=(9, 5))
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    plt.xticks(rotation=25, ha="right")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / filename, dpi=150)
    plt.close()

print(f"\nDone! Charts and analysed data are saved in: {OUTPUT_DIR}")
