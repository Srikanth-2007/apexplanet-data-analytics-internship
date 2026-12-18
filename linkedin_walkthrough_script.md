# LinkedIn Walkthrough – Task 1 (3–5 minutes)

Hello everyone. I am Srikanth, and this is my Task 1 submission for the ApexPlanet Data Analytics Internship. The task is titled Data Immersion and Wrangling.

I worked with the provided sales dataset using Python and Pandas. The original worksheet contains 1,000 records and 12 columns, including order details, customer information, product categories, quantity, unit price, and total sales.

First, I explored the dataset by checking its rows, columns, data types, sample records, and summary statistics. I then checked missing values, exact duplicate rows, repeated order identifiers, date validity, and whether total sales matched quantity multiplied by unit price.

The main missing values were 20 in the Age column and 13 in the City column. I filled missing ages using the rounded median, which is 41, and added a flag so those imputed records can still be identified. For missing cities, I used the label Unknown instead of guessing a city, and added a separate flag.

I found no exact duplicate rows. However, the Order_ID value ORD100050 appears in multiple different transaction records. Since the other details differ, I did not delete these rows automatically. I retained them and added a duplicate-identifier flag for further verification.

I also checked the Total_Sales calculation. The values matched Quantity multiplied by Unit_Price within a tolerance of 0.01. Some sales values were flagged by the IQR method as potential outliers. I kept them because an unusual value is not necessarily an error.

Finally, I created year and month columns from the order date and exported the cleaned dataset in CSV and Excel formats. I also prepared a data dictionary, a data quality report, and a cleaning decisions document.

Through this task, I learned how to inspect a dataset, identify data-quality issues, make careful cleaning decisions, and prepare data for further analysis. Thank you.
