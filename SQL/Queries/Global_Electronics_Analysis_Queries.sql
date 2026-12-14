-- =====================================================
-- GLOBAL ELECTRONICS RETAILER
-- COMPLETE SQL BUSINESS ANALYSIS
-- Database: Global_Electronics_Retailer
-- =====================================================


-- 01. TABLE RECORD COUNTS

SELECT 'customers' AS table_name, COUNT(*) AS total_records FROM customers
UNION ALL
SELECT 'products', COUNT(*) FROM products
UNION ALL
SELECT 'stores', COUNT(*) FROM stores
UNION ALL
SELECT 'sales', COUNT(*) FROM sales
UNION ALL
SELECT 'exchange_rates', COUNT(*) FROM exchange_rates;


-- 02. OVERALL BUSINESS KPIs

SELECT
    COUNT(*) AS total_sales_records,
    COUNT(DISTINCT "order_number") AS total_orders,
    SUM(quantity) AS total_quantity,
    COUNT(DISTINCT "customerkey") AS unique_customers,
    COUNT(DISTINCT "productkey") AS unique_products,
    COUNT(DISTINCT "storekey") AS stores_involved,
    MIN("order_date") AS first_order_date,
    MAX("order_date") AS last_order_date
FROM sales;


-- 03. YEAR-WISE SALES ACTIVITY

SELECT
    EXTRACT(YEAR FROM "order_date") AS sales_year,
    COUNT(*) AS sales_records,
    COUNT(DISTINCT "order_number") AS total_orders,
    SUM(quantity) AS total_quantity,
    COUNT(DISTINCT "customerkey") AS unique_customers
FROM sales
GROUP BY EXTRACT(YEAR FROM "order_date")
ORDER BY sales_year;


-- 04. MONTH-WISE SALES ACTIVITY

SELECT
    DATE_TRUNC('month', "order_date")::DATE AS sales_month,
    COUNT(DISTINCT "order_number") AS total_orders,
    COUNT(*) AS sales_records,
    SUM(quantity) AS total_quantity,
    COUNT(DISTINCT "customerkey") AS unique_customers
FROM sales
GROUP BY DATE_TRUNC('month', "order_date")
ORDER BY sales_month;


-- 05. STORE TYPE ANALYSIS

SELECT
    CASE
        WHEN s."storekey" = 0 THEN 'Online'
        ELSE 'Physical'
    END AS store_type,
    COUNT(*) AS sales_records,
    COUNT(DISTINCT s."order_number") AS total_orders,
    SUM(s.quantity) AS total_quantity,
    COUNT(DISTINCT s."customerkey") AS unique_customers,
    COUNT(DISTINCT s."productkey") AS unique_products
FROM sales s
GROUP BY
    CASE
        WHEN s."storekey" = 0 THEN 'Online'
        ELSE 'Physical'
    END
ORDER BY sales_records DESC;


-- 06. PRODUCT CATEGORY ANALYSIS

SELECT
    p.category,
    COUNT(*) AS sales_records,
    SUM(s.quantity) AS total_quantity,
    COUNT(DISTINCT s."order_number") AS total_orders,
    COUNT(DISTINCT s."productkey") AS unique_products
FROM sales s
JOIN products p
    ON s."productkey" = p.productkey
GROUP BY p.category
ORDER BY sales_records DESC;


-- 07. TOP 10 PRODUCTS BY QUANTITY

SELECT
    p.productkey,
    p.product_name,
    p.brand,
    p.category,
    SUM(s.quantity) AS total_quantity,
    COUNT(DISTINCT s."order_number") AS total_orders
FROM sales s
JOIN products p
    ON s."productkey" = p.productkey
GROUP BY
    p.productkey,
    p.product_name,
    p.brand,
    p.category
ORDER BY total_quantity DESC
LIMIT 10;


-- 08. BRAND PERFORMANCE

