# Power BI Dashboard Setup Guide

## Overview
This guide helps you create an interactive Power BI dashboard for Customer Segmentation analysis.

## Dashboard Components

### 1. **Overview Dashboard**
- **Key Metrics Cards:**
  - Total Customers
  - Number of Segments
  - Total Revenue
  - Average Customer Value

- **Visualizations:**
  - Segment Distribution (Pie Chart)
  - Cluster Size Comparison (Bar Chart)
  - Revenue by Segment (Column Chart)

### 2. **Demographic Analysis Dashboard**
- **Filters:**
  - Cluster (slicer)
  - Gender (slicer)
  - Location (slicer)

- **Visualizations:**
  - Age Distribution (Histogram)
  - Income by Cluster (Box Plot)
  - Gender Distribution (Donut Chart)
  - Location Heatmap

### 3. **Behavioral Metrics Dashboard**
- **Key Cards:**
  - Avg Purchase Frequency
  - Avg Transaction Value
  - Churn Risk Rate

- **Visualizations:**
  - Purchase Frequency by Cluster (Scatter)
  - Spending Trends (Line Chart)
  - Customer Value Matrix (Bubble Chart)
  - Days Since Last Purchase (Gauge)

### 4. **Revenue & Performance Dashboard**
- **Visualizations:**
  - Revenue Contribution by Segment (Stacked Bar)
  - Revenue Trend Over Time (Line Chart)
  - Segment Performance KPIs (Matrix)
  - Customer Lifetime Value Distribution (Histogram)

### 5. **Marketing Recommendations Dashboard**
- **Content:**
  - Segment Cards with characteristics
  - Marketing strategy recommendations
  - Action items and priorities
  - Success metrics to track

## Data Import Steps

1. **Open Power BI Desktop**
2. **Get Data > CSV**
3. **Select:** `data/customer_data_clustered.csv`
4. **Load and Transform**

### Data Transformations in Power Query

```
1. Change Data Types:
   - Customer_ID: Text
   - Age, Income, Frequency: Whole Number
   - Cluster: Whole Number
   
2. Create Calculated Columns:
   - Segment Name (based on Cluster)
   - Revenue Tier (based on Total_Spending)
   - Frequency Tier (based on Purchase_Frequency)
   - Customer Lifetime Value Index
   
3. Create Measures:
   - Total Revenue = SUM([Total_Spending])
   - Avg Spending = AVERAGE([Total_Spending])
   - Customer Count = COUNTROWS(Customers)
   - Revenue per Customer = [Total Revenue]/[Customer Count]
```

## Recommended Visualizations

### 1. KPI Visuals
```
Metric Cards showing:
- Highest Value Segment
- Fastest Growing Segment
- At-Risk Customer Count
- Marketing ROI Target
```

### 2. Interactive Filters
```
Slicers for:
- Cluster/Segment
- Gender
- Location
- Age Range
- Income Range
```

### 3. Drill-Down Capabilities
```
Enable drill-down on:
- Segment → Individual Customers
- Revenue → Transaction Details
- Demographics → Detailed Profiles
```

## DAX Formulas

### Segment Classification
```dax
Segment Name =
SWITCH(
    [Cluster],
    0, "Emerging Customers",
    1, "Loyal Customers",
    2, "High-Value Customers",
    3, "Budget Customers",
    4, "At-Risk Customers",
    5, "Occasional Buyers",
    6, "Premium Customers",
    7, "New Customers",
    "Unknown"
)
```

### Revenue Contribution %
```dax
Revenue % =
DIVIDE(
    SUM([Total_Spending]),
    CALCULATE(SUM([Total_Spending]), ALL([Cluster])),
    0
)
```

### Customer Segmentation Score
```dax
Customer Score =
DIVIDE(
    [Total_Spending] * [Purchase_Frequency],
    [Avg_Transaction_Value],
    0
)
```

## Publishing & Sharing

1. **Save as:** `Customer Segmentation Dashboard.pbix`
2. **Publish to Power BI Service**
3. **Share with stakeholders**
4. **Enable refresh schedule** (daily/weekly)

## Data Refresh Strategy

- **Frequency:** Daily or Weekly
- **Source:** CSV files in `data/` folder
- **Gateway:** Set up on-premises gateway if needed
- **Notifications:** Alert on significant changes

## Best Practices

✓ Use consistent color scheme
✓ Limit visuals per page (5-7 max)
✓ Add descriptive titles and tooltips
✓ Use drill-through for details
✓ Include KPIs and trends
✓ Enable bookmarks for navigation
✓ Use consistent date formatting

## Example Dashboard Layout

```
┌─────────────────────────────────────────────────────┐
│  CUSTOMER SEGMENTATION DASHBOARD                    │
├─────────────────────────────────────────────────────┤
│  [Total Customers] [Total Revenue] [Avg Value]     │
├─────────────┬───────────────────────────────────────┤
│  Filters    │  Segment Distribution (Pie)          │
│  - Cluster  │                                      │
│  - Gender   │  Revenue by Segment (Bar)            │
│  - Location │                                      │
├─────────────┼───────────────────────────────────────┤
│  Age Dist.  │  Spending Patterns                    │
│  (Hist)     │  (Scatter)                            │
│             │                                      │
│  Income     │  Customer Value Matrix                │
│  (Box)      │  (Bubble)                             │
└─────────────┴───────────────────────────────────────┘
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Data not loading | Check file path in data source |
| Slow refresh | Reduce data volume or create aggregations |
| Missing visuals | Verify column names match DAX formulas |
| Filter not working | Check relationship between tables |

## Next Steps

1. Create the dashboard following this structure
2. Test with sample data
3. Add drill-through for detailed analysis
4. Configure row-level security (RLS) if needed
5. Set up alerts for anomalies
6. Train users on dashboard navigation

---

For detailed Power BI documentation, visit: https://docs.microsoft.com/power-bi/
