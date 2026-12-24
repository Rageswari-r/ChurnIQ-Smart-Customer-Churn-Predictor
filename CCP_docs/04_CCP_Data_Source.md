# Dataset Source and Information #

## 1. Dataset Overview ##

     This project uses the IBM Telco Customer Churn sample dataset to analyze customer behavior and predict potential customer churn in the telecommunications industry.

## 2. Dataset Information ##

-----------------------------------------------------------------------------------------------------
       **Attribute**                            |                        **Details**
-----------------------------------------------------------------------------------------------------
     Dataset Name                               |                   IBM Telco Customer Churn
     Source                                     |                   IBM GitHub Repository
     File Name                                  |                   Telco-Customer-Churn.csv
     File Format                                |                   CSV (Comma Separated Values)
     Total Records                              |                   7,043
     Total columns                              |                   21
     Target Variable                            |                   Churn
     Data Type                                  |                   Structured Data
-----------------------------------------------------------------------------------------------------


## 3. Dataset Source ##

--> Official IBM GitHub Repository:

https://github.com/IBM/telco-customer-churn-on-icp4d

--> Direct Dataset Download:

https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv

## 4. Dataset Description ##

The dataset contains customer-related information from a telecommunications sample dataset.

It includes the following categories:

**Customer Demographics**

--------> Customer ID
--------> Gender
--------> Senior Citizen
--------> Partner
--------> Dependents

**Customer Services**

--------> Phone Service
--------> Multiple Lines
--------> Internet Service
--------> Online Security
--------> Online Backup
--------> Device Protection
--------> Tech Support
--------> Streaming TV
--------> Streaming Movies

**Contract and Billing Information**

--------> Tenure
--------> Contract
--------> Paperless Billing
--------> Payment Method
--------> Monthly Charges
--------> Total Charges

**Target Variable**

--------> Churn - The Churn column indicates whether a customer has left the company.
--------> Yes – Customer has churned.
--------> No – Customer has not churned.

## 5. Data Storage Location ##

The original dataset is stored in the following project directory:

CCP_Data/Raw_Data/Telco-Customer-Churn.csv

The original dataset will remain unchanged. Any cleaned or transformed versions will be stored separately in the Processed_Data folder.

## 6. License and Attribution ##

The IBM GitHub repository includes an Apache License 2.0.

However, the dataset file's separate redistribution terms are not explicitly clarified in the repository documentation. Therefore, the dataset-specific usage and redistribution terms should be checked before publishing the raw CSV in a public GitHub repository.

Attribution:

Dataset source: IBM Telco Customer Churn sample dataset.

Original repository: https://github.com/IBM/telco-customer-churn-on-icp4d

## 7. Dataset Limitations ##

---> The dataset is a sample dataset and does not represent live telecom company data.
---> The dataset does not provide continuous monthly customer records for time-series analysis.
---> Some columns may require data type conversion and cleaning.
---> The dataset contains a churn target, which will be used for supervised machine learning.

## 8. Purpose of Using This Dataset ##

This dataset will be used to:
---> Analyze customer behavior and subscription patterns.
---> Identify factors associated with customer churn.
---> Perform exploratory data analysis.
---> Develop machine learning models for churn prediction.
---> Build customer retention recommendations.
---> Support business decisions through analytical insights.