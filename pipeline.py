#!/usr/bin/env python3
"""
pipeline.py — End-to-end ETL for a tiny retail dataset.
Your choices: Pandas, Postgres, step-by-step tutorial style.

Usage:
  python pipeline.py --sales data/sales.csv --products data/products.json \
    --pg-url postgresql+psycopg2://USER:PASS@HOST:5432/DBNAME --schema retail

Notes:
- We join sales (CSV) to products (JSON) on product_id.
- Missing numeric values are interpolated (then remaining NaNs filled).
- We calculate line_item_total in the transform phase and store it.
- Star schema: FactSales, DimProduct, DimCustomer, DimDate.
"""
import argparse, json, os
import pandas as pd
import numpy as np
from datetime import datetime
from sqlalchemy import create_engine, text

def standardize_cols(df):
    df.columns = (
        df.columns.str.strip()
                  .str.lower()
                  .str.replace(" ","_", regex=False)
    )
    return df

def load_sources(sales_path, products_path):
    sales = pd.read_csv(sales_path)
    products = pd.read_json(products_path)
    sales = standardize_cols(sales)
    products = standardize_cols(products)
    # Ensure types
    if "order_date" in sales.columns:
        sales["order_date"] = pd.to_datetime(sales["order_date"], errors="coerce")
    for col in ["unit_price","quantity"]:
        if col in sales.columns:
            sales[col] = pd.to_numeric(sales[col], errors="coerce")
    return sales, products

def clean_and_transform(sales_df, products_df):
    # 1) Handle missing numeric values by interpolation (user's preference)
    for col in ["unit_price","quantity"]:
        if col in sales_df.columns:
            sales_df[col] = sales_df[col].interpolate(method="linear", limit_direction="both")
            sales_df[col] = sales_df[col].fillna(sales_df[col].median())

    # 2) Add computed column
    if {"unit_price","quantity"}.issubset(sales_df.columns):
        # Apply optional discount if the column exists
        subtotal = sales_df["unit_price"] * sales_df["quantity"]
        if "discount" in sales_df.columns:
            sales_df["line_item_total"] = subtotal * (1 - sales_df["discount"].fillna(0))
        else:
            sales_df["line_item_total"] = subtotal

    # 3) Enrich sales with product category via product_id
    if {"product_id"}.issubset(sales_df.columns) and {"product_id"}.issubset(products_df.columns):
        sales_enriched = sales_df.merge(products_df, on="product_id", how="left")
    else:
        raise ValueError("product_id key missing in either sales or products data.")

    # 4) Build star schema
    # DimProduct
    dim_product = (
        products_df[["product_id","product_name","category"]]
        .drop_duplicates()
        .rename(columns={"product_id":"product_key"})
        .sort_values("product_key")
        .reset_index(drop=True)
    )

    # DimCustomer (use what exists; names may be absent in other datasets)
    cust_cols = [c for c in sales_enriched.columns if c in ("customer_id","customer_name")]
    if "customer_id" not in cust_cols:
        raise ValueError("customer_id not found in sales data.")
    dim_customer = (
        sales_enriched[cust_cols].drop_duplicates()
        .rename(columns={"customer_id":"customer_key"})
        .sort_values("customer_key")
        .reset_index(drop=True)
    )

    # DimDate (derive from order_date)
    if "order_date" not in sales_enriched.columns:
        raise ValueError("order_date not found in sales data.")
    d = pd.to_datetime(sales_enriched["order_date"]).dt.normalize()
    dim_date = pd.DataFrame({"date": pd.date_range(d.min(), d.max(), freq="D")})
    dim_date["date_key"] = dim_date["date"].dt.strftime("%Y%m%d").astype(int)
    dim_date["year"] = dim_date["date"].dt.year
    dim_date["quarter"] = dim_date["date"].dt.quarter
    dim_date["month"] = dim_date["date"].dt.month
    dim_date["day"] = dim_date["date"].dt.day
    dim_date["weekday_name"] = dim_date["date"].dt.day_name()

    # FactSales
    fact_cols = ["order_id","order_date","customer_id","product_id","unit_price","quantity","line_item_total"]
    fact_sales = sales_enriched[fact_cols].copy()
    fact_sales["date_key"] = pd.to_datetime(fact_sales["order_date"]).dt.strftime("%Y%m%d").astype(int)
    fact_sales = fact_sales.rename(columns={
        "customer_id":"customer_key",
        "product_id":"product_key"
    })
    # Optional: sort for deterministic loads
    fact_sales = fact_sales.sort_values(["order_date","order_id"]).reset_index(drop=True)

    return fact_sales, dim_product, dim_customer, dim_date

