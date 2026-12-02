
-- ==========================================
-- 1. BRONZE TO SILVER
-- ==========================================

CREATE OR REPLACE TABLE
`unified-chess-497512-r9.silver.online_retail_clean` AS

WITH deduplicated AS (
    SELECT DISTINCT *
    FROM `unified-chess-497512-r9.bronze.online_retail`
),

transformed AS (
    SELECT
        InvoiceNo AS invoice_no,
        StockCode AS stock_code,
        Description AS description,
        Quantity AS quantity,

        SAFE.PARSE_DATETIME(
            '%m/%d/%Y %H:%M',
            InvoiceDate
        ) AS invoice_datetime,

        SAFE_CAST(CustomerID AS INT64) AS customer_id,
        UnitPrice AS unit_price,
        Country AS country,

        Quantity * UnitPrice AS revenue

    FROM deduplicated
)

SELECT *
FROM transformed
WHERE
    invoice_no NOT LIKE 'C%'
    AND quantity > 0
    AND unit_price > 0;


-- ==========================================
-- 2. GOLD KPI
-- ==========================================

CREATE OR REPLACE TABLE
`unified-chess-497512-r9.gold.sales_kpi` AS

SELECT
    SUM(revenue) AS total_revenue,
    COUNT(DISTINCT invoice_no) AS total_orders,

    SAFE_DIVIDE(
        SUM(revenue),
        COUNT(DISTINCT invoice_no)
    ) AS average_order_value,

    COUNT(DISTINCT customer_id) AS total_customers

FROM `unified-chess-497512-r9.silver.online_retail_clean`;


-- ==========================================
-- 3. GOLD REVENUE TREND
-- ==========================================

CREATE OR REPLACE TABLE
`unified-chess-497512-r9.gold.revenue_trend` AS

SELECT
    DATE(invoice_datetime) AS sales_date,
    SUM(revenue) AS total_revenue,
    COUNT(DISTINCT invoice_no) AS total_orders,
    COUNT(DISTINCT customer_id) AS total_customers

FROM `unified-chess-497512-r9.silver.online_retail_clean`

GROUP BY sales_date;


-- ==========================================
-- 4. GOLD SALES BY COUNTRY
-- ==========================================

CREATE OR REPLACE TABLE
`unified-chess-497512-r9.gold.sales_by_country` AS

SELECT
    country,
    COUNT(DISTINCT invoice_no) AS total_orders,
    COUNT(DISTINCT customer_id) AS total_customers,
    SUM(revenue) AS total_revenue

FROM `unified-chess-497512-r9.silver.online_retail_clean`

GROUP BY country;


-- ==========================================
-- 5. GOLD TOP PRODUCTS
-- ==========================================

CREATE OR REPLACE TABLE
`unified-chess-497512-r9.gold.top_products` AS

SELECT
    stock_code,
    description,
    SUM(quantity) AS total_quantity_sold,
    COUNT(DISTINCT invoice_no) AS total_orders,
    SUM(revenue) AS total_revenue

FROM `unified-chess-497512-r9.silver.online_retail_clean`

GROUP BY stock_code, description

ORDER BY total_revenue DESC

LIMIT 5;
