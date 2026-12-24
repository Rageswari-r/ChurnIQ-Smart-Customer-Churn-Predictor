# Smart Customer Churn Predictor and AI Retention Copilot

## ----- Data Understanding – Key Findings ----- ##



# ----------------------- 1. Dataset Overview ----------------------- #

----> Dataset Name: IBM Telco Customer Churn Dataset
----> Total Records: 7,043 customers
----> Total Columns: 21
----> Target Variable: Churn
----> Domain: Telecom / Subscription Business



# ----------------------- 2. Initial Data Quality Observations ----------------------- #

----> No actual null values were identified using isnull().
----> 11 blank-space values were identified in the TotalCharges column.
----> No duplicate records were found.
----> No duplicate customer IDs were found.
----> TotalCharges was identified as a string data type instead of a numerical data type.



# ----------------------- 3. Churn Distribution Analysis ----------------------- #

Customers who stayed: 5,174 (73.46%)
Customers who churned: 1,869 (26.54%)

Key Observation: 
     Approximately 26.54% of customers have churned, while 73.46% have stayed with the service provider.
     This indicates that approximately one out of every four customers in the dataset has churned.


# ----------------------- 4. Numerical Variable Analysis ----------------------- #

------------------------------------------> Tenure Analysis
Average Tenure: 32.37 months
Median Tenure: 29 months
Minimum Tenure: 0 months
Maximum Tenure: 72 months
First Quartile (Q1): 9 months
Third Quartile (Q3): 55 months

Key Observation: 
     The middle 50% of customers have a tenure between 9 and 55 months. The median customer tenure is 29 months.
     The boxplot did not identify any potential outliers in the tenure column.


------------------------------------------> Monthly Charges Analysis
Average Monthly Charges: 64.76
Median Monthly Charges: 70.35
Minimum Monthly Charges: 18.25
Maximum Monthly Charges: 118.75

Key Observation:
     The average monthly charge is 64.76, while the median is 70.35.
     The boxplot was used to visually inspect the distribution and identify potential outliers.


------------------------------------------> Total Charges Analysis
Data Type: String
Blank Values: 11
Null Values: 0

Key Observation:
     The TotalCharges column contains 11 blank-space values and is stored as a string datatype.


# ----------------------- 5. Correlation Analysis ----------------------- #

Tenure vs MonthlyCharges Correlation: 0.2479

Key Observation:
     Tenure and MonthlyCharges have a weak positive correlation (0.2479).
     This indicates a slight positive linear relationship between customer tenure and monthly charges.


# ----------------------- 6. Customer Tenure Group Analysis ----------------------- #

Customers were divided into three groups based on their tenure:

- New Customers: 0–12 months
- Medium-Term Customers: 13–36 months
- Long-Term Customers: 37–72 months


**Churn Percentage by Tenure Group:**
-----------------------------------------------------------------------------------------------------
    Tenure Group                          Stayed (%)                       Churned (%)
   New Customers            -              52.56 %             -             47.44%
   Medium-Term Customers    -              74.46 %             -             25.54%
   Long-Term Customers      -              88.07 %             -             11.93%
-----------------------------------------------------------------------------------------------------


Key Observation:
     New customers have the highest churn rate (47.44%), while long-term customers have the lowest churn rate (11.93%).
     This indicates that customers with shorter tenure are more likely to churn compared to customers with longer tenure.


# ----------------------- 7. Final Data Quality Review ----------------------- #

### 7.1 Data Quality Findings

The initial data quality assessment identified the following findings:

- Total Records: 7,043
- Total Columns: 21
- Missing Values: No actual null values were detected.
- Blank Values: 11 blank-space values were identified in the 'TotalCharges' column.
- Duplicate Records: No duplicate records were found.
- Duplicate Customer IDs: No duplicate customer IDs were found.
- Data Type Issue: The 'TotalCharges' column is stored as a string instead of a numerical data type.

### 7.2 Data Cleaning Requirements

The following issues have been identified for the Data Cleaning phase:

1. Handle Blank Values: Investigate and handle the 11 blank-space values in the 'TotalCharges' column.
2. Correct Data Type: Convert the 'TotalCharges' column from string to a suitable numerical data type.
3. Validate Data Quality: Recheck missing values, duplicate records, data types, and overall data consistency after cleaning.

### 7.3 Data Understanding Phase Conclusion

The dataset contains 7,043 customer records and 21 columns. Initial analysis provided insights into customer churn distribution, numerical and categorical variables, customer tenure groups, and relationships between selected numerical variables.

The initial data quality assessment also identified blank values and a data type issue in the 'TotalCharges' column.

These identified issues will be addressed during the Data Cleaning phase before proceeding with further exploratory data analysis and model development.