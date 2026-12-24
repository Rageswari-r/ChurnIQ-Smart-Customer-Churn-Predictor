------------------ PROJECT: CUSTOMER CHURN PREDICTION ------------------

-- // PHASE 5: ORACLE SQL DATABASE  //

-- SECTION 1: DATABASE CONNECTION VERIFICATION

-- Step 1.1: Verify Current User
SELECT USER FROM DUAL;

-- Step 1.2: Check Current Database
SELECT SYS_CONTEXT('USERENV', 'DB_NAME') AS DATABASE_NAME
FROM DUAL;

-- Step 1.3: Check Current Service
SELECT SYS_CONTEXT('USERENV', 'SERVICE_NAME') AS SERVICE_NAME
FROM DUAL;

--------------------------------------------------------------------------------

-- SECTION 2: CREATE CUSTOMER CHURN TABLE

-- Step 2.1: Customer Churn Table Creation
CREATE TABLE CUSTOMER_CHURN
(
    CUSTOMERID       VARCHAR2(20),
    GENDER           VARCHAR2(10),
    SENIORCITIZEN    NUMBER(1),
    PARTNER          VARCHAR2(5),
    DEPENDENTS       VARCHAR2(5),
    TENURE           NUMBER(3),
    PHONESERVICE     VARCHAR2(5),
    MULTIPLELINES    VARCHAR2(20),
    INTERNETSERVICE  VARCHAR2(20),
    ONLINESECURITY   VARCHAR2(20),
    ONLINEBACKUP     VARCHAR2(20),
    DEVICEPROTECTION VARCHAR2(20),
    TECHSUPPORT      VARCHAR2(20),
    STREAMINGTV      VARCHAR2(20),
    STREAMINGMOVIES  VARCHAR2(20),
    CONTRACT         VARCHAR2(20),
    PAPERLESSBILLING VARCHAR2(5),
    PAYMENTMETHOD    VARCHAR2(30),
    MONTHLYCHARGES   NUMBER(10,2),
    TOTALCHARGES     NUMBER(10,2),
    CHURN            VARCHAR2(5)
);


--------------------------------------------------------------------------------

-- Section 3: Import Cleaned Dataset into Oracle Table

--------------------------------------------------------------------------------

-- Section 4: Verify Imported Data

-- Check Total Number of Records
SELECT COUNT(*) AS TOTAL_RECORDS FROM CUSTOMER_CHURN;

-- Verify Column Structure
SELECT COLUMN_ID, COLUMN_NAME, DATA_TYPE, DATA_LENGTH
FROM USER_TAB_COLUMNS
WHERE TABLE_NAME = 'CUSTOMER_CHURN'
ORDER BY COLUMN_ID;

--------------------------------------------------------------------------------

-- Section 5: Data Validation

-- Step 5.1 - Customer Churn Distribution
SELECT CHURN, COUNT(*) AS CUSTOMER_COUNT
FROM CUSTOMER_CHURN
GROUP BY CHURN
ORDER BY CHURN;

-- Step 5.2 – Check Duplicate Customer IDs
SELECT CUSTOMERID, COUNT(*) AS ID_COUNT
FROM CUSTOMER_CHURN
GROUP BY CUSTOMERID
HAVING COUNT(*)>1;

-- Step 5.3 – Check NULL Values in All 21 Columns
SELECT
    COUNT(*) AS TOTAL_RECORDS,
    COUNT(*) - COUNT(CUSTOMERID) AS NULL_CUSTOMERID,
    COUNT(*) - COUNT(GENDER) AS NULL_GENDER,
    COUNT(*) - COUNT(SENIORCITIZEN) AS NULL_SENIORCITIZEN,
    COUNT(*) - COUNT(PARTNER) AS NULL_PARTNER,
    COUNT(*) - COUNT(DEPENDENTS) AS NULL_DEPENDENTS,
    COUNT(*) - COUNT(TENURE) AS NULL_TENURE,
    COUNT(*) - COUNT(PHONESERVICE) AS NULL_PHONESERVICE,
    COUNT(*) - COUNT(MULTIPLELINES) AS NULL_MULTIPLELINES,
    COUNT(*) - COUNT(INTERNETSERVICE) AS NULL_INTERNETSERVICE,
    COUNT(*) - COUNT(ONLINESECURITY) AS NULL_ONLINESECURITY,
    COUNT(*) - COUNT(ONLINEBACKUP) AS NULL_ONLINEBACKUP,
    COUNT(*) - COUNT(DEVICEPROTECTION) AS NULL_DEVICEPROTECTION,
    COUNT(*) - COUNT(TECHSUPPORT) AS NULL_TECHSUPPORT,
    COUNT(*) - COUNT(STREAMINGTV) AS NULL_STREAMINGTV,
    COUNT(*) - COUNT(STREAMINGMOVIES) AS NULL_STREAMINGMOVIES,
    COUNT(*) - COUNT(CONTRACT) AS NULL_CONTRACT,
    COUNT(*) - COUNT(PAPERLESSBILLING) AS NULL_PAPERLESSBILLING,
    COUNT(*) - COUNT(PAYMENTMETHOD) AS NULL_PAYMENTMETHOD,
    COUNT(*) - COUNT(MONTHLYCHARGES) AS NULL_MONTHLYCHARGES,
    COUNT(*) - COUNT(TOTALCHARGES) AS NULL_TOTALCHARGES,
    COUNT(*) - COUNT(CHURN) AS NULL_CHURN
