# 🧩 Class Activity 5 — Setting up a Data Pipeline from Scratch
**Course:** Digital Business Analytics (DS-464)  
**Instructor:** Sir Hafiz Syed Muhammad Muslim  
**Team Name:** Team BW  

| Name | Reg# |
|------|------|
| Muhammad Arsal | 2022350 |
| Ahmed Musharaf | 2022067 |
| Saaim Ali Khan | 2022519 |
| Manal Ahsan | 2022279 |
| Amaan Zahir Sadiq | 2022902 |

---

## 📌 Project Overview
This activity demonstrates building a **complete end-to-end data pipeline** from scratch using Python, SQLite, and Streamlit.

The pipeline extracts, transforms, and loads (ETL) raw retail sales data into a **star-schema model**. Analytical queries and an interactive dashboard were then created to visualize key business insights.

---

## 🧱 Components

| Phase | Description | Deliverables |
|--------|--------------|--------------|
| **1. Extract & Transform** | Python ETL script reads CSV & JSON files, cleans data, computes totals, and merges product information. | `pipeline_sqlite.py`, `superstore_sales.csv`, `superstore_products.json` |
| **2. Load & Model** | Structured into Fact & Dimension tables and saved into SQLite DB. | `retail.sqlite`, `ddl_and_queries_sqlite.sql` |
| **3. Analyze & Visualize** | Streamlit dashboard connects to SQLite DB and shows interactive visuals. | `streamlit_app.py`, screenshots |
| **4. Document & Present** | This README + screenshots and optional walkthrough video. | `README.md`, screenshots/video |

---

## ⚙️ Setup Instructions

### 1️⃣ Install required packages
```bash
python -m pip install pandas streamlit altair
```

### 2️⃣ Run ETL
```bash
python pipeline_sqlite.py --sales superstore_sales.csv --products superstore_products.json --db retail.sqlite
```
✅ Output: `Done. SQLite DB created at: ...\retail.sqlite`

### 3️⃣ Launch Dashboard
```bash
python -m streamlit run streamlit_app.py
```
Enter:  
```
retail.sqlite
```
Then click **Load Data** to view visuals.

---

## 📊 Dashboard Visuals

1. **Daily Revenue** – Line chart showing daily sales trend  
2. **Sales by Category** – Bar chart comparing product categories  
3. **Top 5 Customers** – Table displaying highest spenders  

---

## 💡 Insights

- **Technology** and **Furniture** categories generate the most revenue.  
- Noticeable **revenue spikes in mid-May**, suggesting seasonal demand.  
- **Top customer Zain Butt** contributes over **Rs. 500K** in total sales.  

---

## 📁 Folder Structure
```
DBA/
│
├── pipeline_sqlite.py
├── ddl_and_queries_sqlite.sql
├── superstore_sales.csv
├── superstore_products.json
├── retail.sqlite
├── streamlit_app.py
├── README.md
└── screenshots/
    ├── install.png
    ├── etl_done.png
    ├── retail_file.png
    ├── daily_revenue.png
    ├── sales_by_category.png
    └── top5_customers.png
```

---

## 🏁 Conclusion
This project demonstrates an end-to-end ETL and visualization process using lightweight tools.  
It showcases practical skills in **data wrangling, SQL modeling, and business analytics visualization.**

---

📅 **Submitted by:** *Team BW — Digital Business Analytics (DS-464)*  
🧠 *Instructor:* Sir Hafiz Syed Muhammad Muslim  
