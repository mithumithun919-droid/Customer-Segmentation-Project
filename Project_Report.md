# Customer Segmentation – Project Report

## Executive summary
This project uses a synthetic retail customer dataset to demonstrate customer segmentation. The cleaned dataset contains **2,500 unique customers** grouped into four K-Means clusters. The silhouette score on the standardized feature space is **0.337**.

## Data preparation
Raw records: 2,520. Duplicate customer records removed: 20. Missing ages and invalid/non-positive income values were corrected using median imputation. The final dataset contains 2,500 unique customer records.

## Segment profile
| Segment             |   Customers |   Avg_Age |   Avg_Income_INR |   Avg_Days_Since_Last |   Avg_Purchases |   Avg_Order_Value_INR |
|:--------------------|------------:|----------:|-----------------:|----------------------:|----------------:|----------------------:|
| At-Risk Customers   |         448 |      50.6 |          60343.7 |                 166.9 |             5   |                 368   |
| Champions           |         451 |      38.3 |          94325.2 |                  12.7 |            28.6 |                1871.1 |
| Loyal Customers     |         808 |      42.3 |          68426.9 |                  30.2 |            16   |                 942.2 |
| Potential Loyalists |         793 |      29.3 |          48688.7 |                  54.4 |             3.4 |                 230   |

## Suggested business actions
- Champions: recognize and retain with VIP benefits, early access and referral rewards.
- Loyal Customers: encourage higher basket size with bundles and loyalty milestones.
- Potential Loyalists: use personalized recommendations and second/third-purchase incentives.
- At-Risk Customers: trigger win-back campaigns, reminders and relevant limited-time offers.

## Limitations
The dataset is synthetic. Cluster labels are assigned after clustering based on relative purchase activity and value; they are not pre-existing labels. K-Means assumes roughly compact clusters and results depend on feature selection and k.
