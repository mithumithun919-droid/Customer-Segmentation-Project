# Thiranex Internship Task 02 — Customer Segmentation

A complete educational customer analytics project using synthetic retail customer data.

## Deliverables
- `data/customer_data_raw.csv` — raw sample data with seeded quality issues
- `data/customer_data_cleaned.csv` — cleaned customer records
- `outputs/customer_segments.csv` — customer-level K-Means segment assignments
- `outputs/segment_summary.csv` — segment-level profile table
- `Customer_Segmentation_Dashboard.html` — interactive, offline-capable browser dashboard with filters
- `Customer_Segmentation_Project_Report.pdf` — project report
- `src/customer_segmentation.py` — reproducible clustering script
- `powerbi_theme/Thiranex_Customer_Theme.json` — Power BI theme
- `PowerBI_Setup.md` and `DAX_Measures.txt` — native Power BI build guide and measures
- `visuals/` — exported charts

## Run Python
`pip install pandas numpy scikit-learn matplotlib`
`python src/customer_segmentation.py`

## View dashboard
Open `Customer_Segmentation_Dashboard.html` in Chrome, Edge or Firefox. It runs locally and includes segment, region, channel and category filters.

## Power BI note
The package is Power BI-ready and includes the theme, final data, measures and page design. A native `.pbix` file must be created and saved in Power BI Desktop; this environment cannot run Power BI Desktop. Do not represent the HTML dashboard as a `.pbix`.

## Data note
All records are synthetic and generated for this learning project. They do not represent actual Thiranex customers.
