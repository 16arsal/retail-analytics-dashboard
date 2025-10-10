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
An end-to-end ETL and analytics project for retail sales.  
Data is extracted from CSV/JSON, transformed with Pandas, loaded into SQLite (star schema), and visualized through Streamlit.

---

## Tech Stack
Python • Pandas • SQLite • Streamlit • Altair

---

## Quick Start
```bash
python -m pip install pandas streamlit altair
python pipeline_sqlite.py --sales superstore_sales.csv --products superstore_products.json --db retail.sqlite
streamlit run streamlit_app.py
```
When prompted, enter `retail.sqlite` as the database path.

---

## Data Model
**Fact:** `fact_sales (order_id, order_date, unit_price, quantity, line_item_total, date_key, customer_key, product_key)`  

**Dimensions:**  
- `dim_product (product_key, product_name, category)`  
- `dim_customer (customer_key, customer_name)`  
- `dim_date (date_key, date, year, month, day, weekday_name)`  

**Views:**  
`v_daily_revenue`, `v_sales_by_category`, `v_top5_customers`

---

## Dashboard Features
- **KPIs:** Total Revenue • Avg Daily Revenue • Days Tracked • Top Customer Spend  
- **Charts:**  
  - Daily Revenue Trend (line)  
  - Sales by Category (bar)  
  - Top 5 Customers (table + bar)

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
- Technology and Furniture lead in revenue.  
- Revenue peaks mid-May (seasonal demand).  
- Top Customer: Zain Butt (~Rs. 500K sales).  

**Suggestions:**  
Focus inventory on high-performing categories • Add loyalty programs • Schedule peak-period promotions.

---

## Troubleshooting
| Issue | Fix |
|-------|-----|
| DB not found | Re-run ETL pipeline |
| Import errors | `pip install pandas streamlit altair` |
| Empty visuals | Check data in SQLite |
| Port in use | `streamlit run streamlit_app.py --server.port 8502` |

---

## Future Scope
- Add filters & export options  
- Predictive analytics (forecasting, clustering)  
- Incremental data loading & Airflow scheduling  
- Integration with Power BI / Tableau  

---

**Submitted by:** Team BW  
Digital Business Analytics (DS-464)  
Instructor: Sir Hafiz Syed Muhammad Muslim
