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

# Convert Quantity into numeric values
sales["Quantity"] = pd.to_numeric(
    sales["Quantity"].str.strip(),
    errors="coerce"
)

#Convert Order date into actual date values
sales["Parsed_Order_Date"]=pd.to_datetime(sales["Order Date"].str.strip(),format="%m/%d/%Y", errors="coerce")
print("Invalid Order Dates:",sales["Parsed_Order_Date"].isna().sum())
# Calculate baseline business KPIs
kpis = [
    {
        "KPI": "Total Sales Records",
        "Value": len(sales),
        "Unit": "Records"
    },
    {
        "KPI": "Total Orders",
        "Value": sales["Order Number"].nunique(),
        "Unit": "Orders"
    },
    {
        "KPI": "Total Line Items",
        "Value": sales["Line Item"].count(),
        "Unit": "Line Item Values"
    },
    {
        "KPI": "Total Quantity Sold",
        "Value": sales["Quantity"].sum(),
        "Unit": "Units"
    },
    {
        "KPI": "Unique Customers",
        "Value": sales["CustomerKey"].nunique(),
        "Unit": "Customers"
    },
    {
        "KPI": "Unique Products Sold",
        "Value": sales["ProductKey"].nunique(),
        "Unit": "Products"
    },
    {
        "KPI": "Stores Involved",
        "Value": sales["StoreKey"].nunique(),
        "Unit": "Stores"
    },
    {
        "KPI": "Currencies Used",
        "Value": sales["Currency Code"].nunique(),
        "Unit": "Currencies"
    },
    {
        "KPI": "First Order Date",
        "Value": sales["Parsed_Order_Date"].min().strftime("%Y-%m-%d"),
        "Unit": "Date"
    },
    {
        "KPI": "Last Order Date",
        "Value": sales["Parsed_Order_Date"].max().strftime("%Y-%m-%d"),
        "Unit": "Date"
    }
]

kpi_df = pd.DataFrame(kpis)

# Save results
output_file = OUTPUT_DIR / "12_Baseline_Business_KPIs.csv"

kpi_df.to_csv(
    output_file,
    index=False,
    encoding="utf-8-sig"
)

# Display results
print("\n========== BASELINE BUSINESS KPIs ==========\n")
print(kpi_df.to_string(index=False))

print("\nReport saved:", output_file)