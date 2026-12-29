# Power BI Desktop build guide

## Load data
Import `outputs/customer_segments.csv` using Home > Get Data > Text/CSV.

## Apply theme
View > Themes > Browse for themes > select `powerbi_theme/Thiranex_Customer_Theme.json`.

## Create measures
```DAX
Total Customers = DISTINCTCOUNT(customer_segments[Customer_ID])
Average Order Value = AVERAGE(customer_segments[Avg_Order_Value_INR])
Average Purchases = AVERAGE(customer_segments[Purchases_Last_12M])
Average Customer Income = AVERAGE(customer_segments[Annual_Income_INR])
At Risk Customers = CALCULATE([Total Customers], customer_segments[Segment] = "At-Risk Customers")
At Risk Share = DIVIDE([At Risk Customers], [Total Customers])
Segment Revenue Proxy = SUMX(customer_segments, customer_segments[Purchases_Last_12M] * customer_segments[Avg_Order_Value_INR])
```

## Pages
1. Overview: KPI cards, segment bar chart, segment share donut, slicers for Region, Preferred_Channel, Preferred_Category.
2. Behaviour: scatter plot (Purchases_Last_12M vs Avg_Order_Value_INR; legend Segment), age and income distributions, recency chart.
3. Targeting: segment profile matrix, region x segment stacked bar, preferred category and channel charts, At Risk Customers KPI.

Note: The provided package includes an offline interactive HTML dashboard. It is not a native `.pbix` file. Power BI Desktop is required to create and save the native `.pbix` artifact.
