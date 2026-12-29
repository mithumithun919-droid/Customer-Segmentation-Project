<div align="center">

# Customer Segmentation Dashboard
### Thiranex Internship · Task 02

**Discover customer groups. Understand buying behaviour. Build smarter marketing strategies.**

![Project](https://img.shields.io/badge/Project-Customer%20Analytics-2563EB?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-scikit--learn-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dashboard](https://img.shields.io/badge/Dashboard-Interactive-14B8A6?style=for-the-badge)
![Data](https://img.shields.io/badge/Data-Synthetic-F59E0B?style=for-the-badge)

</div>

---

## 📌 Project Overview

This project demonstrates customer segmentation using demographic information and purchasing behaviour. It applies **K-Means clustering** to group customers into meaningful segments, then explores the characteristics of each group to support more focused marketing and customer-retention decisions.

The project includes a browser-based interactive dashboard, cleaned datasets, Python clustering code, analysis visuals, and a written report.

> **Data notice:** The dataset is synthetic and created for educational and portfolio demonstration. It is not real customer data and is not affiliated with or supplied by Thiranex.

## ✨ Dashboard Preview

### Interactive dashboard

**[➡️ Open the Customer Segmentation Dashboard](Customer_Segmentation_Dashboard.html)**

Open the HTML file in a modern browser. Use the filters to explore customers by region, preferred channel, product category, and segment.

### Analysis visuals

| Customer segment distribution | Purchase frequency vs order value |
|:---:|:---:|
| ![Customer segment distribution](visuals/segment_distribution.png) | ![Purchase frequency vs order value](visuals/frequency_vs_value.png) |

| Customer recency by segment |
|:---:|
| ![Customer recency](visuals/recency_by_segment.png) |

## 🎯 Project Objectives

- Segment customers using demographic and purchase-behaviour features.
- Explore purchase frequency, average order value, recency, income, and customer preferences.
- Visualize segment sizes and key characteristics.
- Translate analytical findings into practical customer-targeting recommendations.

## 🧰 Tools & Technologies

| Tool | Purpose |
|---|---|
| Python | Data preparation and analysis |
| Pandas & NumPy | Data manipulation |
| Scikit-learn | Feature scaling and K-Means clustering |
| Matplotlib | Exploratory data visualizations |
| Power BI resources | Theme, DAX measures, and dashboard build guide |
| HTML, CSS & JavaScript | Interactive browser dashboard |
| GitHub | Project version control and portfolio publishing |

## 📂 Repository Structure

```text
Customer-Segmentation-Project/
│
├── data/
│   ├── customer_data_raw.csv
│   └── customer_data_cleaned.csv
│
├── outputs/
│   ├── customer_segments.csv
│   └── segment_summary.csv
│
├── src/
│   └── customer_segmentation.py
│
├── visuals/
│   ├── segment_distribution.png
│   ├── frequency_vs_value.png
│   └── recency_by_segment.png
│
├── powerbi_theme/
│   └── Thiranex_Customer_Theme.json
│
├── Customer_Segmentation_Dashboard.html
├── Customer_Segmentation_Project_Report.pdf
├── Project_Report.md
├── DAX_Measures.txt
├── Power_Query_Guide.md
├── PowerBI_Setup.md
└── README.md
```

## 🧹 Data Preparation

The raw sample contains **2,520 rows**. The cleaning workflow includes:

1. Removing duplicate customer IDs.
2. Imputing missing age values using the median.
3. Treating non-positive annual income values as invalid and imputing them using the median.
4. Checking numeric ranges and data types.
5. Exporting a cleaned customer dataset for analysis.

**Final cleaned dataset: 2,500 unique customers.**

## 🤖 Customer Segmentation Method

The clustering workflow:

1. Select numeric demographic and behavioural features.
2. Standardize features with `StandardScaler`.
3. Fit a K-Means model with **4 clusters**.
4. Review cluster profiles and assign descriptive segment names.
5. Evaluate separation using the silhouette score.

**Model configuration:** `KMeans(n_clusters=4, random_state=42, n_init=20)`  
**Silhouette score:** `0.337`

The four segment names are interpretive labels assigned after reviewing the cluster profiles. They are not original labels in the raw data.

## 👥 Segment Summary

| Customer segment | Customers | Suggested strategy |
|---|---:|---|
| Champions | 451 | VIP benefits, early access, referral rewards, and premium service |
| Loyal Customers | 808 | Bundles, cross-selling, and loyalty milestones |
| Potential Loyalists | 793 | Personalized recommendations and repeat-purchase incentives |
| At-Risk Customers | 448 | Targeted win-back campaigns and reactivation monitoring |
| **Total** | **2,500** | |

## 📊 Key Dashboard Features

- Customer count and segment distribution.
- Average order value and purchase frequency.
- Customer profile and income comparisons.
- Purchase frequency versus average order value.
- Recency analysis.
- Region, channel, category, and segment filters.
- Segment-level marketing recommendations.

## 🚀 Run the Python Analysis

Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
cd YOUR-REPOSITORY
```

Install dependencies:

```bash
pip install pandas numpy scikit-learn matplotlib
```

Run the clustering script from the repository root:

```bash
python src/customer_segmentation.py
```

The script reads `data/customer_data_cleaned.csv` and writes the cluster assignments to `outputs/customer_segments.csv`.

## 🖥️ Open the Interactive Dashboard

1. Download or clone this repository.
2. Open `Customer_Segmentation_Dashboard.html` in Chrome, Edge, or Firefox.
3. Use the dropdown filters to explore the customer segments.

The HTML dashboard runs locally in the browser and does not require a web server.

## 📈 Power BI Resources

This repository includes Power BI supporting materials:

- `powerbi_theme/Thiranex_Customer_Theme.json` — dashboard theme.
- `DAX_Measures.txt` — suggested DAX measures.
- `PowerBI_Setup.md` — page layout and setup instructions.
- `Power_Query_Guide.md` — data cleaning guidance.

**Power BI file status:** A native `.pbix` file is not included in this repository package. Use the provided setup guide and `outputs/customer_segments.csv` to build and save the Power BI report in Power BI Desktop.

## 📄 Project Report

Read the full report here:

**[📥 Customer Segmentation Project Report (PDF)](Customer_Segmentation_Project_Report.pdf)**

## 💡 Business Recommendations

- **Champions:** Reward and retain high-value repeat customers.
- **Loyal Customers:** Increase basket size through relevant bundles and cross-sell offers.
- **Potential Loyalists:** Encourage a second or third purchase with personalized offers.
- **At-Risk Customers:** Prioritize relevant win-back messages and track reactivation.

## ⚠️ Limitations

- The dataset is synthetic and does not represent actual customers.
- K-Means results depend on selected features, scaling, and the chosen number of clusters.
- The silhouette score suggests moderate cluster separation; segments should be validated with real business data before operational decisions.
- Segment labels are descriptive interpretations, not ground-truth customer categories.

## 👤 Author

**[Your Name]**  
Data Analytics Intern · Thiranex Internship — Task 02

---

<div align="center">

**Thank you for visiting this project!**

⭐ If you find this project useful, feel free to star the repository.

</div>
