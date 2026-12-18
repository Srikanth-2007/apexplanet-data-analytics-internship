# Task 1 – Data Immersion & Wrangling: Data Quality Report

## 1. Dataset overview
- Source worksheet: `Sales_Dataset`
- Original records: **1,000**
- Original columns: **12**
- Date range (as parsed): **2025-01-01 to 2026-01-01**
- Exact duplicate rows: **0**
- Distinct Order_ID values: **992**
- Rows belonging to repeated Order_ID groups: **9** (excess repeated occurrences: 8)

## 2. Missing-value assessment
- `Age`: 20 missing values.
- `City`: 13 missing values.
- All other original columns: no missing values.

## 3. Consistency and validation checks
- Order dates that could not be parsed: 0.
- Quantity values less than or equal to zero: 0.
- Unit prices less than or equal to zero: 0.
- Total sales less than or equal to zero: 0.
- `Quantity × Unit_Price` mismatches above 0.01 tolerance: 0.
- Leading/trailing whitespace in source text fields: 0.

## 4. Outlier review
Using the 1.5×IQR rule on `Total_Sales`, the lower bound was -187,917.74 and the upper bound was 438,707.26. There were **19** flagged rows. These values were retained and flagged, not deleted, because a high transaction value is not automatically a data-entry error.

## 5. Cleaning decisions
1. Trimmed leading/trailing whitespace from text fields (no changes were required by the source data).
2. Converted `Order_Date` to a datetime value.
3. Filled missing `Age` values with the rounded median of the available source ages (**41**) and added `Age_Was_Missing` to identify imputed records.
4. Replaced missing `City` values with `Unknown` and added `City_Was_Missing`; no city was guessed.
5. Preserved all repeated `Order_ID` rows and added `Order_ID_Duplicate_Flag`. The nine rows in the repeated-ID group have different transaction details, so deleting them automatically could remove valid transactions. The identifier issue should be checked against the original system.
6. Validated `Total_Sales` against `Quantity × Unit_Price`. No mismatch exceeded the stated tolerance, so recorded sales values were retained.
7. Added `Order_Year`, `Order_Month`, and `Order_Month_Name` for time-based analysis.
8. Added `Total_Sales_IQR_Outlier_Flag` to support later review without deleting unusual transactions.

## 6. Output
- Cleaned records: **1,000** (no rows removed).
- Cleaned columns: **20** (includes quality flags and date features).
- Remaining missing values in cleaned output: **0**.

## 7. Limitations
The source file does not specify the currency for `Unit_Price` or `Total_Sales`; this report therefore does not assign a currency symbol. The repeated `Order_ID` group needs confirmation from the data owner. `Unknown` city and imputed age values should be treated carefully in downstream analysis.