FROM CUSTOMER_CHURN;

-- Step 5.4 - Check NULL and ZERO Values in TOTALCHARGES
SELECT
    COUNT(*) AS TOTAL_RECORDS,
    COUNT(*) - COUNT(TOTALCHARGES) AS NULL_TOTALCHARGES,
    SUM(CASE
            WHEN TOTALCHARGES = 0 THEN 1
            ELSE 0
            END) AS ZERO_TOTALCHARGES
    FROM CUSTOMER_CHURN;
    
-- Step 5.5 - Validate TENURE Values
SELECT 
      MIN(TENURE) AS MIN_TENURE,
      MAX(TENURE) AS MAX_TENURE,
      AVG(TENURE) AS AVG_TENURE,
      SUM(CASE
              WHEN TENURE < 0 THEN 1
              ELSE 0
          END) AS NEGATIVE_TENURE_COUNT
FROM CUSTOMER_CHURN;

-- Step 5.6 - Validate MONTHLYCHARGES Values
SELECT
    MIN(MONTHLYCHARGES) AS MIN_MONTHLY_CHARGES,
    MAX(MONTHLYCHARGES) AS MAX_MONTHLY_CHARGES,
    AVG(MONTHLYCHARGES) AS AVG_MONTHLY_CHARGES,
    SUM(CASE
            WHEN MONTHLYCHARGES < 0 THEN 1
            ELSE 0
        END) AS NEGATIVE_CHARGES_COUNT
FROM CUSTOMER_CHURN;

-- Step 5.7 - Validate TOTALCHARGES Values
SELECT
    MIN(TOTALCHARGES) AS MIN_TOTAL_CHARGES,
    MAX(TOTALCHARGES) AS MAX_TOTAL_CHARGES,
    AVG(TOTALCHARGES) AS AVG_TOTAL_CHARGES,
    SUM(CASE
            WHEN TOTALCHARGES < 0 THEN 1
            ELSE 0
        END) AS NEGATIVE_CHARGES_COUNT
FROM CUSTOMER_CHURN;

-- 5.8 - Validate Categorical Column Values
-- GENDER
SELECT GENDER, COUNT(*) AS CUSTOMER_COUNT
FROM CUSTOMER_CHURN
GROUP BY GENDER
ORDER BY GENDER;

-- PARTNER
SELECT PARTNER, COUNT(*) AS CUSTOMER_COUNT
FROM CUSTOMER_CHURN
GROUP BY PARTNER
ORDER BY PARTNER;

-- DEPENDENTS
SELECT DEPENDENTS, COUNT(*) AS CUSTOMER_COUNT
FROM CUSTOMER_CHURN
GROUP BY DEPENDENTS
ORDER BY DEPENDENTS;

-- PHONESERVICE
SELECT PHONESERVICE, COUNT(*) AS CUSTOMER_COUNT
FROM CUSTOMER_CHURN
GROUP BY PHONESERVICE
ORDER BY PHONESERVICE;

-- MULTIPLELINES
SELECT MULTIPLELINES, COUNT(*) AS CUSTOMER_COUNT
FROM CUSTOMER_CHURN
GROUP BY MULTIPLELINES
ORDER BY MULTIPLELINES;

-- INTERNETSERVICE
SELECT INTERNETSERVICE, COUNT(*) AS CUSTOMER_COUNT
FROM CUSTOMER_CHURN
GROUP BY INTERNETSERVICE
ORDER BY INTERNETSERVICE;

-- ONLINESECURITY
SELECT ONLINESECURITY, COUNT(*) AS CUSTOMER_COUNT
FROM CUSTOMER_CHURN
GROUP BY ONLINESECURITY
ORDER BY ONLINESECURITY;

-- ONLINEBACKUP
SELECT ONLINEBACKUP, COUNT(*) AS CUSTOMER_COUNT
FROM CUSTOMER_CHURN
GROUP BY ONLINEBACKUP
ORDER BY ONLINEBACKUP;

-- DEVICEPROTECTION
SELECT DEVICEPROTECTION, COUNT(*) AS CUSTOMER_COUNT
FROM CUSTOMER_CHURN
GROUP BY DEVICEPROTECTION
ORDER BY DEVICEPROTECTION;

-- TECHSUPPORT
SELECT TECHSUPPORT, COUNT(*) AS CUSTOMER_COUNT
FROM CUSTOMER_CHURN
GROUP BY TECHSUPPORT
ORDER BY TECHSUPPORT;

