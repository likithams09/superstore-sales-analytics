import pandas as pd


def calculate_kpis(df: pd.DataFrame, has_returns: bool = False) -> dict:
    """Computes core retail KPIs directly from the active (filtered) DataFrame."""
    if df.empty:
        return {
            "total_revenue": 0.0,
            "total_profit": 0.0,
            "total_orders": 0,
            "total_customers": 0,
            "avg_order_value": 0.0,
            "total_quantity": 0,
            "profit_margin_pct": 0.0,
            "repeat_customer_rate": 0.0,
            "return_rate_pct": 0.0,
        }

    total_revenue = float(df["Sales"].sum())
    total_profit = float(df["Profit"].sum())
    total_orders = int(df["Order ID"].nunique())
    total_customers = int(df["Customer ID"].nunique())
    total_quantity = int(df["Quantity"].sum())

    avg_order_value = total_revenue / total_orders if total_orders > 0 else 0.0
    profit_margin_pct = (total_profit / total_revenue * 100.0) if total_revenue > 0 else 0.0

    orders_per_customer = df.groupby("Customer ID")["Order ID"].nunique()
    repeat_customers = int((orders_per_customer > 1).sum())
    repeat_customer_rate = (repeat_customers / total_customers * 100.0) if total_customers > 0 else 0.0

    return_rate_pct = 0.0
    if has_returns and "Returned" in df.columns and total_orders > 0:
        returned_orders = int(df[df["Returned"] == "Yes"]["Order ID"].nunique())
        return_rate_pct = returned_orders / total_orders * 100.0

    return {
        "total_revenue": round(total_revenue, 2),
        "total_profit": round(total_profit, 2),
        "total_orders": total_orders,
        "total_customers": total_customers,
        "avg_order_value": round(avg_order_value, 2),
        "total_quantity": total_quantity,
        "profit_margin_pct": round(profit_margin_pct, 2),
        "repeat_customer_rate": round(repeat_customer_rate, 2),
        "return_rate_pct": round(return_rate_pct, 2),
    }