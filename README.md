
# Class Activity 5 — End-to-End Data Pipeline (Unique to You)

You chose **Pandas**, **Postgres**, **Tableau**, and a **step-by-step** style.  
This repo contains:
- `pipeline.py` — ETL: read CSV + JSON → clean (interpolate) → enrich → star schema → load to Postgres → create views.
- `data/sales.csv`, `data/products.json` — tiny example files to test quickly.
- `sql/ddl_and_queries.sql` — explicit Postgres DDL + analytics views (if you don't want to rely on `to_sql`).

## 1) Setup Postgres
Create a database (e.g., `class_activity5`). Make sure you know your connection values.

## 2) Install dependencies
```bash
pip install pandas sqlalchemy psycopg2-binary
```

## 3) Run ETL
```bash
python pipeline.py --sales data/sales.csv --products data/products.json   --pg-url postgresql+psycopg2://USER:PASS@HOST:5432/DBNAME --schema retail
```

This creates tables: `retail.fact_sales`, `retail.dim_product`, `retail.dim_customer`, `retail.dim_date`  
and views: `retail.v_daily_revenue`, `retail.v_sales_by_category`, `retail.v_top5_customers`.

## 4) (Optional) Use explicit SQL DDL
If your instructor prefers SQL-first, run `sql/ddl_and_queries.sql` in psql before/after ETL.

## 5) Tableau Dashboard (3 visuals)
1. In Tableau, connect to **PostgreSQL**, pick your DB, and set Schema to `retail`.
2. Drag these **views**:
   - `v_daily_revenue` → build a **Line** chart of revenue by date.
   - `v_sales_by_category` → build a **Bar** chart of revenue by category (or by date + category using color).
   - `v_top5_customers` → build a **Table** showing top 5 customers by total spend.
3. Assemble them into a single dashboard and export a screenshot for submission.

## 6) Why these choices are *yours*
- Missing values: *interpolate* (your preference) for numeric columns; remaining NaNs are filled with medians.
- Join key: **product_id** between sales (CSV) and products (JSON).
- Calculated fields stored now (not later), so analysts don't recompute every time.
- Postgres schema `retail` keeps objects tidy. Indexes speed up dashboard queries.

## 7) Talking points for the 5‑minute video
- Show raw files ➜ explain join key ➜ run ETL ➜ peek tables ➜ open Tableau ➜ insights:
  - Which **category** earns most?
  - Which **day** had peak revenue and why?
  - Who are **top customers** and what can marketing do next?

Good luck! You’ve got this.


---
## Included ORIGINAL Dataset (Retail Superstore–style)
Files:
- `data/superstore_sales.csv` — ~40 days of orders (unique to this project).
- `data/superstore_products.json` — product catalog with categories.

Use them like this:
```bash
python pipeline.py --sales data/superstore_sales.csv --products data/superstore_products.json   --pg-url postgresql+psycopg2://USER:PASS@HOST:5432/DBNAME --schema retail
```
The pipeline will interpolate missing prices/quantities and apply any `discount` to compute `line_item_total`.
