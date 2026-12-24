# Smart Customer Churn Predictor and AI Retention Copilot

## ----- Exploratory Data Analysis (EDA) ----- ##

# ----------------------- 1. Objective ----------------------- #

     The objective of Exploratory Data Analysis is to understand customer behaviour, identify patterns in the dataset, and explore the factors associated with customer churn.

# ----------------------- 2.Business Questions and Expected Findings----------------------- #

1. What is the overall customer churn rate?

-----> Total customers: 7,043
-----> Churned customers: 1,869
-----> Retained customers: 5,174
-----> Overall churn rate: 26.54%
Business Insight: Approximately 27 out of every 100 customers have discontinued the service.   This indicates that customer retention needs attention.

2. Which contract type has the highest churn?

Contract Type	      Approx. Churn Rate
 ---------------------------------------------------------------
Month-to-month	          42.7%
One year		              11.3%
Two year		              2.8%
Answer: Month-to-month contract customers have the highest churn rate.
Business Insight: Customers with flexible monthly contracts are more likely to leave than customers with long-term contracts. Businesses can improve retention through suitable loyalty benefits and long-term contract offers.

3. How does customer tenure affect churn?

Customers with shorter tenure are more likely to churn.
-----> Average tenure of churned customers: approximately 18 months.
-----> Average tenure of retained customers: approximately 38 months.

4. Is monthly billing associated with customer churn?

Yes. Customers with higher monthly charges tend to show a higher churn rate.
-----> Average monthly charges of churned customers: approximately 74.44.
-----> Average monthly charges of retained customers: approximately 61.27.
Business Insight: Higher monthly charges may be associated with customer dissatisfaction or perceived lack of value. Businesses should review pricing and service value.

5. Which payment methods have higher churn?

Payment Method		         Approx. Churn Rate
 ---------------------------------------------------------------
Electronic check			           45.3%
Mailed check		                   19.1%
Bank transfer (automatic)		       16.7%
Credit card (automatic)	               15.2%
Answer: Electronic check users have the highest churn rate.
Business Insight: Businesses can investigate the customer experience around electronic check payments and encourage convenient automatic payment options.

6. Does internet service type influence churn?

Internet Service	                  Approx. Churn Rate
 ---------------------------------------------------------------
Fiber optic	                                 41.9%
DSL	                                         19.0%
No internet service	                         7.4%
Answer: Fiber optic customers have the highest churn rate.
Business Insight: Businesses should investigate service quality, pricing and customer satisfaction among fiber optic users.

7. Do Online Security and Tech Support services affect customer retention?

Customers without Online Security and Tech Support services show higher churn rates.
Service	                          Customer Group	                   Approx. Churn Rate
 --------------------------------------------------------------------------------------------
Online Security	                         No	                                   41.8%
Online Security	                         Yes 	                               14.6%
Tech Support		                     No		                               41.6%
Tech Support		                     Yes 	                               15.2%
Business Insight: Customers using additional security and technical support services tend to have better retention. Businesses can promote these services to customers who do not currently use them.

8. What are the key characteristics of churned customers?

The analysis suggests that churned customers commonly have the following characteristics:
----> Use month-to-month contracts.
----> Have shorter customer tenure.
----> Pay higher monthly charges on average.
----> Prefer electronic check payments.
----> Use fiber optic internet service.
----> Do not subscribe to Online Security.
----> Do not subscribe to Tech Support.
Business Insight: Businesses can use these characteristics to identify customer groups that may need additional retention attention.

# ----------------------- 3. Tools and Libraries ----------------------- #

----> Python
----> Pandas
----> NumPy
----> Matplotlib
----> Seaborn

# ----------------------- 4. Expected Outcome ----------------------- #

Identify important customer behaviour patterns, understand factors associated with churn, and derive meaningful business insights to support customer retention strategies.