SELECT
    p.brand,
    COUNT(*) AS sales_records,
    SUM(s.quantity) AS total_quantity,
    COUNT(DISTINCT s."order_number") AS total_orders,
    COUNT(DISTINCT p.productkey) AS products_sold
FROM sales s
JOIN products p
    ON s."productkey" = p.productkey
GROUP BY p.brand
ORDER BY total_quantity DESC;


-- 09. COUNTRY-WISE CUSTOMER ANALYSIS

SELECT
    c.country,
    COUNT(DISTINCT c.customerkey) AS total_customers,
    COUNT(DISTINCT s."order_number") AS total_orders,
    SUM(s.quantity) AS total_quantity,
    COUNT(*) AS sales_records
FROM sales s
JOIN customers c
    ON s."customerkey" = c.customerkey
GROUP BY c.country
ORDER BY total_quantity DESC;


-- 10. DELIVERY DATE AVAILABILITY

SELECT
    CASE
        WHEN delivery_date IS NULL THEN 'Missing Delivery Date'
        ELSE 'Available Delivery Date'
    END AS delivery_status,
    COUNT(*) AS total_records,
    ROUND(
        COUNT(*) * 100.0 / (SELECT COUNT(*) FROM sales),
        2
    ) AS percentage
FROM sales
GROUP BY
    CASE
        WHEN delivery_date IS NULL THEN 'Missing Delivery Date'
        ELSE 'Available Delivery Date'
    END;


-- 11. CURRENCY-WISE SALES ACTIVITY

SELECT
    "currency_code" AS currency,
    COUNT(*) AS sales_records,
    COUNT(DISTINCT "order_number") AS total_orders,
    SUM(quantity) AS total_quantity
FROM sales
GROUP BY "currency_code"
ORDER BY sales_records DESC;


-- 12. EXCHANGE RATE MATCH VALIDATION

SELECT
    COUNT(*) AS total_sales_records,
    COUNT(er."date") AS matched_exchange_rate_records,
    COUNT(*) - COUNT(er."date") AS unmatched_records
FROM sales s
LEFT JOIN exchange_rates er
    ON s."currency_code" = er."currency"
    AND s."order_date" = er."date";


-- 13. CUSTOMER GENDER ANALYSIS

SELECT
    c.gender,
    COUNT(DISTINCT c.customerkey) AS total_customers,
    COUNT(DISTINCT s."order_number") AS total_orders,
    SUM(s.quantity) AS total_quantity
FROM customers c
LEFT JOIN sales s
    ON c.customerkey = s."customerkey"
GROUP BY c.gender
ORDER BY total_customers DESC;


-- 14. PRODUCT CATEGORY AND BRAND ANALYSIS

SELECT
    p.category,
    p.brand,
    SUM(s.quantity) AS total_quantity,
    COUNT(*) AS sales_records
FROM sales s
JOIN products p
    ON s."productkey" = p.productkey
GROUP BY p.category, p.brand
ORDER BY p.category, total_quantity DESC;


-- 15. STORE-WISE PERFORMANCE

SELECT
    st.storekey,
    st.country,
    st.state,
    COUNT(*) AS sales_records,
    COUNT(DISTINCT s."order_number") AS total_orders,
    SUM(s.quantity) AS total_quantity
FROM sales s
JOIN stores st
    ON s."storekey" = st.storekey
GROUP BY st.storekey, st.country, st.state
ORDER BY total_quantity DESC;


-- 16. ESTIMATED PRODUCT VALUE ANALYSIS
-- This is catalog-price-based estimated value,
-- NOT actual transaction revenue.

SELECT
    SUM(s.quantity * p.unit_price_usd) AS estimated_sales_value_usd,
    SUM(s.quantity * p.unit_cost_usd) AS estimated_product_cost_usd,
    SUM(s.quantity * (p.unit_price_usd - p.unit_cost_usd))
        AS estimated_gross_margin_usd
FROM sales s
JOIN products p
    ON s."productkey" = p.productkey;