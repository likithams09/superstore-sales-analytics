import pandas as pd


def get_monthly_trends(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby(["Order_Year", "Order_Month", "Order_Year_Month"], as_index=False)
        .agg(
            Revenue=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("Order ID", "nunique"),
            Quantity=("Quantity", "sum"),
        )
        .sort_values(["Order_Year", "Order_Month"])
    )


def get_top_products(df: pd.DataFrame, n: int = 10, ascending: bool = False) -> pd.DataFrame:
    return (
        df.groupby(["Product Name", "Category", "Sub-Category"], as_index=False)
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Quantity=("Quantity", "sum"),
            Avg_Discount=("Discount", "mean"),
        )
        .sort_values("Sales", ascending=ascending)
        .head(n)
    )


def get_loss_making_products(df: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    prod = (
        df.groupby(["Product Name", "Category", "Sub-Category"], as_index=False)
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Avg_Discount=("Discount", "mean"),
        )
    )
    return prod[prod["Profit"] < 0].sort_values("Profit", ascending=True).head(n)


def get_top_cities(df: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    return (
        df.groupby(["City", "State", "Region"], as_index=False)
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("Order ID", "nunique"),
        )
        .sort_values("Sales", ascending=False)
        .head(n)
    )


def get_region_performance(df: pd.DataFrame) -> pd.DataFrame:
    reg = (
        df.groupby("Region", as_index=False)
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("Order ID", "nunique"),
            Customers=("Customer ID", "nunique"),
        )
        .sort_values("Sales", ascending=False)
    )
    reg["Profit_Margin_Pct"] = (reg["Profit"] / reg["Sales"] * 100.0).round(2)
    return reg


def get_category_performance(df: pd.DataFrame) -> pd.DataFrame:
    cat = (
        df.groupby("Category", as_index=False)
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Quantity=("Quantity", "sum"),
        )
        .sort_values("Sales", ascending=False)
    )
    cat["Profit_Margin_Pct"] = (cat["Profit"] / cat["Sales"] * 100.0).round(2)
    return cat


def get_subcategory_performance(df: pd.DataFrame) -> pd.DataFrame:
    sub = (
        df.groupby(["Category", "Sub-Category"], as_index=False)
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Avg_Discount=("Discount", "mean"),
        )
        .sort_values("Profit", ascending=False)
    )
    sub["Avg_Discount_Pct"] = (sub["Avg_Discount"] * 100.0).round(2)
    return sub


def get_segment_analysis(df: pd.DataFrame) -> pd.DataFrame:
    seg = (
        df.groupby("Segment", as_index=False)
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("Order ID", "nunique"),
            Customers=("Customer ID", "nunique"),
        )
        .sort_values("Sales", ascending=False)
    )
    seg["AOV"] = (seg["Sales"] / seg["Orders"]).round(2)
    return seg


def get_customer_frequency_distribution(df: pd.DataFrame) -> pd.DataFrame:
    cust_orders = df.groupby("Customer ID", as_index=False).agg(Order_Count=("Order ID", "nunique"))
    dist = (
        cust_orders.groupby("Order_Count", as_index=False)
        .agg(Customers=("Customer ID", "count"))
        .sort_values("Order_Count")
    )
    return dist


def get_return_analysis(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    by_region = (
        df.groupby("Region", as_index=False)
        .agg(
            Total_Orders=("Order ID", "nunique"),
            Returned_Orders=("Order ID", lambda s: s[df.loc[s.index, "Returned"] == "Yes"].nunique()),
        )
    )
    by_region["Return_Rate_Pct"] = (by_region["Returned_Orders"] / by_region["Total_Orders"] * 100.0).round(2)

    by_category = (
        df.groupby("Category", as_index=False)
        .agg(
            Total_Orders=("Order ID", "nunique"),
            Returned_Orders=("Order ID", lambda s: s[df.loc[s.index, "Returned"] == "Yes"].nunique()),
        )
    )
    by_category["Return_Rate_Pct"] = (by_category["Returned_Orders"] / by_category["Total_Orders"] * 100.0).round(2)
    return by_region, by_category