from pathlib import Path
import pandas as pd
import streamlit as st

from modules.data_loader import load_raw_dataset
from modules.data_cleaning import inspect_data_quality, clean_dataset
from modules.database import build_sqlite_database, run_sql_query, parse_named_sql_files
from modules.kpi_calculations import calculate_kpis
from modules import data_analysis as da
from modules import visualizations as viz
from modules.business_insights import generate_dynamic_insights

st.set_page_config(page_title="Sales Dashboard | Power BI Style", layout="wide")


def load_css():
    css_path = Path("assets/style.css")
    if css_path.exists():
        st.markdown(f"<style>{css_path.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)


def fmt_currency(val: float) -> str:
    if abs(val) >= 1_000_000:
        return f"${val / 1_000_000:.2f}M"
    if abs(val) >= 1_000:
        return f"${val / 1_000:.1f}K"
    return f"${val:,.0f}"


@st.cache_data(show_spinner=False)
def prepare_pipeline(file_bytes: bytes | None, file_name: str | None):
    class _MemUpload:
        def __init__(self, b: bytes, n: str):
            self._b = b
            self.name = n

        def read(self, *args):
            return self._b

        def seek(self, pos):
            pass

    upload_obj = _MemUpload(file_bytes, file_name) if file_bytes and file_name else None
    raw_df, source_type, source_label = load_raw_dataset(upload_obj)
    quality_report = inspect_data_quality(raw_df)
    cleaned_df, clean_summary = clean_dataset(raw_df)
    build_sqlite_database(cleaned_df)
    return cleaned_df, quality_report, clean_summary, source_type, source_label


def pbi_kpi(title: str, value: str, sub: str, delta_pct: float | None = None):
    if delta_pct is not None:
        arrow = "▲" if delta_pct >= 0 else "▼"
        cls = "pbi-kpi-delta-pos" if delta_pct >= 0 else "pbi-kpi-delta-neg"
        sub_html = f'<div class="{cls}">{arrow} {abs(delta_pct):.1f}% YoY Growth</div>'
    else:
        sub_html = f'<div class="pbi-kpi-sub">{sub}</div>'

    st.markdown(
        f"""
        <div class="pbi-kpi-card">
            <div class="pbi-kpi-title">{title}</div>
            <div class="pbi-kpi-number">{value}</div>
            {sub_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def build_pbi_matrix(df: pd.DataFrame) -> pd.DataFrame:
    """Creates Power BI Segment x Category Matrix Table with Monthly Sparkline Array."""
    matrix = (
        df.groupby(["Segment", "Category"], as_index=False)
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("Order ID", "nunique"),
        )
        .sort_values(["Segment", "Sales"], ascending=[True, False])
    )
    matrix["Margin (%)"] = ((matrix["Profit"] / matrix["Sales"]) * 100).round(1)

    spark_data = (
        df.groupby(["Segment", "Category", "Order_Month"])["Sales"]
        .sum()
        .reset_index()
        .sort_values("Order_Month")
    )
    spark_map = (
        spark_data.groupby(["Segment", "Category"])["Sales"]
        .apply(list)
        .to_dict()
    )
    matrix["Monthly Trend"] = matrix.apply(
        lambda r: spark_map.get((r["Segment"], r["Category"]), []), axis=1
    )
    return matrix


def main():
    load_css()

    # Sidebar: Dataset Upload & Page Switcher
    st.sidebar.title("Power BI Workspace")
    page = st.sidebar.radio(
        "Report Pages",
        [
            "Sales Dashboard (Overview)",
            "Product & Discount Analytics",
            "Customer & Regional Deep-Dive",
            "Data Cleaning, Insights & SQL",
        ],
    )
    st.sidebar.markdown("---")
    uploaded_file = st.sidebar.file_uploader("Upload Superstore CSV/Excel", type=["csv", "xlsx", "xls"])
    file_bytes = uploaded_file.getvalue() if uploaded_file else None
    file_name = uploaded_file.name if uploaded_file else None

    df, quality_report, clean_summary, source_type, source_label = prepare_pipeline(file_bytes, file_name)
    has_returns = clean_summary["has_returns"]

    # Power BI Top Title Banner
    st.markdown(
        f"""
        <div class="pbi-banner">
            <h2>SALES DASHBOARD</h2>
            <span class="pbi-source">{source_type} DATA: {source_label.split('(')[0].strip()}</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Power BI Top Slicer Bar (Year | Category | Region | Segment)
    s1, s2, s3, s4 = st.columns(4)
    years = ["All"] + [str(y) for y in sorted(df["Order_Year"].unique().tolist())]
    categories = ["All"] + sorted(df["Category"].unique().tolist())
    regions = ["All"] + sorted(df["Region"].unique().tolist())
    segments = ["All"] + sorted(df["Segment"].unique().tolist())

    with s1:
        sel_year = st.selectbox("Year", years, index=0)
    with s2:
        sel_cat = st.selectbox("Category", categories, index=0)
    with s3:
        sel_reg = st.selectbox("Region", regions, index=0)
    with s4:
        sel_seg = st.selectbox("Segment", segments, index=0)

    # Filter dataset based on Power BI slicers
    filtered = df.copy()
    if sel_year != "All":
        filtered = filtered[filtered["Order_Year"] == int(sel_year)]
    if sel_cat != "All":
        filtered = filtered[filtered["Category"] == sel_cat]
    if sel_reg != "All":
        filtered = filtered[filtered["Region"] == sel_reg]
    if sel_seg != "All":
        filtered = filtered[filtered["Segment"] == sel_seg]

    if filtered.empty:
        st.warning("No records match the selected slicer combination.")
        st.stop()

    kpis = calculate_kpis(filtered, has_returns=has_returns)

    # Compute YoY Sales Growth if multiple years exist in scope
    yoy_growth = None
    avail_years = sorted(filtered["Order_Year"].unique().tolist())
    if len(avail_years) >= 2:
        latest_y, prev_y = avail_years[-1], avail_years[-2]
        s_latest = filtered[filtered["Order_Year"] == latest_y]["Sales"].sum()
        s_prev = filtered[filtered["Order_Year"] == prev_y]["Sales"].sum()
        if s_prev > 0:
            yoy_growth = ((s_latest - s_prev) / s_prev) * 100.0

    # ==================== PAGE 1: POWER BI SALES DASHBOARD ====================
    if page == "Sales Dashboard (Overview)":
        # Row 1: 4 Primary Financial & Volume KPIs
        k1, k2, k3, k4 = st.columns(4)
        with k1:
            pbi_kpi("Total Revenue", fmt_currency(kpis["total_revenue"]), "Gross realized sales", delta_pct=yoy_growth)
        with k2:
            pbi_kpi("Total Profit", fmt_currency(kpis["total_profit"]), f"Net earnings across {kpis['total_orders']:,} orders")
        with k3:
            pbi_kpi("Profit Margin", f"{kpis['profit_margin_pct']:.2f}%", "Net profit / total sales")
        with k4:
            pbi_kpi("Average Order Value", f"${kpis['avg_order_value']:,.2f}", "Revenue per distinct order")

        st.markdown("<div style='height: 0.45rem;'></div>", unsafe_allow_html=True)

        # Row 2: 4 Operational & Customer KPIs
        k5, k6, k7, k8 = st.columns(4)
        with k5:
            pbi_kpi("Total Orders", f"{kpis['total_orders']:,}", f"{filtered['City'].nunique():,} active cities")
        with k6:
            pbi_kpi("Total Quantity Sold", f"{kpis['total_quantity']:,}", "Total units shipped")
        with k7:
            pbi_kpi("Total Customers", f"{kpis['total_customers']:,}", "Unique active buyers")
        with k8:
            if has_returns:
                pbi_kpi(
                    "Repeat / Return Rate",
                    f"{kpis['repeat_customer_rate']:.1f}% / {kpis['return_rate_pct']:.1f}%",
                    "Repeat buyers vs. returns",
                )
            else:
                pbi_kpi("Repeat Customer Rate", f"{kpis['repeat_customer_rate']:.2f}%", "Customers with 2+ orders")

        st.markdown("<div style='height: 0.6rem;'></div>", unsafe_allow_html=True)

        # Middle Row: Sales & Profit by Month (Combo) + Sales by Region/State Map
        mid_left, mid_right = st.columns([1.15, 1])
        with mid_left:
            st.plotly_chart(viz.plot_pbi_sales_profit_combo(filtered), use_container_width=True)
        with mid_right:
            st.plotly_chart(viz.plot_pbi_usa_region_map(filtered), use_container_width=True)

        # Bottom Row: Top Sub-Categories by Sales & Profit + Segment, Category & Profit Matrix with Sparklines
        bot_left, bot_right = st.columns([1.05, 1.15])
        with bot_left:
            st.plotly_chart(viz.plot_pbi_subcategories(filtered), use_container_width=True)
        with bot_right:
            st.markdown('<div class="pbi-card-header">Segment, Category & Profit Analysis</div>', unsafe_allow_html=True)
            matrix_df = build_pbi_matrix(filtered)
            st.dataframe(
                matrix_df,
                use_container_width=True,
                height=282,
                hide_index=True,
                column_config={
                    "Sales": st.column_config.NumberColumn("Sales", format="$%,.0f"),
                    "Profit": st.column_config.NumberColumn("Profit", format="$%,.0f"),
                    "Margin (%)": st.column_config.ProgressColumn("Margin %", min_value=-20, max_value=50, format="%.1f%%"),
                    "Monthly Trend": st.column_config.LineChartColumn("Monthly Trend"),
                },
            )

    # ==================== PAGE 2: PRODUCT & DISCOUNT ANALYTICS ====================
    elif page == "Product & Discount Analytics":
        c1, c2 = st.columns(2)
        with c1:
            st.plotly_chart(viz.plot_pbi_donut(filtered, "Category", "Sales Share by Category"), use_container_width=True)
        with c2:
            st.plotly_chart(viz.plot_pbi_profit_vs_discount(filtered), use_container_width=True)

        st.subheader("Top 10 Best-Selling Products")
        st.dataframe(da.get_top_products(filtered, n=10), use_container_width=True, hide_index=True)

        st.subheader("Loss-Making Products")
        st.dataframe(da.get_loss_making_products(filtered, n=10), use_container_width=True, hide_index=True)

    # ==================== PAGE 3: CUSTOMER & REGIONAL DEEP-DIVE ====================
    elif page == "Customer & Regional Deep-Dive":
        c1, c2 = st.columns(2)
        with c1:
            st.plotly_chart(viz.plot_pbi_donut(filtered, "Segment", "Sales by Customer Segment"), use_container_width=True)
        with c2:
            st.plotly_chart(viz.plot_pbi_donut(filtered, "Region", "Sales by Region"), use_container_width=True)

        st.subheader("Top 10 Cities by Sales")
        st.dataframe(da.get_top_cities(filtered, n=10), use_container_width=True, hide_index=True)

    # ==================== PAGE 4: DATA CLEANING, INSIGHTS & SQL ====================
    elif page == "Data Cleaning, Insights & SQL":
        q1, q2, q3, q4 = st.columns(4)
        with q1:
            pbi_kpi("Raw Rows", f"{quality_report['rows']:,}", "Original CSV records")
        with q2:
            pbi_kpi("Cleaned Rows", f"{clean_summary['cleaned_rows']:,}", "Saved to data/processed/")
        with q3:
            pbi_kpi("Duplicates Dropped", f"{clean_summary['duplicates_removed']:,}", "Exact row deduplication")
        with q4:
            pbi_kpi("Outliers Flagged", f"{clean_summary['outliers_flagged']:,}", "IQR statistical flag")

        st.markdown("<div style='height: 0.6rem;'></div>", unsafe_allow_html=True)
        insights, recs = generate_dynamic_insights(filtered, kpis, has_returns=has_returns)
        col_i, col_r = st.columns(2)
        with col_i:
            st.subheader("Automated Business Insights")
            for item in insights:
                st.markdown(f'<div class="insight-box">{item}</div>', unsafe_allow_html=True)
        with col_r:
            st.subheader("Strategic Recommendations")
            for rec in recs:
                st.markdown(f'<div class="rec-box">{rec}</div>', unsafe_allow_html=True)

        st.markdown("---")
        st.subheader("SQLite Query Runner (database/sales.db)")
        catalog = parse_named_sql_files()
        if catalog:
            f_sel = st.selectbox("SQL File", list(catalog.keys()))
            q_sel = st.selectbox("Analytical Query", list(catalog[f_sel].keys()))
            sql_code = catalog[f_sel][q_sel]
            st.code(sql_code, language="sql")
            st.dataframe(run_sql_query(sql_code), use_container_width=True, hide_index=True)


if __name__ == "__main__":
    main()