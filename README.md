# Superstore Retail Sales Analytics Platform

An end-to-end retail business intelligence and data analytics solution built with Python, Pandas, SQLite, Plotly, and Streamlit. The platform ingests raw retail order records, executes automated data cleaning and quality validation, normalizes transactions into a relational SQLite database, and renders a dark-themed Power BI-style interactive dashboard.

## Key Features

- **Automated ETL & Data Quality Pipeline (`modules/data_loader.py`, `modules/data_cleaning.py`):** Handles multi-encoding CSV/Excel ingestion, exact row deduplication (10,800 raw rows to 9,994 clean records), date parsing, shipping lead-time calculation, and IQR statistical outlier flagging.
- **Normalized SQLite Warehouse (`modules/database.py`, `sql/`):** Builds a 3-table relational schema (`orders`, `customers`, `products`) in `database/sales.db` with 12 reusable analytical SQL queries covering monthly trends, regional revenue share, product profitability, and repeat customer cohorts.
- **Power BI-Style Executive Dashboard (`app.py`, `modules/visualizations.py`, `assets/style.css`):**
  - Interactive top slicers for `Year`, `Category`, `Region`, and `Segment`.
  - 8 dynamic KPI callout cards with YoY growth tracking.
  - Dual-axis monthly `Sales & Profit` combo chart, interactive US state choropleth map, clustered sub-category bar chart, and a `Segment x Category` matrix table with inline trend sparklines.
- **Automated Business Insights (`modules/business_insights.py`):** Dynamically generates plain-English findings and strategic recommendations based on active filter selections.

## Dashboard Preview

### Executive Overview & KPI Callouts

![Sales Analytics Dashboard](assets/charts_matrix.png.jpeg)


### Interactive Charts & Segment Trend Matrix
![Charts and Trend Matrix](assets/charts_matrix.png.jpeg)

### SQLite Relational Query Runner
![SQLite Query Runner](assets/sql_runner.png.jpeg)

## Project Structure

```text
superstore_analytics/
├── app.py                        # Main Streamlit multi-page BI dashboard
├── requirements.txt              # Python package dependencies
├── .gitignore                    # Excludes .venv, local DB, and cache files
├── assets/
│   ├── style.css                 # Custom Power BI dark theme styling
│   ├── overview_kpis.png         # Dashboard screenshot 1
│   ├── charts_matrix.png         # Dashboard screenshot 2
│   └── sql_runner.png            # Dashboard screenshot 3
├── data/
│   ├── raw/                      # Original Superstore dataset
│   └── processed/                # Cleaned CSV output
├── database/
│   └── sales.db                  # Auto-generated SQLite database
├── modules/
│   ├── data_loader.py            # CSV/Excel loader with fallback generator
│   ├── data_cleaning.py          # Deduplication, feature engineering & IQR checks
│   ├── database.py               # SQLite schema builder & SQL query parser
│   ├── kpi_calculations.py       # Dynamic KPI computation engine
│   ├── data_analysis.py          # Product, city, and discount aggregations
│   ├── visualizations.py         # Dark-mode Plotly charts & US choropleth map
│   └── business_insights.py      # Rule-based insight & recommendation generator
└── sql/
    ├── sales_analysis.sql        # Revenue, profit, monthly & regional queries
    ├── product_analysis.sql      # Top products, sub-categories & returns
    └── customer_analysis.sql     # Repeat buyers, order frequency & AOV
