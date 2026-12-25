
USE retailiq;

-- 1. Top 15 products by sales

SELECT
    product_id,
    product_name,
    category,
    `sub-category`,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    SUM(quantity) AS total_quantity
FROM retail_sales
GROUP BY
    product_id,
    product_name,
    category,
    `sub-category`
ORDER BY total_sales DESC
LIMIT 15;


-- 2. Top 15 most profitable products

SELECT
    product_id,
    product_name,
    category,
    `sub-category`,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    SUM(quantity) AS total_quantity
FROM retail_sales
GROUP BY
    product_id,
    product_name,
    category,
    `sub-category`
ORDER BY total_profit DESC
LIMIT 15;


-- 3. Bottom 15 loss-making products

SELECT
    product_id,
    product_name,
    category,
    `sub-category`,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    SUM(quantity) AS total_quantity
FROM retail_sales
GROUP BY
    product_id,
    product_name,
    category,
    `sub-category`
HAVING SUM(profit) < 0
ORDER BY total_profit ASC
LIMIT 15;


-- 4. Subcategory-wise performance analysis

SELECT
    category,
    `sub-category`,
    COUNT(DISTINCT product_id) AS total_products,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(
        SUM(profit) / NULLIF(SUM(sales), 0) * 100,
        2
    ) AS profit_margin_percentage
FROM retail_sales
GROUP BY
    category,
    `sub-category`
ORDER BY total_profit ASC;

Furniture	Tables	57	208020.18	-17753.21	-8.53
Furniture	Bookcases	49	115361.20	-3632.07	-3.15
Office Supplies	Supplies	38	46725.50	-1171.39	-2.51
Office Supplies	Fasteners	43	8532.24	2428.64	28.46
Technology	Machines	63	189925.03	3461.98	1.82
Office Supplies	Labels	70	12695.04	5572.78	43.90
Office Supplies	Art	163	27659.01	6653.20	24.05
Office Supplies	Envelopes	54	16528.36	6988.02	42.28
Furniture	Furnishings	182	95598.13	13891.74	14.53
Office Supplies	Appliances	98	108213.19	18329.48	16.94
Office Supplies	Storage	131	224644.55	21285.11	9.48
Furniture	Chairs	87	335768.25	27223.53	8.11
Office Supplies	Binders	210	207354.88	31426.10	15.16
Office Supplies	Paper	276	79540.54	34511.51	43.39
Technology	Accessories	144	167380.32	41936.64	25.05
Technology	Phones	184	331842.64	45050.83	13.58
Technology	Copiers	13	150745.29	56093.94	37.21

SELECT
    product_id,
    product_name,
    category,
    `sub-category`,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(
        SUM(profit) / NULLIF(SUM(sales), 0) * 100,
        2
    ) AS profit_margin_percentage
FROM retail_sales
GROUP BY
    product_id,
    product_name,
    category,
    `sub-category`
HAVING
    SUM(sales) >= 5000
    AND SUM(profit) / NULLIF(SUM(sales), 0) * 100 < 5
ORDER BY profit_margin_percentage ASC
LIMIT 20;

USE retailiq;

SELECT
    product_id,
    product_name,
    category,
    `sub-category`,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(SUM(profit) / NULLIF(SUM(sales), 0) * 100, 2)
        AS profit_margin_percentage
FROM retail_sales
GROUP BY
    product_id,
    product_name,
    category,
    `sub-category`
HAVING
    SUM(sales) >= 5000
    AND SUM(profit) / NULLIF(SUM(sales), 0) * 100 < 5
ORDER BY profit_margin_percentage ASC
LIMIT 20;

SELECT
    product_id,
    product_name,
    category,
    `sub-category`,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(
        SUM(profit) / NULLIF(SUM(sales), 0) * 100,
        2
    ) AS profit_margin_percentage
FROM retail_sales
GROUP BY
    product_id,
    product_name,
    category,
    `sub-category`
HAVING
    SUM(sales) >= 5000
    AND SUM(profit) / NULLIF(SUM(sales), 0) * 100 < 5
ORDER BY profit_margin_percentage ASC
LIMIT 20;