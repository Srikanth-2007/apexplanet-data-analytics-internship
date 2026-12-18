# Cleaning Decisions and Rationale

| Issue | Decision | Reason |
|---|---|---|
| Missing Age (20 rows) | Fill with rounded median (41); retain `Age_Was_Missing` | Median is less sensitive to extreme values than the mean. The flag distinguishes observed from imputed ages. |
| Missing City (13 rows) | Use `Unknown`; retain `City_Was_Missing` | Avoids inventing a city and keeps records available for analysis. |
| Repeated Order_ID (9 rows in duplicate groups) | Keep records and flag | Rows contain different dates/customers/products/amounts. Repetition is an identifier-quality issue, not proof of duplicate transactions. |
| Total_Sales outliers (IQR) | Keep and flag | Statistical outliers may be genuine high-value orders. |
| Sales arithmetic | Validate against Quantity × Unit_Price; retain source values | All rows match within 0.01 tolerance. |
| Dates | Parse to datetime and derive year/month fields | Enables reliable time grouping and sorting. |
| Exact duplicate rows | No deletion needed | No exact duplicate rows were found. |