-- STREAMINGTV
SELECT STREAMINGTV, COUNT(*) AS CUSTOMER_COUNT
FROM CUSTOMER_CHURN
GROUP BY STREAMINGTV
ORDER BY STREAMINGTV;

-- STREAMINGMOVIES
SELECT STREAMINGMOVIES,COUNT(*) AS CUSTOMER_COUNT
FROM CUSTOMER_CHURN
GROUP BY STREAMINGMOVIES
ORDER BY STREAMINGMOVIES;

-- CONTRACT
SELECT CONTRACT,COUNT(*) AS CUSTOMER_COUNT
FROM CUSTOMER_CHURN
GROUP BY CONTRACT
ORDER BY CONTRACT;

-- PAPERLESSBILLING
SELECT PAPERLESSBILLING,COUNT(*) AS CUSTOMER_COUNT
FROM CUSTOMER_CHURN
GROUP BY PAPERLESSBILLING
ORDER BY PAPERLESSBILLING;

-- PAYMENTMETHOD
SELECT PAYMENTMETHOD,COUNT(*) AS CUSTOMER_COUNT
FROM CUSTOMER_CHURN
GROUP BY PAYMENTMETHOD
ORDER BY PAYMENTMETHOD;

-- SENIORCITIZEN
SELECT SENIORCITIZEN,COUNT(*) AS CUSTOMER_COUNT
FROM CUSTOMER_CHURN
GROUP BY SENIORCITIZEN
ORDER BY SENIORCITIZEN;

-- Step 5.9 - Validate Numeric Column Ranges
SELECT
    SUM(CASE WHEN TENURE < 0 OR TENURE > 72
             THEN 1 ELSE 0 END) AS INVALID_TENURE,
    SUM(CASE WHEN MONTHLYCHARGES < 0
             THEN 1 ELSE 0 END) AS INVALID_MONTHLYCHARGES,
    SUM(CASE WHEN TOTALCHARGES < 0
             THEN 1 ELSE 0 END) AS INVALID_TOTALCHARGES,
    SUM(CASE WHEN SENIORCITIZEN NOT IN (0, 1)
             THEN 1 ELSE 0 END) AS INVALID_SENIORCITIZEN
FROM CUSTOMER_CHURN;

-- Step 5.10 - Validate CUSTOMERID Uniqueness
SELECT COUNT(*) AS TOTAL_RECORDS,
COUNT(DISTINCT CUSTOMERID) AS UNIQUE_CUSTOMERS
FROM CUSTOMER_CHURN;

-- Step 5.11 - Verify Data Consistency Between TENURE and TOTALCHARGES
SELECT CUSTOMERID, TENURE, MONTHLYCHARGES, TOTALCHARGES, CHURN 
FROM CUSTOMER_CHURN
WHERE TENURE = 0
ORDER BY CUSTOMERID;

-- 5.12 - Final Table Record Count Verification
SELECT COUNT(*) AS FINAL_RECORD_COUNT FROM CUSTOMER_CHURN;

--------------------------------------------------------------------------------

-- Section 6: Basic SQL Queries

-- Step 6.1 – Retrieve Specific Columns
-- Display only Customer ID, Tenure and Churn status
SELECT CUSTOMERID, TENURE, MONTHLYCHARGES, CHURN FROM CUSTOMER_CHURN;

-- Step 6.2 – Retrieve Unique Values Using DISTINCT
-- Retrieve the unique contract types from the dataset
SELECT DISTINCT CONTRACT FROM CUSTOMER_CHURN
ORDER BY CONTRACT;

-- Step 6.3 – Use Column Aliases
-- Display readable column headings instead technical column names
SELECT
    CUSTOMERID AS CUSTOMER_ID,
    TENURE AS CUSTOMER_TENURE,
    MONTHLYCHARGES AS MONTHLY_CHARGES,
    CHURN AS CHURN_STATUS
FROM CUSTOMER_CHURN;

-- Step 6.4 – Perform Arithmetic Operations
-- To convert customer's MONTHLYCHARGES into ANNUALCHARGES
SELECT CUSTOMERID, MONTHLYCHARGES, MONTHLYCHARGES * 12 AS ANNUAL_CHARGES
FROM CUSTOMER_CHURN;

-- Step 6.5 – Use String Functions
-- Display the customer details in uppercase, lowercase and required text portions
SELECT
    CUSTOMERID,
    UPPER(GENDER) AS UPPER_GENDER,
    LOWER(CONTRACT) AS LOWER_CONTRACT,
    LENGTH(CUSTOMERID) AS ID_LENGTH
FROM CUSTOMER_CHURN;

-- Step 6.6 – Use Numeric Functions
-- Round the Monthly charges
SELECT
    CUSTOMERID,
    MONTHLYCHARGES,
    ROUND(MONTHLYCHARGES) AS ROUNDED_CHARGES,
    TRUNC(MONTHLYCHARGES) AS TRUNCATED_CHARGES,
    ABS(MONTHLYCHARGES) AS ABSOLUTE_CHARGES
FROM CUSTOMER_CHURN;

--------------------------------------------------------------------------------

