-- 4. Top 10 Best-Selling Products
SELECT 
    p.product_name,
    p.category,
    p.sub_category,
    SUM(o.quantity) AS total_quantity,
    ROUND(SUM(o.sales), 2) AS total_sales,
    ROUND(SUM(o.profit), 2) AS total_profit
FROM orders o
JOIN products p ON o.product_key = p.product_key
GROUP BY p.product_name, p.category, p.sub_category
ORDER BY total_sales DESC
LIMIT 10;

-- 8. Sub-category-wise Profit & Discount Impact
SELECT 
    p.category,
    p.sub_category,
    SUM(o.quantity) AS total_units,
    ROUND(AVG(o.discount) * 100, 2) AS avg_discount_pct,
    ROUND(SUM(o.sales), 2) AS total_sales,
    ROUND(SUM(o.profit), 2) AS total_profit
FROM orders o
JOIN products p ON o.product_key = p.product_key
GROUP BY p.category, p.sub_category
ORDER BY total_profit DESC;

-- 12. Return Analysis by Category & Region
SELECT 
    o.region,
    p.category,
    COUNT(DISTINCT o.order_id) AS total_orders,
    COUNT(DISTINCT CASE WHEN o.returned = 'Yes' THEN o.order_id END) AS returned_orders,
    ROUND(
        (COUNT(DISTINCT CASE WHEN o.returned = 'Yes' THEN o.order_id END) * 100.0) /
        NULLIF(COUNT(DISTINCT o.order_id), 0), 2
    ) AS return_rate_pct,
    ROUND(SUM(CASE WHEN o.returned = 'Yes' THEN o.sales ELSE 0 END), 2) AS returned_sales_value
FROM orders o
JOIN products p ON o.product_key = p.product_key
GROUP BY o.region, p.category
ORDER BY return_rate_pct DESC;