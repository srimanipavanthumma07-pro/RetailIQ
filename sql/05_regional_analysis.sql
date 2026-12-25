
USE retailiq;

-- 1. Region-wise sales and profit

SELECT
    region,
    COUNT(DISTINCT order_id) AS total_orders,
    COUNT(DISTINCT customer_id) AS total_customers,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(
        SUM(profit) / NULLIF(SUM(sales), 0) * 100,
        2
    ) AS profit_margin_percentage
FROM retail_sales
GROUP BY region
ORDER BY total_sales DESC;


-- 2. State-wise sales and profit

SELECT
    state_province,
    region,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(
        SUM(profit) / NULLIF(SUM(sales), 0) * 100,
        2
    ) AS profit_margin_percentage
FROM retail_sales
GROUP BY
    state_province,
    region
ORDER BY total_sales DESC
LIMIT 15;


-- 3. Worst-performing states by profit

SELECT
    state_province,
    region,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(
        SUM(profit) / NULLIF(SUM(sales), 0) * 100,
        2
    ) AS profit_margin_percentage
FROM retail_sales
GROUP BY
    state_province,
    region
ORDER BY total_profit ASC
LIMIT 10;


-- 4. City-wise sales and profit analysis

SELECT
    city,
    state_province,
    region,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(
        SUM(profit) / NULLIF(SUM(sales), 0) * 100,
        2
    ) AS profit_margin_percentage
FROM retail_sales
GROUP BY
    city,
    state_province,
    region
ORDER BY total_sales DESC
LIMIT 15;