-- Section 7 – Filtering and Sorting

-- Step 7.1 – Filter Records Using WHERE
-- Identify churned customers
SELECT CUSTOMERID, TENURE, CHURN
FROM CUSTOMER_CHURN
WHERE CHURN = 'Yes';

-- Step 7.2 – Filter Using AND Operator
-- Identify the churned customers had the duration within 12 months
SELECT CUSTOMERID, TENURE, MONTHLYCHARGES, CHURN
FROM CUSTOMER_CHURN
WHERE CHURN = 'Yes'
AND TENURE <= 12;

-- Step 7.3 – Filter Using OR Operator
-- Which customers are using both DSL or FIber optic?
SELECT CUSTOMERID, CONTRACT, CHURN
FROM CUSTOMER_CHURN
WHERE CONTRACT = 'Month-to-month'
OR CONTRACT = 'One year';

-- Step 7.4 – Filter Using IN Operator
-- Retrieve both Month-to-Month and One year contract customers
SELECT CUSTOMERID, CONTRACT, CHURN
FROM CUSTOMER_CHURN
WHERE CONTRACT IN ('Month-to-month', 'One year');

-- Step 7.5 – Filter Using BETWEEN Operator
-- Retrieve the customers who have tenure between 12 and 36
SELECT CUSTOMERID, TENURE, MONTHLYCHARGES
FROM CUSTOMER_CHURN
WHERE TENURE BETWEEN 12 AND 36;

-- Step 7.6 – Search Using LIKE Operator
-- Identify the Customer ID who has the specific pattern
SELECT CUSTOMERID, CHURN FROM CUSTOMER_CHURN
WHERE CUSTOMERID LIKE '274%';
-- % denotes zero or more characters

-- Step 7.7 – Check NULL Values Using IS NULL
-- Retrieve the records of missing Total Charges
SELECT CUSTOMERID, TOTALCHARGES
FROM CUSTOMER_CHURN
WHERE TOTALCHARGES IS NULL;

-- Step 7.8 – Exclude Values Using NOT
-- Which customers are not using the Month-to-Month contract?
SELECT CUSTOMERID, PAYMENTMETHOD, CHURN
FROM CUSTOMER_CHURN
WHERE PAYMENTMETHOD NOT IN ('Mailed check');
-- Alternate Method without using NOT instead using != (not equal)
SELECT CUSTOMERID, PAYMENTMETHOD, CHURN
FROM CUSTOMER_CHURN
WHERE PAYMENTMETHOD != 'Mailed check';

-- Step 7.9 – Sort Using Multiple Columns
-- Sort the customers based on their churn status and Monthly Charges
SELECT CUSTOMERID, CHURN, MONTHLYCHARGES
FROM CUSTOMER_CHURN
ORDER BY CHURN ASC, MONTHLYCHARGES DESC;

-- Step 7.10 – Retrieve Top 10 Records
-- Identifying the top 10 customers who are paying the highest monthly charges
-- from the churned customers list
SELECT CUSTOMERID, TENURE, MONTHLYCHARGES, CHURN FROM CUSTOMER_CHURN
WHERE CHURN = 'Yes'
AND TENURE BETWEEN 0 AND 12
ORDER BY MONTHLYCHARGES DESC
FETCH FIRST 10 ROWS ONLY;

--------------------------------------------------------------------------------

-- SECTION 8: AGGREGATE FUNCTIONS AND GROUP BY

-- Step 8.1 – Group by Multiple Columns
-- To analyze the combination of Contract type and Churn status
SELECT CONTRACT, CHURN, COUNT(*) AS CUSTOMER_COUNT
FROM CUSTOMER_CHURN
GROUP BY CONTRACT, CHURN
ORDER BY CONTRACT, CHURN;

-- Step 8.2 – Filter Groups Using HAVING
-- Which contract category has more than 2000 customers?
SELECT CONTRACT, COUNT(*) AS CUSTOMER_COUNT
FROM CUSTOMER_CHURN
GROUP BY CONTRACT
HAVING COUNT(*) > 2000;

-- Step 8.3 – COUNT DISTINCT
-- How many different payment methods are there?
SELECT 
      COUNT(DISTINCT PAYMENTMETHOD) AS UNIQUE_PAYMENT_METHODS
FROM CUSTOMER_CHURN;

-- Step 8.4 – Conditional Aggregation
-- Find the total customers, churned customers, retained customers in contract wise?
SELECT CONTRACT, COUNT(*) AS TOTAL_CUSTOMERS, 
SUM(CASE WHEN CHURN = 'Yes' THEN 1 ELSE 0 END) AS CHURNED_CUSTOMERS,
SUM(CASE WHEN CHURN = 'No' THEN 1 ELSE 0 END) AS RETAINED_CUSTOMERS
FROM CUSTOMER_CHURN
GROUP BY CONTRACT
ORDER BY CONTRACT;

