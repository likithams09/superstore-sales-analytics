# Retail & E-Commerce Sales Analytics Suite

[![Live Streamlit App](https://img.shields.io/badge/Live_Dashboard-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://superstore-sales-analytics-fhxinxbzgwtjk9wjtlr4k7.streamlit.app/)
[![GitHub Repository](https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/likithams09/superstore-sales-analytics)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://www.sqlite.org/)

**[Launch Live Interactive Dashboard](https://superstore-sales-analytics-fhxinxbzgwtjk9wjtlr4k7.streamlit.app/) | [Explore GitHub Source Code](https://github.com/likithams09/superstore-sales-analytics)**

---

## Live Project Links

* **Live Interactive Dashboard:** https://superstore-sales-analytics-fhxinxbzgwtjk9wjtlr4k7.streamlit.app/
* **GitHub Repository:** https://github.com/likithams09/superstore-sales-analytics

---

## Project Objectives

* **Automate Data Hygiene:** Build a repeatable cleaning pipeline that audits missing values, removes duplicate records, standardizes text formatting, and engineers derived metrics (`Order Month`, `Profit Margin (%)`, `Shipping Days`).
* **Design a Relational Backend:** Structure cleaned sales records into a 3rd Normal Form (3NF) SQLite database (`customers`, `products`, and `orders` / `sales_transactions`).
* **Bridge SQL & Python Analytics:** Pair modular `.sql` analytical scripts (using joins, aggregations, subqueries, and window functions) with interactive Python visualizations.
* **Deliver Self-Service BI:** Provide multi-select global filters, 8 dynamic KPI cards, and automated rule-based business recommendations that adapt instantly to any filtered slice or uploaded CSV/Excel file.

---
---

## Project Overview
* Automated end-to-end retail data analytics pipeline built with Python, SQLite, SQL, and Streamlit.
* Cleans raw transactional data, normalizes records into a relational database, and renders interactive visual analytics.
* Replaces static spreadsheets with live filtering, SQL query execution, and automated business recommendations.

---

## Live Project Links
* **Live Dashboard:** https://superstore-sales-analytics-fhxinxbzgwtjk9wjtlr4k7.streamlit.app/
* **GitHub Repository:** https://github.com/likithams09/superstore-sales-analytics

---

## Project Objectives
* Automate data quality checks, duplicate removal, and missing value handling on retail sales records.
* Design a normalized SQLite database (`sales.db`) separating customer, product, and transaction tables.
* Execute analytical SQL queries using joins, aggregations, subqueries, and window functions.
* Build a multi-page Streamlit dashboard with dynamic sidebar filters and interactive Plotly charts.
* Generate automated, rule-based business insights directly from active dataset selections.

---

## Dataset Description
* **Primary Dataset:** Superstore Retail Sales Dataset (`Sample - Superstore.csv`).
* **Custom Uploads:** Supports direct CSV and Excel file uploads from the sidebar workspace.
* **Data Dimensions:**
  * **Orders:** Order ID, Order Date, Ship Date, and Shipping Days.
  * **Customers:** Customer ID, Customer Name, and Segment (Consumer, Corporate, Home Office).
  * **Geography:** Region, State, and City.
  * **Products:** Category, Sub-Category, and Product Name.
  * **Financials:** Sales, Quantity, Discount, Profit, and Profit Margin.

---

## Technologies Used
* **Programming:** Python 3.11+
* **Data Processing:** Pandas, NumPy
* **Database:** SQLite3, SQL
* **Visualization:** Plotly Express, Matplotlib, Seaborn
* **Dashboard & Deployment:** Streamlit, Custom CSS, Git, GitHub

---

## Project Workflow
* **Step 1 — Data Audit:** Load raw CSV/Excel files and check for missing cells, duplicates, and invalid entries.
* **Step 2 — Cleaning & Enrichment:** Standardize text and dates, engineer derived columns, and save the cleaned CSV.
* **Step 3 — Database Loading:** Populate normalized `customers`, `products`, and `orders` tables in SQLite.
* **Step 4 — SQL & KPI Analysis:** Run modular `.sql` queries and compute dynamic business KPIs.
* **Step 5 — Interactive Dashboard:** Render filtered Plotly visuals, maps, and automated recommendations.

---

## Key Business & Risk Insights
* **Discount Margin Erosion:** Higher promotional discount tiers reduce line-item profit and create net losses on certain orders.
* **Category Profitability Gaps:** High-revenue categories do not always yield high profit margins due to discounting and product costs.
* **Seasonal Demand Peaks:** Monthly trend tracking highlights recurring year-end sales surges for proactive inventory planning.
* **Customer Retention Value:** Tracking repeat buyer frequency helps identify loyal segments and opportunities to re-engage one-time shoppers.

---

## Streamlit Dashboard Pages
* **Sales Dashboard (Overview):** Executive KPI cards, monthly sales and profit combo chart, state sales map, and category breakdown.
* **Product & Discount Analytics:** Profit-versus-discount scatter analysis, sub-category margins, and loss-making product tables.
* **Customer & Regional Deep-Dive:** Customer segment comparisons, order frequency distributions, and top-performing states and cities.
* **Data Cleaning, Insights & SQL:** Live SQLite Query Runner (`database/sales.db`), data quality audit, and business recommendations.

---

## Dashboard Output Screenshots

### 1. Visual Analytics Matrix (Trends, Geo-Map & Sub-Categories)
![Visual Analytics Matrix](assets/charts_matrix.png.jpeg)

### 2. Interactive SQLite Query Runner
![SQLite Query Runner](assets/sql_runner.png.jpeg)

---

## Installation and Local Setup
* **Clone Repository:** `git clone https://github.com/likithams09/superstore-sales-analytics.git`
* **Navigate to Folder:** `cd superstore-sales-analytics`
* **Create Virtual Environment:** `python -m venv venv`
* **Activate Environment (Windows PowerShell):** `.\venv\Scripts\Activate.ps1`
* **Install Dependencies:** `pip install -r requirements.txt`
* **Run Application:** `streamlit run app.py`

---

## Future Enhancements
* **Time-Series Forecasting:** Add Prophet or SARIMA models to forecast upcoming monthly revenue and seasonal demand.
* **Discount Margin Simulator:** Build interactive pricing sliders to simulate profit impact before applying promotional discounts.
* **RFM Customer Segmentation:** Implement Recency, Frequency, and Monetary scoring to flag churn risks automatically.
* **Automated Report Exports:** Add one-click PDF and Excel executive summary downloads with embedded charts.
* **Cloud Database Migration:** Upgrade local SQLite storage to PostgreSQL or Snowflake for multi-user scaling.

---

## References
* **Dataset Source:** Tableau & Kaggle Superstore Retail Dataset — https://www.kaggle.com/datasets/vivek468/superstore-dataset-final
* **Streamlit Documentation:** https://docs.streamlit.io/
* **Plotly Python Library:** https://plotly.com/python/
* **SQLite Documentation:** https://www.sqlite.org/docs.html
* **Pandas Documentation:** https://pandas.pydata.org/docs/