# ApexPlanet Data Analytics Internship – Task 1
## Data Immersion & Wrangling

**Prepared by:** Srikanth M.  
**Programme:** Data Analytics Internship  
**Task:** 1 – Data Immersion & Wrangling

### Objective
To understand the supplied sales dataset, document its fields, assess data quality, apply transparent cleaning decisions, and produce an analysis-ready dataset.

### Project contents
- `data/`: original workbook copy and cleaned CSV/Excel output.
- `src/profile_data.py`: reusable initial profiling script.
- `src/clean_data.py`: reproducible cleaning and transformation script.
- `reports/data_dictionary.csv`: field definitions, data types, and business relevance.
- `reports/data_quality_report.md`: profiling results and findings.
- `reports/cleaning_decisions.md`: reasons for each cleaning decision.
- `requirements.txt`: Python package requirements.

### Tools
Python, Pandas, NumPy, and openpyxl.

### How to run
1. Install Python 3.
2. Open a terminal in the project folder.
3. Install dependencies:
   `pip install -r requirements.txt`
4. Run profiling:
   `python src/profile_data.py`
5. Run cleaning:
   `python src/clean_data.py`

The scripts expect the original workbook at `data/original_dataset.xlsx`.

### Main findings
The source contains 1,000 rows and 12 columns. It has 20 missing Age values and 13 missing City values, no exact duplicate rows, and a repeated Order_ID group that needs source-system verification. Sales arithmetic matched within a 0.01 tolerance. Unusual Total_Sales values were flagged for review rather than removed.

### Important notes
- Missing ages are imputed with the rounded median and marked.
- Missing cities are labelled `Unknown`, not guessed.
- Repeated Order_ID records are retained and flagged because their other transaction details differ.
- IQR outliers are retained and flagged; an outlier is not automatically an error.
- The source does not identify the currency, so no currency symbol is assumed.

### Learning reflection
While completing this task, I practised reading an Excel dataset with Pandas, checking data types and missing values, identifying repeated identifiers, validating calculated sales, documenting data fields, and making cleaning decisions that preserve information. I also learned why unusual values should be investigated before deleting them.

---
This project is based on the dataset and task brief supplied for the internship. The analysis and cleaning decisions are documented in the accompanying reports.
