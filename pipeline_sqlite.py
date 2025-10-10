
#!/usr/bin/env python3
"""
pipeline_sqlite.py — ETL to SQLite (no Postgres needed).

Usage:
  python pipeline_sqlite.py --sales data/superstore_sales.csv --products data/superstore_products.json --db retail.sqlite

Creates tables: fact_sales, dim_product, dim_customer, dim_date
Creates views : v_daily_revenue, v_sales_by_category, v_top5_customers
"""
import argparse, sqlite3
import pandas as pd
from pathlib import Path

def standardize_cols(df):
    df.columns = df.columns.str.strip().str.lower().str.replace(" ","_", regex=False)
    return df

def load_sources(sales_path, products_path):
    sales = pd.read_csv(sales_path)
    products = pd.read_json(products_path)
    sales = standardize_cols(sales)
    products = standardize_cols(products)
    sales["order_date"] = pd.to_datetime(sales["order_date"], errors="coerce")
    for col in ["unit_price","quantity","discount"]:
        if col in sales.columns:
            sales[col] = pd.to_numeric(sales[col], errors="coerce")
    return sales, products

def clean_and_transform(sales_df, products_df):
    # interpolate numeric cols
    for col in ["unit_price","quantity"]:
        if col in sales_df.columns:
            sales_df[col] = sales_df[col].interpolate(method="linear", limit_direction="both")
            sales_df[col] = sales_df[col].fillna(sales_df[col].median())
    # compute line_item_total with discount if present
    subtotal = sales_df["unit_price"] * sales_df["quantity"]
    if "discount" in sales_df.columns:
        sales_df["line_item_total"] = subtotal * (1 - sales_df["discount"].fillna(0))
    else:
        sales_df["line_item_total"] = subtotal

    # join for category
    sales_enriched = sales_df.merge(products_df, on="product_id", how="left")

    # dims
    dim_product = products_df[["product_id","product_name","category"]].drop_duplicates().rename(columns={"product_id":"product_key"})
    dim_customer = sales_enriched[["customer_id","customer_name"]].drop_duplicates().rename(columns={"customer_id":"customer_key"})
    d = pd.to_datetime(sales_enriched["order_date"]).dt.normalize()
    dim_date = pd.DataFrame({"date": pd.date_range(d.min(), d.max(), freq="D")})
    dim_date["date_key"] = dim_date["date"].dt.strftime("%Y%m%d").astype(int)
    dim_date["year"] = dim_date["date"].dt.year
    dim_date["quarter"] = dim_date["date"].dt.quarter
    dim_date["month"] = dim_date["date"].dt.month
    dim_date["day"] = dim_date["date"].dt.day
    dim_date["weekday_name"] = dim_date["date"].dt.day_name()

    # fact
    fact_cols = ["order_id","order_date","customer_id","product_id","unit_price","quantity","line_item_total"]
    fact_sales = sales_enriched[fact_cols].copy()
    fact_sales["date_key"] = pd.to_datetime(fact_sales["order_date"]).dt.strftime("%Y%m%d").astype(int)
    fact_sales = fact_sales.rename(columns={"customer_id":"customer_key","product_id":"product_key"})
    return fact_sales, dim_product, dim_customer, dim_date

def load_sqlite(fact, dprod, dcust, ddate, db_path):
    # write tables using sqlite3 + pandas
    with sqlite3.connect(db_path) as conn:
        fact.to_sql("fact_sales", conn, if_exists="replace", index=False)
        dprod.to_sql("dim_product", conn, if_exists="replace", index=False)
        dcust.to_sql("dim_customer", conn, if_exists="replace", index=False)
        ddate.to_sql("dim_date", conn, if_exists="replace", index=False)
        # create indexes and views (SQLite syntax)
        conn.executescript("""
        CREATE INDEX IF NOT EXISTS idx_fact_sales_date_key ON fact_sales(date_key);
        CREATE INDEX IF NOT EXISTS idx_fact_sales_customer_key ON fact_sales(customer_key);
        CREATE INDEX IF NOT EXISTS idx_fact_sales_product_key ON fact_sales(product_key);

        DROP VIEW IF EXISTS v_daily_revenue;
        CREATE VIEW v_daily_revenue AS
        SELECT date(order_date) AS date, SUM(line_item_total) AS revenue
        FROM fact_sales
        GROUP BY date(order_date)
        ORDER BY date(order_date);

        DROP VIEW IF EXISTS v_sales_by_category;
        CREATE VIEW v_sales_by_category AS
        SELECT date(f.order_date) AS date, p.category, SUM(f.line_item_total) AS revenue
        FROM fact_sales f
        JOIN dim_product p ON f.product_key = p.product_key
        GROUP BY date(f.order_date), p.category
        ORDER BY date(f.order_date), p.category;

        DROP VIEW IF EXISTS v_top5_customers;
        CREATE VIEW v_top5_customers AS
        SELECT c.customer_key, c.customer_name, SUM(f.line_item_total) AS total_spend
        FROM fact_sales f
        JOIN dim_customer c ON f.customer_key = c.customer_key
        GROUP BY c.customer_key, c.customer_name
        ORDER BY total_spend DESC
        LIMIT 5;
        """)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sales", required=True)
    ap.add_argument("--products", required=True)
    ap.add_argument("--db", default="retail.sqlite")
    args = ap.parse_args()

    sales, products = load_sources(args.sales, args.products)
    fact, dprod, dcust, ddate = clean_and_transform(sales, products)
    load_sqlite(fact, dprod, dcust, ddate, args.db)
    print(f"Done. SQLite DB created at: {Path(args.db).resolve()}")

if __name__ == "__main__":
    main()
