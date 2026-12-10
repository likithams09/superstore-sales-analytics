import pandas as pd


def generate_dynamic_insights(df: pd.DataFrame, kpis: dict, has_returns: bool = False) -> tuple[list[str], list[str]]:
    """
    Phase 6: Derives 8+ factual business insights and actionable recommendations
    strictly from the filtered DataFrame and computed KPIs.
    """
    if df.empty:
        return ["No records match the current filter selection."], ["Broaden filter criteria to generate recommendations."]

    insights = []
    recommendations = []

    # 1. Highest & Lowest Revenue Months
    monthly = df.groupby("Order_Year_Month", as_index=False).agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"))
    best_m = monthly.loc[monthly["Sales"].idxmax()]
    worst_m = monthly.loc[monthly["Sales"].idxmin()]
    insights.append(
        f"Peak Monthly Revenue: {best_m['Order_Year_Month']} generated the highest revenue at "
        f"${best_m['Sales']:,.2f} (Profit: ${best_m['Profit']:,.2f}), whereas {worst_m['Order_Year_Month']} "
        f"recorded the lowest revenue at ${worst_m['Sales']:,.2f}."
    )

    # 2. Top-Selling Product
    prod_sales = df.groupby("Product Name", as_index=False).agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"))
    top_p = prod_sales.loc[prod_sales["Sales"].idxmax()]
    insights.append(
        f"Top Revenue Product: '{top_p['Product Name']}' led all items with ${top_p['Sales']:,.2f} in sales "
        f"and ${top_p['Profit']:,.2f} in net profit."
    )

    # 3. Best Performing City
    city_sales = df.groupby(["City", "State"], as_index=False).agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"))
    top_c = city_sales.loc[city_sales["Sales"].idxmax()]
    insights.append(
        f"Top Performing City: {top_c['City']}, {top_c['State']} ranked first in revenue with "
        f"${top_c['Sales']:,.2f} in sales and ${top_c['Profit']:,.2f} in profit."
    )

    # 4. Most Profitable Category
    cat_perf = df.groupby("Category", as_index=False).agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"))
    cat_perf["Margin"] = (cat_perf["Profit"] / cat_perf["Sales"]) * 100.0
    best_cat = cat_perf.loc[cat_perf["Profit"].idxmax()]
    insights.append(
        f"Most Profitable Category: {best_cat['Category']} delivered the highest profit at "
        f"${best_cat['Profit']:,.2f} across ${best_cat['Sales']:,.2f} in sales ({best_cat['Margin']:.2f}% margin)."
    )

    # 5. Region Needing Improvement
    reg_perf = df.groupby("Region", as_index=False).agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"))
    reg_perf["Margin"] = (reg_perf["Profit"] / reg_perf["Sales"]) * 100.0
    weak_reg = reg_perf.loc[reg_perf["Profit"].idxmin()]
    best_reg = reg_perf.loc[reg_perf["Profit"].idxmax()]
    insights.append(
        f"Regional Performance Gap: {best_reg['Region']} led with ${best_reg['Profit']:,.2f} in profit, while "
        f"{weak_reg['Region']} lagged with ${weak_reg['Profit']:,.2f} in profit ({weak_reg['Margin']:.2f}% margin)."
    )

    # 6. Loss-Making Products & Sub-Categories
    loss_prods = prod_sales[prod_sales["Profit"] < 0].sort_values("Profit", ascending=True)
    if not loss_prods.empty:
        worst_p = loss_prods.iloc[0]
        total_loss = abs(float(loss_prods["Profit"].sum()))
        insights.append(
            f"Loss-Making SKUs: {len(loss_prods)} products generated net losses totaling ${total_loss:,.2f}. "
            f"The largest single loss came from '{worst_p['Product Name']}' (${worst_p['Profit']:,.2f})."
        )
    else:
        insights.append("Loss-Making SKUs: Zero products recorded a negative net profit under the active filters.")

    # 7. Discount vs. Profit Correlation
    corr = df["Discount"].corr(df["Profit"])
    discounted = df[df["Discount"] >= 0.20]
    undiscounted = df[df["Discount"] == 0]
    avg_disc_profit = discounted["Profit"].mean() if not discounted.empty else 0.0
    avg_nodisc_profit = undiscounted["Profit"].mean() if not undiscounted.empty else 0.0
    insights.append(
        f"Discount Impact on Margin: Discount and Profit show a correlation of r = {corr:.2f}. "
        f"Orders with >=20% discount averaged ${avg_disc_profit:,.2f} profit per line item compared to "
        f"${avg_nodisc_profit:,.2f} on full-price orders."
    )

    # 8. Repeat Customer Behavior
    insights.append(
        f"Customer Retention: {kpis['repeat_customer_rate']:.2f}% of active customers ({kpis['total_customers']:,} total) "
        f"placed more than one order, generating an overall Average Order Value of ${kpis['avg_order_value']:,.2f}."
    )

    # 9. Return Rate Insight (if available)
    if has_returns and "Returned" in df.columns:
        insights.append(
            f"Order Return Rate: {kpis['return_rate_pct']:.2f}% of distinct orders in the selected scope were returned."
        )

    # Data-Driven Actionable Recommendations
    if not loss_prods.empty and corr < 0:
        recommendations.append(
            f"Cap Promotional Discounts: Restrict discounts above 20% on loss-prone products such as "
            f"'{loss_prods.iloc[0]['Product Name']}' where heavy markdowns erode unit margins."
        )
    recommendations.append(
        f"Replicate Top Regional Playbook: Audit pricing, shipping lead times, and product mix in "
        f"{weak_reg['Region']} (${weak_reg['Profit']:,.2f} profit) against top-performing {best_reg['Region']}."
    )
    recommendations.append(
        f"Seasonal Inventory Scaling: Increase stock allocation and targeted campaigns 4–6 weeks ahead of "
        f"{best_m['Order_Year_Month']} seasonal demand peaks while running bundle offers during slower months like {worst_m['Order_Year_Month']}."
    )
    recommendations.append(
        f"Retention & AOV Expansion: Target the {100.0 - kpis['repeat_customer_rate']:.1f}% single-order customer cohort "
        f"with post-purchase loyalty incentives and bundle cross-sells in {best_cat['Category']}."
    )

    return insights, recommendations