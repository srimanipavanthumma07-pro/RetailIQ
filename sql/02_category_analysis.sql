
USE retailiq;

-- 1. Category-wise sales and profit

SELECT
    category,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(
        SUM(profit) / SUM(sales) * 100,
        2
    ) AS profit_margin_percentage

FROM retail_sales

GROUP BY category

ORDER BY total_sales DESC;


-- 2. Sub-category-wise sales and profit

SELECT
    category,
    sub_category,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit

FROM retail_sales

GROUP BY category, sub_category

ORDER BY total_profit DESC;


-- 3. Identify low-profit categories

SELECT
    category,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(
        SUM(profit) / SUM(sales) * 100,
        2
    ) AS profit_margin_percentage

FROM retail_sales

GROUP BY category

HAVING SUM(profit) / SUM(sales) * 100 < 10

ORDER BY profit_margin_percentage ASC;
