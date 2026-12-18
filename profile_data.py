"""Initial profiling for ApexPlanet Task 1.
Run from the project root: python src/profile_data.py
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
FILE = ROOT / "data" / "original_dataset.xlsx"
SHEET = "Sales_Dataset"

df = pd.read_excel(FILE, sheet_name=SHEET)

print("=== DATASET OVERVIEW ===")
print(f"Rows: {df.shape[0]}")
print(f"Columns: {df.shape[1]}")
print("Column names:", df.columns.tolist())

print("\n=== SAMPLE ===")
print(df.head())

print("\n=== DATA TYPES ===")
print(df.dtypes)

print("\n=== MISSING VALUES ===")
missing = df.isna().sum()
print(missing[missing > 0] if missing.any() else "No missing values")

print("\n=== EXACT DUPLICATE ROWS ===")
print("Count:", df.duplicated().sum())

print("\n=== REPEATED ORDER IDS ===")
print("Rows in repeated-ID groups:", df["Order_ID"].duplicated(keep=False).sum())
print(df.loc[df["Order_ID"].duplicated(keep=False), "Order_ID"].value_counts())

print("\n=== DATE CHECK ===")
dates = pd.to_datetime(df["Order_Date"], errors="coerce")
print("Unparseable dates:", dates.isna().sum())
print("Earliest:", dates.min())
print("Latest:", dates.max())

print("\n=== NUMERIC SUMMARY ===")
print(df[["Age", "Quantity", "Unit_Price", "Total_Sales"]].describe())

print("\n=== SALES VALIDATION ===")
calculated = df["Quantity"] * df["Unit_Price"]
print("Mismatches above 0.01:", ((calculated - df["Total_Sales"]).abs() > 0.01).sum())