-- Step 8.5 – Percentage Calculation
-- Find the overall customer churn rate
SELECT COUNT(*) AS TOTAL_CUSTOMERS,
SUM (CASE WHEN CHURN = 'Yes' THEN 1 ELSE 0 END) AS CHURNED_CUSTOMERS,
ROUND(SUM (CASE WHEN CHURN = 'Yes' THEN 1 ELSE 0 END) * 100 / COUNT(*), 2) 
AS CHURN_RATE_PERCENTAGE
FROM CUSTOMER_CHURN;

-- Step 8.6 – GROUP BY with Multiple Aggregates
-- To find the Average Monthly Charges and Churn Count 
-- based on the Internet Service Type
SELECT INTERNETSERVICE, COUNT(*) AS TOTAL_CUSTOMERS,
ROUND(AVG(MONTHLYCHARGES), 2) AS AVG_MONTHLY_CHARGES,
SUM(CASE WHEN CHURN = 'Yes' THEN 1 ELSE 0 END) AS CHURNED_CUSTOMERS
FROM CUSTOMER_CHURN
GROUP BY INTERNETSERVICE
ORDER BY AVG_MONTHLY_CHARGES DESC;


--------------------------------------------------------------------------------

-- SECTION 9: CASE STATEMENTS

-- Step 9.1 – Simple CASE Statement
-- Convert SeniorCitizen values 0 and 1 into readable values
SELECT CUSTOMERID, SENIORCITIZEN, 
CASE SENIORCITIZEN
    WHEN 0 THEN 'Non-Senior Citizen'
    WHEN 1 THEN 'Senior Citizen'
    ELSE 'Unknown'
END AS SENIOR_CITIZEN_STATUS
FROM CUSTOMER_CHURN;

-- Step 9.2 – Searched CASE Statement
-- Classify the customers based on their tenures
SELECT CUSTOMERID, TENURE, 
CASE WHEN TENURE <= 12 THEN 'New Customer'
     WHEN TENURE <= 36 THEN 'Medium-Term Customer'
     ELSE 'Long-Term Customer'
     END AS TENURE_CATEGORY
FROM CUSTOMER_CHURN;

-- Step 9.3 – Multiple Conditions in CASE
-- Identify the customers based on their churn status and high charges
SELECT CUSTOMERID, MONTHLYCHARGES, CHURN, 
    CASE 
         WHEN CHURN = 'Yes' AND MONTHLYCHARGES >= 80 
              THEN 'High Charged Churned Customer'
         WHEN CHURN = 'Yes'
              THEN 'Other Churned Customer'
         ELSE 'Retained Customer'
    END AS CUSTOMER_SEGMENT
FROM CUSTOMER_CHURN;

-- Step 9.4 – CASE with GROUP BY
-- Churn Distribution Across Tenure Categories
SELECT
    CASE
        WHEN TENURE <= 12 THEN 'New Customer'
        WHEN TENURE <= 36 THEN 'Medium-Term Customer'
        ELSE 'Long-Term Customer'
    END AS TENURE_CATEGORY,
    COUNT(*) AS TOTAL_CUSTOMERS,
    SUM(CASE WHEN CHURN = 'Yes' THEN 1 ELSE 0 END)
        AS CHURNED_CUSTOMERS
FROM CUSTOMER_CHURN
GROUP BY
    CASE
        WHEN TENURE <= 12 THEN 'New Customer'
        WHEN TENURE <= 36 THEN 'Medium-Term Customer'
        ELSE 'Long-Term Customer'
    END
ORDER BY TENURE_CATEGORY;


--------------------------------------------------------------------------------


-- SECTION 10: SUBQUERIES, CTE AND ANALYTICAL FUNCTIONS

-- A - Subqueries
-- Step 10.1 – Single Row Subquery
-- Find the customers who pay more than the overall average monthly charges
SELECT CUSTOMERID, MONTHLYCHARGES FROM CUSTOMER_CHURN
WHERE MONTHLYCHARGES > (
                SELECT AVG(MONTHLYCHARGES)
                FROM CUSTOMER_CHURN);
                
-- Step 10.2 – Multiple Row Subquery
SELECT CUSTOMERID, CONTRACT, CHURN FROM CUSTOMER_CHURN
WHERE CONTRACT IN (
    SELECT DISTINCT CONTRACT
    FROM CUSTOMER_CHURN
    WHERE CHURN = 'Yes'
);

-- Step 10.3 - Correlated Subquery
SELECT C.CUSTOMERID, C.CONTRACT, C.MONTHLYCHARGES FROM CUSTOMER_CHURN C
WHERE C.MONTHLYCHARGES > (
    SELECT AVG(S.MONTHLYCHARGES)
    FROM CUSTOMER_CHURN S
    WHERE S.CONTRACT = C.CONTRACT
);

-- Step 10.4 – EXISTS Operator
-- Identify the contract type is having at least one churned customer
SELECT DISTINCT
    C.CONTRACT
FROM CUSTOMER_CHURN C
WHERE EXISTS (
    SELECT 1
    FROM CUSTOMER_CHURN S
    WHERE S.CONTRACT = C.CONTRACT
      AND S.CHURN = 'Yes'
);
    
    
-- B. Common Table Expressions (CTE)

