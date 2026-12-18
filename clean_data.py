"""Reproducible cleaning for ApexPlanet Task 1.
Run from the project root: python src/clean_data.py
The original input is never overwritten.
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data" / "original_dataset.xlsx"
OUTPUT_CSV = ROOT / "data" / "cleaned_sales_dataset.csv"
OUTPUT_XLSX = ROOT / "data" / "cleaned_sales_dataset.xlsx"

df = pd.read_excel(INPUT, sheet_name="Sales_Dataset")

# Standardize text whitespace.
text_columns = [
    "Order_ID",
    "Order_Date",
    "Customer_ID",
    "Customer_Name",
    "Gender",
    "City",
    "Product",
    "Category"
]

for column in text_columns:
    df[column] = df[column].astype("string").str.strip()

# Convert dates and record missingness before filling values.
df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")
df["Age_Was_Missing"] = df["Age"].isna()
df["City_Was_Missing"] = df["City"].isna()

# Use a transparent, reproducible strategy for missing fields.
age_fill = int(round(df["Age"].median()))
df["Age"] = df["Age"].fillna(age_fill)
df["City"] = df["City"].fillna("Unknown")

# Flag repeated identifiers; do not assume they are duplicate transactions.
df["Order_ID_Duplicate_Flag"] = df["Order_ID"].duplicated(keep=False)

# Validate the sales formula with a small floating-point tolerance.
calculated_sales = df["Quantity"] * df["Unit_Price"]
df["Sales_Formula_Mismatch_Flag"] = (
    (calculated_sales - df["Total_Sales"]).abs() > 0.01
)

# Flag IQR outliers without deleting them.
q1 = df["Total_Sales"].quantile(0.25)
q3 = df["Total_Sales"].quantile(0.75)
iqr = q3 - q1
lower_bound = q1 - 1.5 * iqr
upper_bound = q3 + 1.5 * iqr
df["Total_Sales_IQR_Outlier_Flag"] = (
    (df["Total_Sales"] < lower_bound) |
    (df["Total_Sales"] > upper_bound)
)

# Add calendar features for later analysis.
df["Order_Year"] = df["Order_Date"].dt.year
df["Order_Month"] = df["Order_Date"].dt.month
df["Order_Month_Name"] = df["Order_Date"].dt.strftime("%B")

df.to_csv(OUTPUT_CSV, index=False)
with pd.ExcelWriter(OUTPUT_XLSX, engine="openpyxl") as writer:
    df.to_excel(writer, index=False, sheet_name="Cleaned_Sales")

print(f"Saved {len(df)} rows to {OUTPUT_CSV}")
print(f"Saved {len(df)} rows to {OUTPUT_XLSX}")
print(f"Age missing values filled with median: {age_fill}")
print("Missing city values labelled Unknown.")
print("Repeated Order_ID rows and IQR outliers were flagged, not deleted.")
print("Remaining missing cells:", int(df.isna().sum().sum()))
