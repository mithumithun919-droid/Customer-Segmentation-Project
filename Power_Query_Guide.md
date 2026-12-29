# Power Query cleaning steps
1. Import `data/customer_data_raw.csv`.
2. Remove duplicates using `Customer_ID`.
3. Replace null Age values with median/appropriate imputation.
4. Replace non-positive Annual_Income_INR values with null, then impute median.
5. Check data types: Age/Days/Purchases/Visits whole number; income/order value decimal; remaining fields text.
6. Load `outputs/customer_segments.csv` for the completed segment dashboard.
