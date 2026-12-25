
USE retailiq;

-- 1. Customer-level performance
SELECT
    customer_id,
    customer_name,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(
        SUM(profit) / NULLIF(SUM(sales), 0) * 100,
        2
    ) AS profit_margin_percentage
FROM retail_sales
GROUP BY
    customer_id,
    customer_name
ORDER BY total_sales DESC;


-- 2. Repeat customers vs one-time customers

SELECT
    customer_type,
    COUNT(*) AS number_of_customers
FROM (
    SELECT
        customer_id,
        CASE
            WHEN COUNT(DISTINCT order_id) > 1
            THEN 'Repeat Customer'
            ELSE 'One-Time Customer'
        END AS customer_type
    FROM retail_sales
    GROUP BY customer_id
) AS customer_summary
GROUP BY customer_type;


-- 3. Revenue contribution by customer type

SELECT
    customer_type,
    COUNT(*) AS number_of_customers,
    ROUND(SUM(total_sales), 2) AS total_revenue,
    ROUND(
        SUM(total_sales) /
        (SELECT SUM(sales) FROM retail_sales) * 100,
        2
    ) AS revenue_percentage
FROM (
    SELECT
        customer_id,
        CASE
            WHEN COUNT(DISTINCT order_id) > 1
            THEN 'Repeat Customer'
            ELSE 'One-Time Customer'
        END AS customer_type,
        SUM(sales) AS total_sales
    FROM retail_sales
    GROUP BY customer_id
) AS customer_summary
GROUP BY customer_type;


-- 4. Customer value segmentation

SELECT
    customer_segment,
    COUNT(*) AS number_of_customers,
    ROUND(SUM(total_sales), 2) AS total_revenue,
    ROUND(AVG(total_sales), 2) AS average_customer_spending
FROM (
    SELECT
        customer_id,
        SUM(sales) AS total_sales,
        CASE
            WHEN SUM(sales) >= 5000
                THEN 'High Value'
            WHEN SUM(sales) >= 2000
                THEN 'Medium Value'
            ELSE 'Low Value'
        END AS customer_segment
    FROM retail_sales
    GROUP BY customer_id
) AS customer_data
GROUP BY customer_segment
ORDER BY total_revenue DESC;
