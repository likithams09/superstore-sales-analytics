-- 9. Repeat Customers (Customers with > 1 Distinct Order)
SELECT 
    c.customer_id,
    c.customer_name,
    c.segment,
    COUNT(DISTINCT o.order_id) AS order_count,
    SUM(o.quantity) AS total_items,
    ROUND(SUM(o.sales), 2) AS lifetime_sales,
    ROUND(SUM(o.profit), 2) AS lifetime_profit
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
GROUP BY c.customer_id, c.customer_name, c.segment
HAVING COUNT(DISTINCT o.order_id) > 1
ORDER BY order_count DESC, lifetime_sales DESC;

-- 10. Customer Purchase Frequency Distribution
WITH customer_orders AS (
    SELECT 
        customer_id,
        COUNT(DISTINCT order_id) AS order_frequency
    FROM orders
    GROUP BY customer_id
)
SELECT 
    order_frequency AS orders_placed,
    COUNT(customer_id) AS customer_count,
    ROUND((COUNT(customer_id) * 100.0) / SUM(COUNT(customer_id)) OVER (), 2) AS pct_of_customers
FROM customer_orders
GROUP BY order_frequency
ORDER BY order_frequency ASC;

-- 11. Average Order Value (AOV) by Customer Segment
SELECT 
    c.segment,
    COUNT(DISTINCT o.order_id) AS total_orders,
    ROUND(SUM(o.sales), 2) AS total_revenue,
    ROUND(SUM(o.sales) / NULLIF(COUNT(DISTINCT o.order_id), 0), 2) AS average_order_value
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
GROUP BY c.segment
ORDER BY average_order_value DESC;