# Retail & E-Commerce Sales Analytics Suite

[![Live Streamlit App](https://img.shields.io/badge/Live_Dashboard-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://superstore-sales-analytics-fhxinxbzgwtjk9wjtlr4k7.streamlit.app/)
[![GitHub Repository](https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/likithams09/superstore-sales-analytics)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://www.sqlite.org/)

**[Launch Live Interactive Dashboard](https://superstore-sales-analytics-fhxinxbzgwtjk9wjtlr4k7.streamlit.app/) | [Explore GitHub Source Code](https://github.com/likithams09/superstore-sales-analytics)**

---

## Project Overview

The **Retail & E-Commerce Sales Analytics Suite** transforms raw transactional retail data into executive-ready business intelligence. Rather than relying on static spreadsheets, this end-to-end solution automates data quality auditing, cleans and enriches order records in Python, normalizes transactions into a relational SQLite database (`sales.db`), executes analytical SQL queries, and delivers real-time visual analytics through a Power BI-inspired Streamlit workspace.

Analyzing **$2.30M in revenue** across **5,009 distinct orders**, **37,873 units sold**, and **793 customers**, the platform uncovers hidden margin leaks, seasonal demand spikes, and high-retention customer segments in real time.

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

## Dataset Description

* **Primary Dataset:** Superstore Retail Sales Dataset (`Sample - Superstore.csv` — 9,994 line-item transactions spanning 531 active cities across 4 US regions).
* **Flexible Ingestion:** Supports custom CSV and Excel uploads (up to 200MB) directly from the sidebar, alongside an automatic fallback sample generator for zero-setup testing.
* **Core Data Dimensions:**
  * **Order Tracking:** `Order ID`, `Order Date`, `Ship Date`, `Shipping Days`
  * **Customer Profiles:** `Customer ID`, `Customer Name`, `Segment` (`Consumer`, `Corporate`, `Home Office`)
  * **Geographic Hierarchy:** `Region`, `State`, `City`
  * **Product Catalog:** `Category`, `Sub-Category`, `Product Name`
  * **Financial Metrics:** `Sales`, `Quantity`, `Discount`, `Profit`, `Profit Margin (%)`

---

## Technologies Used

* **Core Language:** Python 3.11+
* **Data Engineering & Analytics:** Pandas, NumPy
* **Relational Database & Querying:** SQLite3, SQL (CTEs, Window Functions, Joins, Aggregations)
* **Interactive Data Visualization:** Plotly Express, Matplotlib, Seaborn
* **Frontend & Styling:** Streamlit, Custom CSS (Power BI Dark Navy Workspace Theme)
* **Deployment & Version Control:** Streamlit Community Cloud, Git, GitHub

---

## Project Workflow

```text
Raw CSV / Excel File
        │
        ▼
[1. Data Quality Audit] ──► Checks missing cells, duplicates & invalid sales
        │
        ▼
[2. Cleaning & Feature Engineering] ──► Standardizes dates/categories & saves clean CSV
        │
        ▼
[3. SQLite Normalization] ──► Populates customers, products & transactions tables
        │
        ▼
[4. SQL & KPI Engine] ──► Executes modular .sql scripts & calculates 8 live KPIs
        │
        ▼
[5. Streamlit BI Workspace] ──► Interactive charts, maps & automated recommendations
Customer & Profitability Risk Segmentation
The analytics engine segments orders and buyers to pinpoint both growth drivers and margin risks:

High-Retention Repeat Buyers: 98.49% of active customers placed 2 or more distinct orders, forming a reliable recurring revenue base across B2B and consumer accounts.

High-Value Enterprise & Consumer Anchors: Consumer Technology leads segment performance with $406,400 in sales and $70,798 in net profit across 809 orders.

Discount-Driven Margin Erosion: Orders carrying aggressive promotional discounts (30% and above) frequently push line-item profit below zero, turning high top-line sales into net losses.

Key Risk & Business Insights
Headline Financial Scorecard: Generated $2.30M in total revenue and $286.4K in net profit at a 12.47% overall profit margin and $458.61 Average Order Value (AOV).

Severe Margin Gap in Furniture: Although Consumer Furniture generated $391,049 in revenue across 917 orders, heavy discounting and shipping costs compressed net profit to just $6,991 (~1.79% margin).

Pronounced Q4 Revenue Surge: Monthly trend analysis reveals consistent sales and profit acceleration from September through December, signaling a critical window for Q3 inventory buildup.

Top Product & Regional Drivers: Phones ($330K) and Chairs ($328K) lead sub-category sales, while California (exceeding $400K) and New York anchor geographic revenue.

Streamlit Dashboard Pages
Sales Dashboard (Overview): Features 8 live KPI cards, a dual-axis Monthly Sales & Profit combo chart, a US State Choropleth sales map, Top Sub-Categories bar chart, and a Segment/Category profitability matrix.

Product & Discount Analytics: Evaluates profit-versus-discount correlations, sub-category margins, and loss-making products requiring pricing review.

Customer & Regional Deep-Dive: Breaks down customer segment revenue, order frequency distributions, and top-performing states and cities.

Data Cleaning, Insights & SQL: Houses an interactive SQLite Query Runner (database/sales.db) to inspect and run .sql files live, alongside the raw data quality report and automated business recommendations.

Dashboard Screenshots
1. Executive Overview & Live KPI Cards
Real-time KPI scorecard tracking $2.30M Revenue, $286.4K Profit, 12.47% Margin, $458.61 AOV, 5,009 Orders, 37,873 Units Sold, 793 Customers, and 98.49% Repeat Rate.

2. Visual Analytics Matrix (Trends, Geo-Map & Sub-Categories)
Interactive monthly revenue/profit trends, state-level choropleth distribution, top sub-category comparisons, and segment profitability tables.

3. Interactive SQLite Query Runner
Select modular .sql scripts (customer_analysis.sql, sales_analysis.sql, product_analysis.sql), review the SQL queries, and execute them directly against database/sales.db.
superstore-sales-analytics/
│
├── app.py                        # Main Streamlit dashboard application
├── requirements.txt              # Python dependencies
├── README.md                     # Project documentation
├── .gitignore                    # Ignored files and cache directories
│
├── data/
│   ├── raw/                      # Raw Superstore CSV/Excel dataset
│   └── processed/                # Cleaned output dataset
│
├── database/
│   └── sales.db                  # Normalized SQLite relational database
│
├── modules/
│   ├── __init__.py               # Package initializer
│   ├── data_loader.py            # Dataset ingestion and upload handler
│   ├── data_cleaning.py          # Quality report, cleaning, and derived columns
│   ├── database.py               # SQLite schema creation and data loading
│   ├── sql_queries.py            # SQL file parser and query runner
│   ├── kpi_calculations.py       # Dynamic calculation of 8 KPIs
│   ├── visualizations.py         # Interactive Plotly charts and maps
│   └── business_insights.py      # Rule-based automated insights & recommendations
│
├── sql/
│   ├── sales_analysis.sql        # Revenue, profit, MoM growth, and regional queries
│   ├── product_analysis.sql      # Top products, category margins, and discount queries
│   └── customer_analysis.sql     # Repeat buyers, purchase frequency, and segment queries
│
└── assets/
    ├── style.css                 # Power BI-inspired dark navy dashboard styling
    ├── verview_kpis.png.jpeg     # Screenshot 1: Executive KPI cards
    ├── charts_matrix.png.jpeg    # Screenshot 2: Interactive charts & US map
    └── sql_runner.png.jpeg       # Screenshot 3: SQLite Query Runner
    ## Future Enhancements

* **Time-Series Sales Forecasting:** Integrate **Prophet** or **SARIMA** models to forecast monthly revenue and seasonal Q4 demand spikes, helping inventory teams plan stock levels ahead of peak months.
* **Discount Optimization & Margin Simulator:** Build an interactive "What-If" pricing slider inside the dashboard so business managers can simulate how capping discounts at 15%–20% impacts net profit across low-margin sub-categories like Tables and Bookcases.
* **RFM Customer Segmentation & Churn Alerts:** Expand the customer module with automated **Recency, Frequency, and Monetary (RFM)** scoring to flag high-value buyers at risk of churning and trigger targeted retention campaigns.
* **Automated Executive Report Exports:** Add one-click generation of formatted **PDF and Excel executive summaries** containing filtered KPI cards, Plotly chart snapshots, and rule-based recommendations.
* **Cloud Data Warehouse Migration:** Upgrade storage from local SQLite (`sales.db`) to a cloud-hosted **PostgreSQL** or **Snowflake** database with scheduled ETL pipelines for multi-user enterprise deployment.
* **Natural Language to SQL Assistant:** Integrate a lightweight LLM query layer allowing non-technical stakeholders to ask plain-English business questions and automatically generate and run SQLite queries.

---

## References

1. **Primary Dataset:** Tableau & Kaggle Superstore Retail Sales Dataset (`Sample - Superstore.csv`) — https://www.kaggle.com/datasets/vivek468/superstore-dataset-final
2. **Streamlit Documentation:** Open-Source Python Framework for Interactive Data Applications — https://docs.streamlit.io/
3. **Plotly Python Graphing Library:** Interactive Charts, Dual-Axis Plots, and Choropleth Maps — https://plotly.com/python/
4. **SQLite Documentation:** Relational Database Engine, Indexing, and SQL Window Functions — https://www.sqlite.org/docs.html
5. **Pandas Documentation:** Data Cleaning, Grouping, and Time-Series Manipulation in Python — https://pandas.pydata.org/docs/
6. **NumPy Documentation:** Numerical Computing and Vectorized Financial Calculations — https://numpy.org/doc/