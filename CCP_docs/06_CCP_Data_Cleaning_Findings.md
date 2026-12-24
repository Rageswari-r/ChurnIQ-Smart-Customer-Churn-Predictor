# Smart Customer Churn Predictor and AI Retention Copilot

## ----- Data Cleaning – Findings ----- ##

# ----------------------- 1. Dataset Overview ----------------------- #

----> Total records: 7,043
----> Total columns: 21
----> Original dataset: IBM Telco Customer Churn

# ----------------------- 2. Missing Value Handling ----------------------- #

----> Identified 11 blank-space values in the TotalCharges column.
----> Converted blank spaces into missing values (NaN).
----> All 11 records had tenure = 0 and Churn = No.
----> Replaced missing TotalCharges values with 0, based on the zero-tenure assumption.

# ----------------------- 3. Data Type Conversion ----------------------- #

----> Converted TotalCharges from string to float64.
----> Verified the data types of the remaining columns.

# ----------------------- 4. Duplicate Validation ----------------------- #

----> Duplicate records: 0
----> Duplicate customer IDs: 0

# ----------------------- 5. Data Quality and Consistency Checks ----------------------- #

----> Inspected unique values in categorical columns.
----> Checked numerical value ranges.
----> Verified SeniorCitizen contains valid values (0 and 1).
----> Checked for negative values in numerical columns.
----> Checked for unwanted leading and trailing spaces in text columns.

# ----------------------- 6. Final Dataset ----------------------- #

----> Final records: 7,043
----> Final columns: 21
----> Missing values: 0
----> Duplicate records: 0
----> Cleaned dataset saved as Telco-Customer-Churn-Cleaned.csv.
----> Storage location: CCP_Data/02_Processed/

# ----------------------- 7. Conclusion ----------------------- #

     The dataset underwent missing value handling, data type conversion, duplicate validation, and data quality checks. The cleaned dataset was saved for the upcoming Oracle SQL Database Development and Exploratory Data Analysis phases.