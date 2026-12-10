-- 1. Total Revenue
SELECT ROUND(SUM(sales), 2) AS total_revenue
FROM orders;

-- 2. Total Profit
SELECT ROUND(SUM(profit), 2) AS total_profit
FROM orders;

-- 3. Monthly Revenue & Profit Trends
SELECT 
    order_year,
    order_month,
    order_year_month,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(sales), 2) AS monthly_revenue,
    ROUND(SUM(profit), 2) AS monthly_profit,
    ROUND((SUM(profit) / NULLIF(SUM(sales), 0)) * 100, 2) AS profit_margin_pct
FROM orders
GROUP BY order_year, order_month, order_year_month
ORDER BY order_year ASC, order_month ASC;

-- 5. Top 10 Cities by Sales
SELECT 
    city,
    state,
    region,
    COUNT(DISTINCT order_id) AS order_count,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit
FROM orders
GROUP BY city, state, region
ORDER BY total_sales DESC
LIMIT 10;

-- 6. Region-wise Sales Performance with Revenue Share (Window Function)
SELECT 
    region,
    COUNT(DISTINCT order_id) AS total_orders,
    COUNT(DISTINCT customer_id) AS unique_customers,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND((SUM(sales) * 100.0) / SUM(SUM(sales)) OVER (), 2) AS revenue_share_pct
FROM orders
GROUP BY region
ORDER BY total_sales DESC;

-- 7. Category-wise Sales & Profitability
SELECT 
    category,
    SUM(quantity) AS units_sold,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND((SUM(profit) / NULLIF(SUM(sales), 0)) * 100, 2) AS margin_pct
FROM orders
GROUP BY category
ORDER BY total_sales DESC;