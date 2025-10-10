-- ===============================================
--  Retail Superstore Pipeline — SQLite SQL Schema
--  Author: Muhammad Arsal
--  Description:
--    This SQL script defines the schema, indexes, and
--    analytical views used by the ETL (pipeline_sqlite.py).
--    Compatible with SQLite 3. No external extensions needed.
-- ===============================================

-- Drop existing tables (if re-running)
DROP TABLE IF EXISTS dim_product;
DROP TABLE IF EXISTS dim_customer;
DROP TABLE IF EXISTS dim_date;
DROP TABLE IF EXISTS fact_sales;

-- =============== TABLES =========================

CREATE TABLE dim_product (
  product_key      INTEGER PRIMARY KEY,
  product_name     TEXT,
  category         TEXT
);

CREATE TABLE dim_customer (
  customer_key     INTEGER PRIMARY KEY,
  customer_name    TEXT
);

CREATE TABLE dim_date (
  date             TEXT PRIMARY KEY,
  date_key         INTEGER UNIQUE,
  year             INTEGER,
  quarter          INTEGER,
  month            INTEGER,
  day              INTEGER,
  weekday_name     TEXT
);

CREATE TABLE fact_sales (
  order_id         INTEGER,
  order_date       TEXT,
  date_key         INTEGER,
  customer_key     INTEGER,
  product_key      INTEGER,
  unit_price       REAL,
  quantity         REAL,
  line_item_total  REAL
);

-- =============== INDEXES ========================

CREATE INDEX IF NOT EXISTS idx_fact_sales_date_key
  ON fact_sales(date_key);

CREATE INDEX IF NOT EXISTS idx_fact_sales_customer_key
  ON fact_sales(customer_key);

CREATE INDEX IF NOT EXISTS idx_fact_sales_product_key
  ON fact_sales(product_key);

-- =============== ANALYTICAL VIEWS ===============

-- Daily Revenue Trend
DROP VIEW IF EXISTS v_daily_revenue;
CREATE VIEW v_daily_revenue AS
SELECT 
    date(order_date) AS date,
    ROUND(SUM(line_item_total), 2) AS revenue
FROM fact_sales
GROUP BY date(order_date)
ORDER BY date(order_date);

-- Sales by Category
DROP VIEW IF EXISTS v_sales_by_category;
CREATE VIEW v_sales_by_category AS
SELECT 
    date(f.order_date) AS date,
    p.category,
    ROUND(SUM(f.line_item_total), 2) AS revenue
FROM fact_sales f
JOIN dim_product p ON f.product_key = p.product_key
GROUP BY date(f.order_date), p.category
ORDER BY date(f.order_date), p.category;

-- Top 5 Customers by Spend
DROP VIEW IF EXISTS v_top5_customers;
CREATE VIEW v_top5_customers AS
SELECT 
    c.customer_key,
    c.customer_name,
    ROUND(SUM(f.line_item_total), 2) AS total_spend
FROM fact_sales f
JOIN dim_customer c ON f.customer_key = c.customer_key
GROUP BY c.customer_key, c.customer_name
ORDER BY total_spend DESC
LIMIT 5;

-- ===============================================
--  End of Script
-- ===============================================
