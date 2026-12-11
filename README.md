# Retail & E-Commerce Sales Analytics Dashboard

[GitHub Repository](https://github.com/likithams09/superstore-sales-analytics) | [Live Dashboard](<YOUR_STREAMLIT_APP_URL>)

---

## Project Overview

This project is an end-to-end retail data analytics solution built to clean, store, query, and visualize Superstore sales data. Instead of relying on static spreadsheets, the system processes raw order records through an automated Python cleaning pipeline, loads normalized tables into a relational SQLite database, executes analytical SQL queries, and presents interactive charts and data-driven business insights inside a Power BI-inspired Streamlit web dashboard.

---

## Live Project Links

* **GitHub Repository:** https://github.com/likithams09/superstore-sales-analytics
* **Live Dashboard:** `<YOUR_STREAMLIT_APP_URL>` *(Deploy via Streamlit Community Cloud and paste your link here)*

---

## Project Objectives

* Automate data quality checks, duplicate removal, missing value handling, and feature engineering on raw retail sales files.
* Design a normalized SQLite database (`sales.db`) separating customer, product, and transaction records.
* Write modular SQL queries using joins, aggregations, subqueries, and window functions to evaluate revenue, profit, and customer retention.
* Build an interactive, multi-page Streamlit dashboard with dynamic filters, 8 KPI cards, and Plotly visualizations.
* Automatically generate factual business insights and practical recommendations directly from filtered dataset metrics.

---

## Dataset Description

* **Primary Dataset:** Superstore Retail Sales Dataset (`Sample - Superstore.csv` — 9,994 records across 5,009 distinct orders and 793 unique customers).
* **Custom Upload Support:** Supports direct CSV and Excel uploads (up to 200MB) from the sidebar workspace.
* **Key Fields Analyzed:**
  * **Order Details:** `Order ID`, `Order Date`, `Ship Date`, `Shipping Days`
  * **Customer Details:** `Customer ID`, `Customer Name`, `Segment` (Consumer, Corporate, Home Office)
  * **Geography:** `Region`, `State`, `City` (531 active cities)
  * **Product Catalog:** `Category`, `Sub-Category`, `Product Name`
  * **Financials:** `Sales`, `Quantity`, `Discount`, `Profit`, `Profit Margin (%)`

---

## Technologies Used

* **Programming Language:** Python 3.11+
* **Data Manipulation & Analysis:** Pandas, NumPy
* **Database & Querying:** SQLite3, SQL
* **Data Visualization:** Plotly Express, Matplotlib, Seaborn
* **Web Dashboard & Styling:** Streamlit, Custom CSS (Power BI Dark Navy Workspace Theme)
* **Version Control:** Git, GitHub

---

## Project Workflow

1. **Data Collection & Quality Audit:** Load raw CSV/Excel data and generate a data quality report checking missing cells, duplicate rows, and invalid sales values.
2. **Data Cleaning & Feature Engineering:** Standardize text formatting, parse dates, remove duplicates, compute derived metrics (`Order Month`, `Profit Margin (%)`, `Shipping Days`), and save the clean file to `data/processed/`.
3. **Database Normalization:** Load cleaned records into relational SQLite tables (`customers`, `products`, and `orders` / `sales_transactions`).
4. **SQL & Python Analysis:** Execute pre-built SQL queries from `.sql` files and compute 8 core business KPIs dynamically.
5. **Interactive Visualization & Insights:** Render filtered Plotly charts, choropleth maps, and automated recommendations in Streamlit.

---

## Machine Learning & Predictive Modeling *(Planned Extension)*

* **Problem Statement:** Predicting order loss risk or customer churn likelihood based on discount rates, shipping delays, product sub-category, and order frequency.
* **Tuned Model Comparison:**

| Model | Accuracy | Precision | Recall | F1-Score |
| :--- | :--- | :--- | :--- | :--- |
| Logistic Regression | *Planned* | *Planned* | *Planned* | *Planned* |
| Decision Tree Classifier | *Planned* | *Planned* | *Planned* | *Planned* |
| **Tuned Random Forest** | *Planned* | *Planned* | *Planned* | *Planned* |

* **Selected Model: Tuned Random Forest** — Planned for future integration to handle mixed categorical and numerical retail features without overfitting, providing feature importance scores across Discount Rate, Sub-Category, and Shipping Days.

---

## Customer & Profitability Risk Segmentation

Transactions and customers are segmented based on ordering frequency and discount exposure:

* **High-Value Repeat Customers:** 98.49% of active buyers placed 2 or more distinct orders, driving recurring revenue ($2.30M total) and strong lifetime value.
* **Single-Order Buyers:** One-time purchasers targeted for retention and loyalty incentives.
* **Margin-Erosion Risk Orders:** Transactions carrying heavy promotional discounts, particularly in Furniture sub-categories (such as Tables and Bookcases), which frequently push line-item profit into negative territory.

---

## Key Risk Insights

* **Heavy Discounting Reduces Net Profit:** Higher discount tiers correlate negatively with line-item profit, turning high-revenue orders into net losses.
* **Category Margin Imbalance:** While Consumer Furniture generated $391,049 in sales across 917 orders, it yielded only $6,991 in profit compared to Consumer Technology ($406,400 sales and $70,798 profit).
* **Geographic Concentration Risk:** Sales are heavily concentrated in top states like California (over $400K) and New York, leaving several central and southern states under-penetrated.

---

## Business Insights

* **Strong Overall Financial Performance:** Across 5,009 unique orders and 37,873 units sold, the business achieved **$2.30M** in total revenue, **$286.4K** in net profit, a **12.47%** profit margin, and an Average Order Value (AOV) of **$458.61**.
* **Clear Q4 Seasonality Surge:** Monthly sales and profit trends show pronounced peaks from September through December, requiring proactive Q3 inventory stocking.
* **Top Product Drivers:** Technology and Office Supplies sub-categories—led by **Phones** ($330K), **Chairs** ($328K), **Storage** ($223.8K), and **Tables** ($207.0K)—generate the highest revenue volume.
* **High Customer Retention:** A **98.49%** repeat customer rate across 793 active customers demonstrates strong recurring B2B and consumer demand.

---

## Streamlit Dashboard

Designed as a **Power BI Workspace** in dark navy and blue, the dashboard includes interactive dropdown filters and four core analytical pages:

1. **Sales Dashboard (Overview):** 8 live KPI cards, Monthly Sales & Profit combo chart, US State Choropleth map, Top Sub-Categories bar chart, and Segment/Category profit matrix.
2. **Product & Discount Analytics:** Profit-vs-discount analysis, sub-category margins, and loss-making product tables.
3. **Customer & Regional Deep-Dive:** Customer segment behavior, purchase frequency, and city/state performance rankings.
4. **Data Cleaning, Insights & SQL:** Live SQLite Query Runner (`database/sales.db`), automated data quality audit, and business recommendations.

---

## Dashboard Screenshots

### 1. Executive Overview & Live KPI Cards
Displays the 8 core business KPIs ($2.30M Revenue, $286.4K Profit, 12.47% Margin, $458.61 AOV, 5,009 Orders, 37,873 Units Sold, 793 Customers, and 98.49% Repeat Rate) alongside interactive filter dropdowns.

![Executive Overview and KPI Cards](assets/verview_kpis.png.jpeg)

### 2. Visual Analytics Matrix (Trends, Geo-Map & Sub-Categories)
Combines monthly revenue and profit trends, state-by-state choropleth sales distribution, top sub-category comparisons, and segment profitability breakdowns.

![Visual Analytics Matrix](assets/charts_matrix.png.jpeg)

### 3. Interactive SQLite Query Runner
Allows users to select modular `.sql` files (`customer_analysis.sql`, `sales_analysis.sql`, `product_analysis.sql`), inspect the SQL syntax, and execute live queries directly against `database/sales.db`.

![SQLite Query Runner](assets/sql_runner.png.jpeg)

---

## Repository Structure

```text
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
    