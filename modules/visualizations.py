import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

PBI_CARD = "#162238"
PBI_GRID = "#22304A"
PBI_TEXT = "#E2E8F0"
PBI_GOLD = "#F2C811"
PBI_BLUE = "#3B82F6"
PBI_CYAN = "#38BDF8"
PBI_TEAL = "#14B8A6"

STATE_TO_CODE = {
    "Alabama": "AL", "Alaska": "AK", "Arizona": "AZ", "Arkansas": "AR", "California": "CA",
    "Colorado": "CO", "Connecticut": "CT", "Delaware": "DE", "District Of Columbia": "DC",
    "Florida": "FL", "Georgia": "GA", "Hawaii": "HI", "Idaho": "ID", "Illinois": "IL",
    "Indiana": "IN", "Iowa": "IA", "Kansas": "KS", "Kentucky": "KY", "Louisiana": "LA",
    "Maine": "ME", "Maryland": "MD", "Massachusetts": "MA", "Michigan": "MI", "Minnesota": "MN",
    "Mississippi": "MS", "Missouri": "MO", "Montana": "MT", "Nebraska": "NE", "Nevada": "NV",
    "New Hampshire": "NH", "New Jersey": "NJ", "New Mexico": "NM", "New York": "NY",
    "North Carolina": "NC", "North Dakota": "ND", "Ohio": "OH", "Oklahoma": "OK", "Oregon": "OR",
    "Pennsylvania": "PA", "Rhode Island": "RI", "South Carolina": "SC", "South Dakota": "SD",
    "Tennessee": "TN", "Texas": "TX", "Utah": "UT", "Vermont": "VT", "Virginia": "VA",
    "Washington": "WA", "West Virginia": "WV", "Wisconsin": "WI", "Wyoming": "WY",
}

MONTH_ORDER = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def _apply_pbi_layout(fig: go.Figure, title: str, height: int = 310) -> go.Figure:
    fig.update_layout(
        title=dict(text=title, x=0.02, xanchor="left", font=dict(size=13, color="#F8FAFC")),
        paper_bgcolor=PBI_CARD,
        plot_bgcolor=PBI_CARD,
        font=dict(color=PBI_TEXT, size=11),
        height=height,
        margin=dict(l=16, r=16, t=42, b=18),
        legend=dict(orientation="h", yanchor="bottom", y=1.01, xanchor="right", x=1.0, font=dict(size=10)),
    )
    fig.update_xaxes(showgrid=False, linecolor="#334155", tickfont=dict(color="#94A3B8"))
    fig.update_yaxes(gridcolor=PBI_GRID, linecolor="#334155", tickfont=dict(color="#94A3B8"))
    return fig


def plot_pbi_sales_profit_combo(df: pd.DataFrame) -> go.Figure:
    """Power BI Combo Visual: Monthly Sales Bars + Profit Line Overlay."""
    monthly = (
        df.groupby(["Order_Month", "Order_Month_Name"], as_index=False)
        .agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"))
        .sort_values("Order_Month")
    )

    fig = go.Figure()
    fig.add_trace(
        go.Bar(
            x=monthly["Order_Month_Name"],
            y=monthly["Sales"],
            name="Sales ($)",
            marker_color=PBI_BLUE,
            opacity=0.9,
        )
    )
    fig.add_trace(
        go.Scatter(
            x=monthly["Order_Month_Name"],
            y=monthly["Profit"],
            name="Profit ($)",
            mode="lines+markers",
            line=dict(color=PBI_GOLD, width=2.8),
            marker=dict(size=7, color=PBI_GOLD),
            yaxis="y2",
        )
    )

    fig.update_layout(
        yaxis=dict(title="Sales ($)", gridcolor=PBI_GRID, tickfont=dict(color="#94A3B8")),
        yaxis2=dict(
            title="Profit ($)",
            overlaying="y",
            side="right",
            showgrid=False,
            tickfont=dict(color=PBI_GOLD),
        ),
    )
    return _apply_pbi_layout(fig, "Sales & Profit by Month", height=315)


