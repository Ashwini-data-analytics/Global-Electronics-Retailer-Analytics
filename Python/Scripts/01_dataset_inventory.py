import csv
from pathlib import Path

# Project folder location
PROJECT_DIR = Path(__file__).resolve().parents[2]

# Input and output folders
DATA_DIR = PROJECT_DIR / "Dataset" / "Original"
OUTPUT_DIR = PROJECT_DIR / "10_Outputs" / "CSV"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Original dataset files
files = [
    "Customers.csv",
    "Data_Dictionary.csv",
    "Exchange_Rates.csv",
    "Products.csv",
    "Sales.csv",
    "Stores.csv"
]

audit_results = []

print("\n========== DATASET INVENTORY AUDIT ==========\n")

for filename in files:

    file_path = DATA_DIR / filename

    if not file_path.exists():
        print(f"MISSING FILE: {filename}")
        continue

    with open(
        file_path,
        "r",
        encoding="cp1252",
        newline=""
    ) as file:

        reader = csv.DictReader(file)
        columns = reader.fieldnames or []

        total_rows = 0
        missing_cells = 0
        duplicate_rows = 0
        unique_rows = set()

        for row in reader:
            total_rows += 1

            row_values = tuple(row.get(col) for col in columns)

            if row_values in unique_rows:
                duplicate_rows += 1
            else:
                unique_rows.add(row_values)

            missing_cells += sum(
                1
                for col in columns
                if row.get(col) is None or row.get(col).strip() == ""
            )

    print(f"File: {filename}")
    print(f"Rows: {total_rows}")
    print(f"Columns: {len(columns)}")
    print(f"Column Names: {columns}")
    print(f"Missing Cells: {missing_cells}")
    print(f"Duplicate Rows: {duplicate_rows}")
    print("-" * 55)

    audit_results.append({
        "File_Name": filename,
        "Total_Rows": total_rows,
        "Total_Columns": len(columns),
        "Column_Names": " | ".join(columns),
        "Missing_Cells": missing_cells,
        "Duplicate_Rows": duplicate_rows
    })


# Save audit report
if audit_results:

    output_file = OUTPUT_DIR / "01_Dataset_Inventory_Audit.csv"

    with open(
        output_file,
        "w",
        encoding="utf-8-sig",
        newline=""
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=audit_results[0].keys()
        )

        writer.writeheader()
        writer.writerows(audit_results)

    print("\nAUDIT COMPLETED")
    print(f"Report saved at: {output_file}")

else:
    print("\nNo files were successfully audited.")