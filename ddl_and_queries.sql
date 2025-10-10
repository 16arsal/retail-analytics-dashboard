-- ddl_and_queries.sql — Postgres schema + analytics queries
-- Create schema
CREATE SCHEMA IF NOT EXISTS retail;

-- Drop & create tables (if you want explicit DDL instead of pandas to_sql)
DROP TABLE IF EXISTS retail.dim_product;
CREATE TABLE retail.dim_product (
  product_key INT PRIMARY KEY,
  product_name TEXT,
  category TEXT
);

DROP TABLE IF EXISTS retail.dim_customer;
CREATE TABLE retail.dim_customer (
  customer_key INT PRIMARY KEY,
  customer_name TEXT
);

DROP TABLE IF EXISTS retail.dim_date;
CREATE TABLE retail.dim_date (
  date DATE PRIMARY KEY,
  date_key INT UNIQUE,
  year INT,
  quarter INT,
  month INT,
  day INT,
  weekday_name TEXT
);

DROP TABLE IF EXISTS retail.fact_sales;
CREATE TABLE retail.fact_sales (
  order_id INT,
  order_date TIMESTAMP,
  date_key INT,
  customer_key INT,
  product_key INT,
  unit_price NUMERIC(12,2),
  quantity NUMERIC(12,2),
  line_item_total NUMERIC(14,2)
);

-- Helpful indexes
CREATE INDEX IF NOT EXISTS idx_fact_sales_date_key ON retail.fact_sales(date_key);
CREATE INDEX IF NOT EXISTS idx_fact_sales_customer_key ON retail.fact_sales(customer_key);
CREATE INDEX IF NOT EXISTS idx_fact_sales_product_key ON retail.fact_sales(product_key);

-- Analytics views
CREATE OR REPLACE VIEW retail.v_daily_revenue AS
SELECT DATE(order_date) AS date, SUM(line_item_total) AS revenue
FROM retail.fact_sales
GROUP BY 1 ORDER BY 1;

CREATE OR REPLACE VIEW retail.v_sales_by_category AS
SELECT DATE(f.order_date) AS date, p.category, SUM(f.line_item_total) AS revenue
FROM retail.fact_sales f
JOIN retail.dim_product p ON f.product_key = p.product_key
GROUP BY 1,2 ORDER BY 1,2;

CREATE OR REPLACE VIEW retail.v_top5_customers AS
SELECT c.customer_key, COALESCE(c.customer_name,'') AS customer_name,
       SUM(f.line_item_total) AS total_spend
FROM retail.fact_sales f
JOIN retail.dim_customer c ON f.customer_key = c.customer_key
GROUP BY 1,2
ORDER BY total_spend DESC
LIMIT 5;