def plot_pbi_usa_region_map(df: pd.DataFrame) -> go.Figure:
    """Power BI Choropleth Map: Sales & Profit Margin by State."""
    state_df = (
        df.groupby(["State", "Region"], as_index=False)
        .agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"))
    )
    state_df["Code"] = state_df["State"].map(STATE_TO_CODE)
    state_df["Margin (%)"] = ((state_df["Profit"] / state_df["Sales"]) * 100).round(1)

    fig = px.choropleth(
        state_df,
        locations="Code",
        locationmode="USA-states",
        color="Sales",
        scope="usa",
        hover_name="State",
        hover_data={"Code": False, "Region": True, "Sales": ":$,.0f", "Profit": ":$,.0f", "Margin (%)": True},
        color_continuous_scale=["#1E3A8A", "#2563EB", "#38BDF8", "#F2C811"],
    )
    fig.update_layout(
        title=dict(text="Sales by State & Region", x=0.02, xanchor="left", font=dict(size=13, color="#F8FAFC")),
        paper_bgcolor=PBI_CARD,
        plot_bgcolor=PBI_CARD,
        geo=dict(bgcolor=PBI_CARD, lakecolor=PBI_CARD, landcolor="#1E293B", subunitcolor="#334155"),
        coloraxis_colorbar=dict(title="Sales", thickness=10, len=0.75, tickfont=dict(color="#94A3B8", size=9)),
        height=315,
        margin=dict(l=8, r=8, t=38, b=8),
    )
    return fig


def plot_pbi_subcategories(df: pd.DataFrame) -> go.Figure:
    """Power BI Clustered Horizontal Bar: Top Sub-Categories by Sales & Profit."""
    sub = (
        df.groupby("Sub-Category", as_index=False)
        .agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"))
        .sort_values("Sales", ascending=True)
        .tail(10)
    )
    fig = go.Figure()
    fig.add_trace(
        go.Bar(
            y=sub["Sub-Category"],
            x=sub["Sales"],
            name="Sales",
            orientation="h",
            marker_color=PBI_BLUE,
            text=sub["Sales"].apply(lambda v: f"${v/1000:.1f}K"),
            textposition="outside",
            textfont=dict(size=10, color="#CBD5E1"),
        )
    )
    fig.add_trace(
        go.Bar(
            y=sub["Sub-Category"],
            x=sub["Profit"],
            name="Profit",
            orientation="h",
            marker_color=PBI_GOLD,
        )
    )
    fig.update_layout(barmode="group")
    fig.update_xaxes(title="")
    fig.update_yaxes(title="")
    return _apply_pbi_layout(fig, "Top Sub-Categories by Sales & Profit", height=320)


def plot_pbi_donut(df: pd.DataFrame, dim: str, title: str) -> go.Figure:
    grouped = df.groupby(dim, as_index=False)["Sales"].sum()
    fig = px.pie(
        grouped,
        names=dim,
        values="Sales",
        hole=0.60,
        color_discrete_sequence=[PBI_BLUE, PBI_GOLD, PBI_TEAL, "#818CF8"],
    )
    fig.update_traces(
        textposition="outside",
        textinfo="label+percent",
        textfont=dict(size=10, color="#E2E8F0"),
        marker=dict(line=dict(color=PBI_CARD, width=2)),
    )
    fig.update_layout(
        title=dict(text=title, x=0.02, xanchor="left", font=dict(size=13, color="#F8FAFC")),
        paper_bgcolor=PBI_CARD,
        showlegend=False,
        height=280,
        margin=dict(l=16, r=16, t=38, b=16),
    )
    return fig


def plot_pbi_profit_vs_discount(df: pd.DataFrame) -> go.Figure:
    binned = df.copy()
    binned["Discount (%)"] = (binned["Discount"] * 100).round(0)
    summary = (
        binned.groupby("Discount (%)", as_index=False)
        .agg(Avg_Profit=("Profit", "mean"))
        .sort_values("Discount (%)")
    )
    fig = px.bar(
        summary,
        x="Discount (%)",
        y="Avg_Profit",
        color="Avg_Profit",
        color_continuous_scale=["#EF4444", PBI_CYAN, "#22C55E"],
    )
    return _apply_pbi_layout(fig, "Profit Impact by Discount Tier (%)", height=300)