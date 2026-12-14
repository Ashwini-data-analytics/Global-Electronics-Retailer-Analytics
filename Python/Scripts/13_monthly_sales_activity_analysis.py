import pandas as pd
from pathlib import Path

# Project paths
PROJECT_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_DIR / "Dataset" / "Original"
OUTPUT_DIR = PROJECT_DIR / "10_Outputs" / "CSV"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load Sales data
sales = pd.read_csv(
    DATA_DIR / "Sales.csv",
    encoding="cp1252",
    dtype=str,
    keep_default_na=False
)

# Convert required columns
sales["Parsed_Order_Date"] = pd.to_datetime(
    sales["Order Date"].str.strip(),
    format="%m/%d/%Y",
    errors="coerce"
)

sales["Quantity"] = pd.to_numeric(
    sales["Quantity"].str.strip(),
    errors="coerce"
)

# Check invalid values
print("Invalid Order Dates:",
      sales["Parsed_Order_Date"].isna().sum())

print("Invalid Quantity Values:",
      sales["Quantity"].isna().sum())

# Remove rows that cannot be grouped correctly
valid_sales = sales.dropna(
    subset=["Parsed_Order_Date", "Quantity"]
).copy()

# Create monthly period
valid_sales["Month"] = (
    valid_sales["Parsed_Order_Date"].dt.to_period("M")
)

# Monthly business analysis
monthly_analysis = (
    valid_sales.groupby("Month")
    .agg(
        Total_Orders=("Order Number", "nunique"),
        Sales_Records=("Order Number", "size"),
        Total_Quantity=("Quantity", "sum"),
        Unique_Customers=("CustomerKey", "nunique")
    )
    .reset_index()
)

# Convert Month to readable text
monthly_analysis["Month"] = (
    monthly_analysis["Month"].astype(str)
)

# Save report
output_file = (
    OUTPUT_DIR / "13_Monthly_Sales_Activity_Analysis.csv"
)

monthly_analysis.to_csv(
    output_file,
    index=False,
    encoding="utf-8-sig"
)

# Display results
print("\n========== MONTHLY SALES ACTIVITY ANALYSIS ==========\n")
print(monthly_analysis.to_string(index=False))

print("\nTotal Months Analyzed:", len(monthly_analysis))
print("Report saved:", output_file)

print("Project Directory:", PROJECT_DIR)
print("Output Directory exists:",OUTPUT_DIR.exists())