-- Step 10.5 – Basic CTE
-- Use CTE to calculate the average charges of churned customers
WITH CHURN_SUMMARY AS
(
    SELECT
        CHURN,
        COUNT(*) AS CUSTOMER_COUNT,
        AVG(MONTHLYCHARGES) AS AVG_MONTHLY_CHARGES
    FROM CUSTOMER_CHURN
    GROUP BY CHURN
)
SELECT
    CHURN,
    CUSTOMER_COUNT,
    ROUND(AVG_MONTHLY_CHARGES, 2) AS AVG_MONTHLY_CHARGES
FROM CHURN_SUMMARY;

-- Step 10.6 – Multiple CTEs
-- Calculate contract-wise customer count and churn count as separate summaries and combine them
WITH CUSTOMER_SUMMARY AS
(
    SELECT
        CONTRACT,
        COUNT(*) AS TOTAL_CUSTOMERS
    FROM CUSTOMER_CHURN
    GROUP BY CONTRACT
),
CHURN_SUMMARY AS
(
    SELECT
        CONTRACT,
        COUNT(*) AS CHURNED_CUSTOMERS
    FROM CUSTOMER_CHURN
    WHERE CHURN = 'Yes'
    GROUP BY CONTRACT
)
SELECT
    C.CONTRACT,
    C.TOTAL_CUSTOMERS,
    NVL(S.CHURNED_CUSTOMERS, 0) AS CHURNED_CUSTOMERS
FROM CUSTOMER_SUMMARY C
LEFT JOIN CHURN_SUMMARY S
    ON C.CONTRACT = S.CONTRACT;

-- C. Analytical / Window Functions

-- Step 10.7 – ROW_NUMBER()
-- Assign a rank to the customers paying the highest monthly charges 
-- in each contract category
SELECT
    CUSTOMERID,
    CONTRACT,
    MONTHLYCHARGES,
    ROW_NUMBER() OVER (
        PARTITION BY CONTRACT
        ORDER BY MONTHLYCHARGES DESC
    ) AS ROW_NUM
FROM CUSTOMER_CHURN;

-- Step 10.8 – RANK()
-- Assign ranking for the customers based on monthly charges
SELECT
    CUSTOMERID,
    MONTHLYCHARGES,
    RANK() OVER (
        ORDER BY MONTHLYCHARGES DESC
    ) AS CHARGE_RANK
FROM CUSTOMER_CHURN;

-- Step 10.9 – AVG() OVER()
-- Compare each customer's monthly charges with overall average of monthly charges
SELECT
    CUSTOMERID,
    MONTHLYCHARGES,
    ROUND(
        AVG(MONTHLYCHARGES) OVER (), 2
    ) AS OVERALL_AVERAGE
FROM CUSTOMER_CHURN;


--------------------------------------------------------------------------------


-- SECTION 11: VIEWS

-- Step 12.1 – Create a View
-- Save reusable view of the basic details of the churned customers
CREATE OR REPLACE VIEW VW_CHURNED_CUSTOMERS AS
SELECT
    CUSTOMERID,
    TENURE,
    CONTRACT,
    MONTHLYCHARGES,
    CHURN
FROM CUSTOMER_CHURN
WHERE CHURN = 'Yes';

-- Step 12.2 – Query a View
SELECT * FROM VW_CHURNED_CUSTOMERS;

-- Step 12.3 – Create Aggregate View
-- Save reusable view of contract wise churn summary
CREATE OR REPLACE VIEW VW_CONTRACT_CHURN_SUMMARY AS
SELECT
    CONTRACT,
    COUNT(*) AS TOTAL_CUSTOMERS,
    SUM(CASE WHEN CHURN = 'Yes' THEN 1 ELSE 0 END)
        AS CHURNED_CUSTOMERS
FROM CUSTOMER_CHURN
GROUP BY CONTRACT;

-- Step 12.4 – Query Aggregate View
SELECT * FROM VW_CONTRACT_CHURN_SUMMARY;

-- Step 12.5 – Replace a View
-- Updating existing view definition
CREATE OR REPLACE VIEW VW_CHURNED_CUSTOMERS AS
SELECT CUSTOMERID,TENURE, CONTRACT, PAYMENTMETHOD, MONTHLYCHARGES, CHURN
FROM CUSTOMER_CHURN
WHERE CHURN = 'Yes';

-- Step 12.6 – Drop a View
DROP VIEW VW_CONTRACT_CHURN_SUMMARY;


--------------------------------------------------------------------------------


-- SECTION 13: FINAL SQL ANALYSIS

