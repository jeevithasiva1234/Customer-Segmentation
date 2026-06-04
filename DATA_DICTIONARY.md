# Data Dictionary for Customer Segmentation Project

## Dataset Overview
This document describes all variables in the customer dataset used for segmentation analysis.

## Customer Demographics

### Customer_ID
- **Type:** String
- **Format:** CUST_XXXXXX
- **Description:** Unique identifier for each customer
- **Range:** CUST_000001 to CUST_001000
- **Use:** Primary key for customer identification

### Age
- **Type:** Integer
- **Unit:** Years
- **Range:** 18-75
- **Description:** Customer's age at time of data collection
- **Missing Values:** < 2% (imputed with median)
- **Statistics:** Mean ≈ 45, StdDev ≈ 15

### Gender
- **Type:** Categorical
- **Values:** Male, Female
- **Description:** Customer's gender
- **Distribution:** Roughly 50/50 split
- **Encoding:** Label Encoded (Male=0, Female=1)

### Location
- **Type:** Categorical
- **Values:** North, South, East, West, Central
- **Description:** Geographic region of customer
- **Distribution:** Fairly uniform across regions
- **Encoding:** Label Encoded (0-4)

## Financial Information

### Annual_Income
- **Type:** Integer
- **Unit:** USD ($)
- **Range:** $20,000 - $120,000
- **Description:** Customer's annual household income
- **Missing Values:** < 2% (imputed with median)
- **Statistics:** Mean ≈ $50,000, StdDev ≈ $30,000
- **Use:** Key indicator of customer purchasing power

## Behavioral Metrics

### Occupation
- **Type:** Categorical
- **Values:** Executive, Manager, Professional, Technician, Clerical, Sales, Service, Farmer, Retired, Student
- **Description:** Customer's primary occupation
- **Missing Values:** < 2% (imputed with mode)
- **Use:** Demographic profiling and targeting

### Purchase_Frequency
- **Type:** Integer
- **Unit:** Number of purchases
- **Range:** 1-50 (purchases)
- **Description:** Number of purchases made by customer in observation period
- **Statistics:** Mean ≈ 20, Median ≈ 19
- **Use:** Indicator of customer engagement level

### Avg_Transaction_Value
- **Type:** Integer
- **Unit:** USD ($)
- **Range:** $10 - $400
- **Description:** Average value per transaction
- **Statistics:** Mean ≈ $150, StdDev ≈ $100
- **Use:** Indicator of purchase magnitude

### Total_Spending
- **Type:** Integer
- **Unit:** USD ($)
- **Range:** $10 - $20,000
- **Description:** Total amount spent by customer (calculated as Purchase_Frequency × Avg_Transaction_Value)
- **Statistics:** Mean ≈ $3,000, StdDev ≈ $2,500
- **Use:** PRIMARY metric for customer value assessment

### Product_Categories
- **Type:** String (text)
- **Values:** Electronics, Clothing, Home, Sports, Beauty, Books, Toys
- **Description:** Product categories purchased by customer
- **Format:** Comma-separated list (1-3 categories)
- **Use:** Product affinity analysis (dropped after preprocessing)

### Last_Purchase_Date
- **Type:** Date
- **Format:** YYYY-MM-DD
- **Range:** Within last 730 days (2 years)
- **Description:** Date of most recent purchase
- **Converted To:** Days_Since_Last_Purchase (integer)
- **Use:** Recency metric for customer engagement

### Days_Since_Last_Purchase (Derived)
- **Type:** Integer
- **Unit:** Days
- **Calculation:** (Today - Last_Purchase_Date)
- **Range:** 0-730
- **Description:** Number of days since customer's last purchase
- **Use:** Recency indicator

## Cluster Assignment

### Cluster
- **Type:** Integer
- **Range:** 0-(K-1), where K is optimal number of clusters
- **Description:** Cluster assignment from K-Means algorithm
- **Typical Values:** 0-7 (for K=8)
- **Use:** Primary segmentation result

## Feature Engineering Summary

| Original Feature | Processing | Final Feature(s) |
|---|---|---|
| Customer_ID | Retain | Customer_ID |
| Age | Normalize | Age |
| Gender | Label Encode | Gender (0/1) |
| Location | Label Encode | Location (0-4) |
| Annual_Income | Normalize, fill NaN | Annual_Income |
| Occupation | Label Encode, fill NaN | Occupation (0-9) |
| Purchase_Frequency | Normalize | Purchase_Frequency |
| Avg_Transaction_Value | Normalize | Avg_Transaction_Value |
| Total_Spending | Calculated, Normalize | Total_Spending |
| Product_Categories | Drop | N/A |
| Last_Purchase_Date | Convert to Days | Days_Since_Last_Purchase |

## Data Quality Notes

### Missing Values
- **Handled:** Median imputation for numerical, Mode for categorical
- **Percentage:** ~2% of dataset
- **Columns Affected:** Annual_Income, Occupation, Last_Purchase_Date

### Outliers
- **Detection Method:** IQR (Interquartile Range)
- **Threshold:** 1.5 × IQR
- **Treatment:** Capping (replacing with upper/lower bounds)
- **Percentage:** ~1% of data

### Duplicates
- **Handling:** Removed completely
- **Percentage:** < 0.1% of dataset

## Normalization

**Method:** StandardScaler (Z-score normalization)
**Formula:** (X - Mean) / StdDev
**Effect:** All features scaled to mean=0, stddev=1
**Applied To:** All numerical features for clustering

## Statistical Summary

```
Feature                Min      Max      Mean     StdDev
────────────────────────────────────────────────────────
Age                    18       75       45.2     15.1
Annual_Income        20000   120000    50000    30000
Purchase_Frequency      1       50       20.1      8.5
Avg_Transaction_Value  10      400      150       100
Total_Spending         10    20000     3000     2500
```

## Usage Guide

### For Customer Analysis
Use: Age, Annual_Income, Occupation, Location

### For Behavioral Segmentation
Use: Purchase_Frequency, Total_Spending, Days_Since_Last_Purchase

### For Value Assessment
Use: Total_Spending, Avg_Transaction_Value, Annual_Income

### For Targeting
Use: Cluster, Location, Age, Occupation

## References

- **Dataset Size:** 1,000 customers
- **Features:** 11 original, 12 processed
- **Time Period:** 2-year observation window
- **Currency:** USD (US Dollars)
- **Geographic Scope:** National (5 regions)

---

**Last Updated:** June 2026
**Data Version:** 1.0
