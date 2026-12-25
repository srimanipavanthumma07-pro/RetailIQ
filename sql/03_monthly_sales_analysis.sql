
USE retailiq;

-- 1. Monthly sales and profit
SELECT
    order_year,
    order_month,
    order_month_name,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    COUNT(DISTINCT order_id) AS total_orders
FROM retail_sales
GROUP BY
    order_year,
    order_month,
    order_month_name
ORDER BY
    order_year,
    order_month;


-- 2. Best performing months
SELECT
    order_year,
    order_month_name,
    ROUND(SUM(sales), 2) AS total_sales
FROM retail_sales
GROUP BY
    order_year,
    order_month,
    order_month_name
ORDER BY total_sales DESC
LIMIT 10;


-- 3. Monthly profit margin
SELECT
    order_year,
    order_month,
    order_month_name,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(
        SUM(profit) / NULLIF(SUM(sales), 0) * 100,
        2
    ) AS profit_margin_percentage
FROM retail_sales
GROUP BY
    order_year,
    order_month,
    order_month_name
ORDER BY
    order_year,
    order_month;
