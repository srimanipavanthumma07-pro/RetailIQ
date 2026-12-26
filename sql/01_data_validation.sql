
USE retailiq;

-- 1. Check total records
SELECT COUNT(*) AS total_records
FROM retail_sales;

-- 2. Check duplicate Row IDs
SELECT
    COUNT(*) AS duplicate_row_ids
FROM (
    SELECT row_id
    FROM retail_sales
    GROUP BY row_id
    HAVING COUNT(*) > 1
) AS duplicates;

-- 3. Check missing values in important columns
SELECT
    SUM(order_id IS NULL) AS missing_order_ids,
    SUM(customer_id IS NULL) AS missing_customer_ids,
    SUM(product_id IS NULL) AS missing_product_ids,
    SUM(order_date IS NULL) AS missing_order_dates,
    SUM(sales IS NULL) AS missing_sales,
    SUM(profit IS NULL) AS missing_profit
FROM retail_sales;

-- 4. Check invalid sales and quantity
SELECT COUNT(*) AS invalid_sales_or_quantity
FROM retail_sales
WHERE sales <= 0
   OR quantity <= 0;

-- 5. Check invalid discounts
SELECT COUNT(*) AS invalid_discounts
FROM retail_sales
WHERE discount < 0
   OR discount > 1;

-- 6. Check shipping dates before order dates
SELECT COUNT(*) AS invalid_shipping_dates
FROM retail_sales
WHERE ship_date < order_date;

-- 7. Check negative-profit records
SELECT
    COUNT(*) AS loss_making_records,
    ROUND(SUM(profit), 2) AS total_negative_profit
FROM retail_sales
WHERE profit < 0;

-- 8. Check future-dated orders
SELECT
    COUNT(*) AS future_order_records
FROM retail_sales
WHERE is_future_order = TRUE;

-- 9. Check duplicate order IDs
-- Multiple rows per order are normal, so this reports
-- the number of distinct orders rather than treating
-- repeated order IDs as errors.
SELECT
    COUNT(DISTINCT order_id) AS unique_orders
FROM retail_sales;
