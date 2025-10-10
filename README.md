# Retail Data Pipeline (SQLite + Streamlit)

**Course:** Digital Business Analytics (DS-464)  
**Instructor:** Sir Hafiz Syed Muhammad Muslim  

## Team

| Name | Registration # |
|------|-----------------|
| Muhammad Arsal | 2022350 |
| Ahmed Musharaf | 2022067 |
| Saaim Ali Khan | 2022519 |
| Manal Ahsan | 2022279 |
| Amaan Zahir Sadiq | 2022902 |

---

## Overview
End-to-end ETL and analytics for retail sales: extract CSV/JSON, transform with Pandas, load to SQLite (star schema), and visualize in Streamlit.

---

## Tech Stack
Python, Pandas, SQLite, Streamlit, Altair

---

## Quick Start
```powershell
python -m pip install pandas streamlit altair
python pipeline_sqlite.py --sales superstore_sales.csv --products superstore_products.json --db retail.sqlite
streamlit run streamlit_app.py
```
In the app sidebar, set Database Path to `retail.sqlite`, then click Load Data.

---

## Data Model
**Fact:** `fact_sales (order_id, order_date, unit_price, quantity, line_item_total, date_key, customer_key, product_key)`  

**Dimensions:**  
- `dim_product (product_key, product_name, category)`  
- `dim_customer (customer_key, customer_name)`  
- `dim_date (date_key, date, year, month, day, weekday_name)`  

**Views:** `v_daily_revenue`, `v_sales_by_category`, `v_top5_customers`

---

## Dashboard Features
- KPIs: Total Revenue, Avg Daily Revenue, Days Tracked, Top Customer Spend  
- Charts: Daily Revenue Trend (line), Sales by Category (bar), Top 5 Customers (table + bar)

---

## Folder Structure
```
C:\Users\ahmed\Downloads\DBA
│   pipeline_sqlite.py
│   streamlit_app.py
│   ddl_and_queries_sqlite.sql
│   retail.sqlite
│   superstore_sales.csv
│   superstore_products.json
│   README.md
│
└───Screenshots
    Picture1.png ... Picture9.png
```

---

## Insights
- Technology and Furniture lead revenue.  
- Mid-May revenue peak suggests seasonal demand.  
- Top customer: Zain Butt (~Rs. 500K).

Suggestions: prioritize high-performing categories, add loyalty programs, plan promotions for peak periods.

---

## Troubleshooting
| Issue | Fix |
|-------|-----|
| DB not found | Re-run ETL pipeline |
| Import errors | `pip install pandas streamlit altair` |
| Empty visuals | Check data exists in SQLite |
| Port in use | `streamlit run streamlit_app.py --server.port 8502` |

---

## Future Scope
- Filters and export options  
- Forecasting and clustering  
- Incremental loads and scheduling  
- Integration with Power BI / Tableau

---

**Submitted by:** Team BW  
Digital Business Analytics (DS-464)  
Instructor: Sir Hafiz Syed Muhammad Muslim