-- Step 13.1 – Overall Customer Churn Analysis
-- Find the total customers, churned customers, retained customers and churn rate
SELECT
    COUNT(*) AS TOTAL_CUSTOMERS,
    SUM(CASE WHEN CHURN = 'Yes' THEN 1 ELSE 0 END)
        AS CHURNED_CUSTOMERS,
    SUM(CASE WHEN CHURN = 'No' THEN 1 ELSE 0 END)
        AS RETAINED_CUSTOMERS,
    ROUND(
        SUM(CASE WHEN CHURN = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS CHURN_RATE
FROM CUSTOMER_CHURN;

-- Step 13.2 – Contract-wise Churn Analysis
-- Which contract type has the highest churn rate?
SELECT
    CONTRACT,
    COUNT(*) AS TOTAL_CUSTOMERS,
    SUM(CASE WHEN CHURN = 'Yes' THEN 1 ELSE 0 END)
        AS CHURNED_CUSTOMERS,
    ROUND(
        SUM(CASE WHEN CHURN = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS CHURN_RATE
FROM CUSTOMER_CHURN
GROUP BY CONTRACT
ORDER BY CHURN_RATE DESC;

-- Step 13.3 – Tenure-wise Churn Analysis
-- Which group of customers has the highest churn rate new or medium-term, or long-term?
SELECT
    CASE
        WHEN TENURE <= 12 THEN 'New Customers'
        WHEN TENURE <= 36 THEN 'Medium-Term Customers'
        ELSE 'Long-Term Customers'
    END AS TENURE_CATEGORY,
    COUNT(*) AS TOTAL_CUSTOMERS,
    SUM(CASE WHEN CHURN = 'Yes' THEN 1 ELSE 0 END)
        AS CHURNED_CUSTOMERS,
    ROUND(
        SUM(CASE WHEN CHURN = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS CHURN_RATE
FROM CUSTOMER_CHURN
GROUP BY
    CASE
        WHEN TENURE <= 12 THEN 'New Customers'
        WHEN TENURE <= 36 THEN 'Medium-Term Customers'
        ELSE 'Long-Term Customers'
    END
ORDER BY CHURN_RATE DESC;

-- Step 13.4 – Payment Method Churn Analysis
-- Which payment method has the highest churn rate?
SELECT
    PAYMENTMETHOD,
    COUNT(*) AS TOTAL_CUSTOMERS,
    SUM(CASE WHEN CHURN = 'Yes' THEN 1 ELSE 0 END)
        AS CHURNED_CUSTOMERS,
    ROUND(
        SUM(CASE WHEN CHURN = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS CHURN_RATE
FROM CUSTOMER_CHURN
GROUP BY PAYMENTMETHOD
ORDER BY CHURN_RATE DESC;

-- Step 13.5 – Internet Service Churn Analysis
-- Which internet service category has the highest churn rate?
SELECT
    INTERNETSERVICE,
    COUNT(*) AS TOTAL_CUSTOMERS,
    SUM(CASE WHEN CHURN = 'Yes' THEN 1 ELSE 0 END)
        AS CHURNED_CUSTOMERS,
    ROUND(
        SUM(CASE WHEN CHURN = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS CHURN_RATE
FROM CUSTOMER_CHURN
GROUP BY INTERNETSERVICE
ORDER BY CHURN_RATE DESC;

-- Step 13.6 – Additional Services Analysis
-- Is churn higher for customers without Online Security and Tech Support?
SELECT
    ONLINESECURITY,
    TECHSUPPORT,
    COUNT(*) AS TOTAL_CUSTOMERS,
    SUM(CASE WHEN CHURN = 'Yes' THEN 1 ELSE 0 END)
        AS CHURNED_CUSTOMERS,
    ROUND(
        SUM(CASE WHEN CHURN = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS CHURN_RATE
FROM CUSTOMER_CHURN
GROUP BY ONLINESECURITY, TECHSUPPORT
ORDER BY CHURN_RATE DESC;

-- Step 13.7 – Monthly Charges Analysis
-- Is the average monthly charges of the churned and retained customers different?
SELECT
    CHURN,
    COUNT(*) AS CUSTOMER_COUNT,
    ROUND(AVG(MONTHLYCHARGES), 2) AS AVG_MONTHLY_CHARGES,
    MIN(MONTHLYCHARGES) AS MIN_MONTHLY_CHARGES,
    MAX(MONTHLYCHARGES) AS MAX_MONTHLY_CHARGES
FROM CUSTOMER_CHURN
GROUP BY CHURN;

-- Step 13.8 – Customer Risk Segmentation
-- Identify the customers those who have high monthly charges and short tenure
SELECT CUSTOMERID, TENURE, MONTHLYCHARGES, CONTRACT, CHURN,
    CASE
        WHEN CHURN = 'Yes'
             AND TENURE <= 12
             AND MONTHLYCHARGES >= 80
            THEN 'High Attention'
        WHEN CHURN = 'Yes'
             AND TENURE <= 12
            THEN 'Medium Attention'
        WHEN CHURN = 'Yes'
            THEN 'Churned Customer'
        ELSE 'Retained Customer'
    END AS CUSTOMER_RISK_CATEGORY
FROM CUSTOMER_CHURN;

-- Step 13.9 – Final Business Summary
-- Display contract-wise churn, average monthly charges and total customer count
SELECT
    CONTRACT,
    COUNT(*) AS TOTAL_CUSTOMERS,
    SUM(CASE WHEN CHURN = 'Yes' THEN 1 ELSE 0 END)
        AS CHURNED_CUSTOMERS,
    SUM(CASE WHEN CHURN = 'No' THEN 1 ELSE 0 END)
        AS RETAINED_CUSTOMERS,
    ROUND(AVG(MONTHLYCHARGES), 2)
        AS AVG_MONTHLY_CHARGES,
    ROUND(
        SUM(CASE WHEN CHURN = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS CHURN_RATE
FROM CUSTOMER_CHURN
GROUP BY CONTRACT
ORDER BY CHURN_RATE DESC;


-----------------------------------------------------------------------------------------------------


-- ==========================================
--      ORACLE SQL DATABASE INTEGRATION
-- STEP 1: CUSTOMER MASTER TABLE VERIFICATION
-- ==========================================

-- 1.1 Table Structure
DESC CUSTOMER_CHURN;

-- 1.2 Total Customer Count
SELECT COUNT(*) AS TOTAL_CUSTOMERS
FROM CUSTOMER_CHURN;

-- 1.3 Preview Customer Data
SELECT *
FROM CUSTOMER_CHURN
FETCH FIRST 10 ROWS ONLY;


-----------------------------------------------------------------------------------------------------


-- ==========================================
-- STEP 2: PRIMARY KEY VERIFICATION
-- ==========================================

SELECT
    C.CONSTRAINT_NAME,
    C.CONSTRAINT_TYPE,
    CC.COLUMN_NAME,
    C.STATUS
FROM USER_CONSTRAINTS C
JOIN USER_CONS_COLUMNS CC
    ON C.CONSTRAINT_NAME = CC.CONSTRAINT_NAME
   AND C.TABLE_NAME = CC.TABLE_NAME
WHERE C.TABLE_NAME = 'CUSTOMER_CHURN'
AND C.CONSTRAINT_TYPE = 'P';


-----------------------------------------------------------------------------------------------------

-- ==========================================
-- STEP 3: CUSTOMER CHURN PREDICTIONS TABLE
-- ==========================================

DESC CUSTOMER_CHURN_PREDICTIONS;

-- Verify Primary Key and Foreign Key

SELECT
    C.CONSTRAINT_NAME,
    C.CONSTRAINT_TYPE,
    CC.COLUMN_NAME,
    C.STATUS
FROM USER_CONSTRAINTS C
JOIN USER_CONS_COLUMNS CC
    ON C.CONSTRAINT_NAME = CC.CONSTRAINT_NAME
WHERE C.TABLE_NAME = 'CUSTOMER_CHURN_PREDICTIONS'
ORDER BY C.CONSTRAINT_TYPE;

-----------------------------------------------------------------------------------------------------

----------------------------------------------------------------
----------------------------------------------------------------
--####### Create Customer Retention Actions Table ####### --
----------------------------------------------------------------
----------------------------------------------------------------

CREATE TABLE CUSTOMER_RETENTION_ACTIONS (
    CUSTOMER_ID VARCHAR2(20) NOT NULL,
    CHURN_REASONS VARCHAR2(1000),
    RETENTION_RECOMMENDATIONS VARCHAR2(1000),

    CONSTRAINT PK_CUSTOMER_RETENTION_ACTIONS
        PRIMARY KEY (CUSTOMER_ID),

    CONSTRAINT FK_RETENTION_ACTIONS_CUSTOMER
        FOREIGN KEY (CUSTOMER_ID)
        REFERENCES CUSTOMER_CHURN(CUSTOMERID)
);


----------------------------------------------------------------
-------- Verify Customer Retention Actions Table
----------------------------------------------------------------

DESC CUSTOMER_RETENTION_ACTIONS;

-----------------------------------------------------------------------------------------------------

-- Create Combined Customer Retention View

CREATE OR REPLACE VIEW VW_CUSTOMER_RETENTION_ANALYSIS AS
SELECT
    P.CUSTOMER_ID,
    P.ACTUAL_CHURN,
    P.PREDICTED_CHURN,
    P.CHURN_PROBABILITY_PERCENT,
    P.STAY_PROBABILITY_PERCENT,
    P.CHURN_RISK_CATEGORY,
    P.RETENTION_PRIORITY,
    P.PREDICTION_DATE,
    R.CHURN_REASONS,
    R.RETENTION_RECOMMENDATIONS
FROM CUSTOMER_CHURN_PREDICTIONS P
INNER JOIN CUSTOMER_RETENTION_ACTIONS R
    ON P.CUSTOMER_ID = R.CUSTOMER_ID;
    
    
-- Verify the View

SELECT *
FROM VW_CUSTOMER_RETENTION_ANALYSIS
FETCH FIRST 10 ROWS ONLY;

-- Verify Total Customer Count

SELECT COUNT(*) AS TOTAL_CUSTOMERS
FROM VW_CUSTOMER_RETENTION_ANALYSIS;