def load_to_postgres(fact, dprod, dcust, ddate, pg_url, schema):
    engine = create_engine(pg_url, echo=False, future=True)
    with engine.begin() as conn:
        # Ensure schema exists
        conn.execute(text(f'CREATE SCHEMA IF NOT EXISTS "{schema}";'))
    # Load tables (replace for demo simplicity)
    fact.to_sql("fact_sales", con=engine, schema=schema, if_exists="replace", index=False)
    dprod.to_sql("dim_product", con=engine, schema=schema, if_exists="replace", index=False)
    dcust.to_sql("dim_customer", con=engine, schema=schema, if_exists="replace", index=False)
    ddate.to_sql("dim_date", con=engine, schema=schema, if_exists="replace", index=False)

    # Add helpful indexes and analytics views
    view_sql = f"""
    CREATE INDEX IF NOT EXISTS idx_fact_sales_date_key ON "{schema}".fact_sales(date_key);
    CREATE INDEX IF NOT EXISTS idx_fact_sales_customer_key ON "{schema}".fact_sales(customer_key);
    CREATE INDEX IF NOT EXISTS idx_fact_sales_product_key ON "{schema}".fact_sales(product_key);

    CREATE OR REPLACE VIEW "{schema}".v_daily_revenue AS
    SELECT to_date(CAST(date_key AS text),'YYYYMMDD') AS date,
           SUM(line_item_total) AS revenue
    FROM "{schema}".fact_sales
    GROUP BY 1
    ORDER BY 1;

    CREATE OR REPLACE VIEW "{schema}".v_sales_by_category AS
    SELECT to_date(CAST(f.date_key AS text),'YYYYMMDD') AS date,
           p.category,
           SUM(f.line_item_total) AS revenue
    FROM "{schema}".fact_sales f
    JOIN "{schema}".dim_product p ON f.product_key = p.product_key
    GROUP BY 1,2
    ORDER BY 1,2;

    CREATE OR REPLACE VIEW "{schema}".v_top5_customers AS
    SELECT c.customer_key,
           COALESCE(c.customer_name,'') AS customer_name,
           SUM(f.line_item_total) AS total_spend
    FROM "{schema}".fact_sales f
    JOIN "{schema}".dim_customer c ON f.customer_key = c.customer_key
    GROUP BY 1,2
    ORDER BY total_spend DESC
    LIMIT 5;
    """
    with engine.begin() as conn:
        conn.execute(text(view_sql))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sales", required=True, help="Path to sales CSV")
    ap.add_argument("--products", required=True, help="Path to products JSON")
    ap.add_argument("--pg-url", required=True, help="SQLAlchemy Postgres URL")
    ap.add_argument("--schema", default="retail", help="Target schema in Postgres")
    args = ap.parse_args()

    sales, products = load_sources(args.sales, args.products)
    fact, dprod, dcust, ddate = clean_and_transform(sales, products)
    load_to_postgres(fact, dprod, dcust, ddate, args.pg_url, args.schema)

    print("ETL complete. Tables: fact_sales, dim_product, dim_customer, dim_date.")
    print("Analytics views: v_daily_revenue, v_sales_by_category, v_top5_customers.")

if __name__ == "__main__":
    main()