# Retail Data Pipeline and Analytics Dashboard# Class Activity 5: Setting up a Data Pipeline from Scratch# Retail Data Pipeline and Analytics Dashboard# Retail Data Pipeline and Analytics Dashboard# Class Activity 5: Setting up a Data Pipeline from Scratch



**Course:** Digital Business Analytics (DS-464)  

**Team:** Team BW | **Instructor:** Sir Hafiz Syed Muhammad Muslim

**Course:** Digital Business Analytics (DS-464)  

**Members:** Muhammad Arsal (2022350), Ahmed Musharaf (2022067), Saaim Ali Khan (2022519), Manal Ahsan (2022279), Amaan Zahir Sadiq (2022902)

**Instructor:** Sir Hafiz Syed Muhammad Muslim  

---

**Team Name:** Team BW  **Course:** Digital Business Analytics (DS-464)  **Course:** Digital Business Analytics (DS-464)  

## Overview



End-to-end ETL pipeline that extracts retail sales data from CSV/JSON sources, transforms it into a star schema data warehouse (SQLite), and visualizes insights through an interactive Streamlit dashboard.

## Team Members**Instructor:** Sir Hafiz Syed Muhammad Muslim  

**Tech Stack:** Python, Pandas, SQLite, Streamlit, Altair



---

| Name | Reg# |**Team:** Team BW  **Course:** Digital Business Analytics (DS-464)  **Instructor:** Sir Hafiz Syed Muhammad Muslim  

## Quick Start

|------|------|

**1. Install Dependencies**

```bash| Muhammad Arsal | 2022350 |

python -m pip install pandas streamlit altair

```| Ahmed Musharaf | 2022067 |



**2. Run ETL Pipeline**| Saaim Ali Khan | 2022519 |## Team Members**Instructor:** Sir Hafiz Syed Muhammad Muslim  **Team Name:** Team BW  

```bash

python pipeline_sqlite.py --sales superstore_sales.csv --products superstore_products.json --db retail.sqlite| Manal Ahsan | 2022279 |

```

| Amaan Zahir Sadiq | 2022902 |

**3. Launch Dashboard**

```bash

streamlit run streamlit_app.py

```---| Name | Registration Number |**Team Name:** Team BW  

Enter `retail.sqlite` as database path and click **Load Data**.



---

## Project Overview|------|---------------------|

## Data Model



- **Fact Table:** `fact_sales` (order transactions)

- **Dimensions:** `dim_product`, `dim_customer`, `dim_date`This activity demonstrates building a complete end-to-end data pipeline from scratch using Python, SQLite, and Streamlit.| Muhammad Arsal | 2022350 || Name | Reg# |

- **Views:** `v_daily_revenue`, `v_sales_by_category`, `v_top5_customers`



---

The pipeline extracts, transforms, and loads (ETL) raw retail sales data into a star-schema model. Analytical queries and an interactive dashboard were then created to visualize key business insights.| Ahmed Musharaf | 2022067 |

## Dashboard Features



- **Metrics:** Total Revenue, Avg Daily Revenue, Days Tracked, Top Customer Spend

- **Charts:** Daily Revenue Trend, Sales by Category, Top 5 Customers---| Saaim Ali Khan | 2022519 |## Team Members|------|------|



---



## Key Insights## Components| Manal Ahsan | 2022279 |



- Technology and Furniture are top-performing categories

- Revenue peaks in mid-May (seasonal pattern)

- Top customer Zain Butt: Rs. 500K+ in sales| Phase | Description | Deliverables || Amaan Zahir Sadiq | 2022902 || Muhammad Arsal | 2022350 |



---|--------|--------------|--------------|



## Files| **1. Extract & Transform** | Python ETL script reads CSV & JSON files, cleans data, computes totals, and merges product information. | `pipeline_sqlite.py`, `superstore_sales.csv`, `superstore_products.json` |



```| **2. Load & Model** | Structured into Fact & Dimension tables and saved into SQLite DB. | `retail.sqlite`, `ddl_and_queries_sqlite.sql` |

pipeline_sqlite.py          # ETL script

ddl_and_queries_sqlite.sql  # Database schema| **3. Analyze & Visualize** | Streamlit dashboard connects to SQLite DB and shows interactive visuals. | `streamlit_app.py`, screenshots |---| Name | Registration Number || Ahmed Musharaf | 2022067 |

streamlit_app.py            # Dashboard

superstore_sales.csv        # Sales data| **4. Document & Present** | This README + screenshots and optional walkthrough video. | `README.md`, screenshots/video |

superstore_products.json    # Product data

retail.sqlite               # Generated database

```

---

---

## Overview|------|---------------------|| Saaim Ali Khan | 2022519 |

**Team BW** | Digital Business Analytics (DS-464)

## Setup Instructions



### Install required packages

This project implements an end-to-end ETL pipeline for retail sales analytics. Raw transaction data is extracted from CSV and JSON sources, transformed through cleaning and enrichment processes, and loaded into a SQLite data warehouse using a star schema model. An interactive Streamlit dashboard provides visualization and analysis capabilities.| Muhammad Arsal | 2022350 || Manal Ahsan | 2022279 |

```bash

python -m pip install pandas streamlit altair

```

**Technology Stack:**| Ahmed Musharaf | 2022067 || Amaan Zahir Sadiq | 2022902 |

### Run ETL

- Python 3.x with Pandas for data processing

```bash

python pipeline_sqlite.py --sales superstore_sales.csv --products superstore_products.json --db retail.sqlite- SQLite for data storage| Saaim Ali Khan | 2022519 |

```

- Streamlit and Altair for web-based visualization

Output: `Done. SQLite DB created at: ...\retail.sqlite`

| Manal Ahsan | 2022279 |---

### Launch Dashboard

---

```bash

python -m streamlit run streamlit_app.py| Amaan Zahir Sadiq | 2022902 |

```

## Data Architecture

Enter:  

```## Project Overview

retail.sqlite

```### Star Schema Model



Then click **Load Data** to view visuals.---This activity demonstrates building a **complete end-to-end data pipeline** from scratch using Python, SQLite, and Streamlit.



---**Fact Table:**



## Dashboard Visuals- `fact_sales` - Transaction records with measures (unit_price, quantity, line_item_total)



1. **Daily Revenue** – Line chart showing daily sales trend  

2. **Sales by Category** – Bar chart comparing product categories  

3. **Top 5 Customers** – Table displaying highest spenders  **Dimension Tables:**## Executive SummaryThe pipeline extracts, transforms, and loads (ETL) raw retail sales data into a **star-schema model**. Analytical queries and an interactive dashboard were then created to visualize key business insights.



---- `dim_product` - Product attributes (product_key, product_name, category)



## Insights- `dim_customer` - Customer information (customer_key, customer_name)



- **Technology** and **Furniture** categories generate the most revenue.  - `dim_date` - Time dimension (date, date_key, year, quarter, month, day, weekday_name)

- Noticeable **revenue spikes in mid-May**, suggesting seasonal demand.  

- **Top customer Zain Butt** contributes over **Rs. 500K** in total sales.  This project demonstrates a complete end-to-end data pipeline implementation for retail analytics. The system extracts raw sales data from multiple sources, transforms it into a structured data warehouse model, and provides interactive visualizations through a modern web dashboard.---



---**Analytical Views:**



## Folder Structure- `v_daily_revenue` - Daily aggregated sales



```- `v_sales_by_category` - Revenue by product category

DBA/

│- `v_top5_customers` - Top customers by total spendThe solution employs Python for ETL processing, SQLite for data storage, and Streamlit for the presentation layer, showcasing industry-standard practices in data engineering and business intelligence.## Components

├── pipeline_sqlite.py

├── ddl_and_queries_sqlite.sql

├── superstore_sales.csv

├── superstore_products.json---

├── retail.sqlite

├── streamlit_app.py

├── README.md

└── screenshots/## Installation---| Phase | Description | Deliverables |

    ├── install.png

    ├── etl_done.png

    ├── retail_file.png

    ├── daily_revenue.png### Prerequisites|--------|--------------|--------------|

    ├── sales_by_category.png

    └── top5_customers.png- Python 3.7 or higher

```

- pip package manager## Project Architecture| **1. Extract & Transform** | Python ETL script reads CSV & JSON files, cleans data, computes totals, and merges product information. | `pipeline_sqlite.py`, `superstore_sales.csv`, `superstore_products.json` |

---



## Conclusion

### Install Dependencies| **2. Load & Model** | Structured into Fact & Dimension tables and saved into SQLite DB. | `retail.sqlite`, `ddl_and_queries_sqlite.sql` |

This project demonstrates an end-to-end ETL and visualization process using lightweight tools.  

It showcases practical skills in **data wrangling, SQL modeling, and business analytics visualization.**



---```bash### Technology Stack| **3. Analyze & Visualize** | Streamlit dashboard connects to SQLite DB and shows interactive visuals. | `streamlit_app.py`, screenshots |



**Submitted by:** Team BW — Digital Business Analytics (DS-464)  python -m pip install pandas streamlit altair

**Instructor:** Sir Hafiz Syed Muhammad Muslim

```| **4. Document & Present** | This README + screenshots and optional walkthrough video. | `README.md`, screenshots/video |



---- **ETL Processing:** Python 3.x with Pandas



## Usage- **Data Storage:** SQLite Database---



### Step 1: Run ETL Pipeline- **Visualization:** Streamlit Web Framework with Altair Charts



```bash- **Data Modeling:** Star Schema Design Pattern## Setup Instructions

python pipeline_sqlite.py --sales superstore_sales.csv --products superstore_products.json --db retail.sqlite

```



This command:### Pipeline Components### Install required packages

- Loads and validates source data

- Cleans and transforms records```bash

- Creates fact and dimension tables

- Generates analytical views| Component | Purpose | Key Files |python -m pip install pandas streamlit altair

- Establishes database indexes

|-----------|---------|-----------|```

Expected output: `Done. SQLite DB created at: [path]\retail.sqlite`

| **Data Extraction** | Read and parse source files (CSV, JSON) | `superstore_sales.csv`, `superstore_products.json` |

### Step 2: Launch Dashboard

| **Data Transformation** | Clean, validate, and enrich data | `pipeline_sqlite.py` |### Run ETL

```bash

streamlit run streamlit_app.py| **Data Loading** | Populate fact and dimension tables | `pipeline_sqlite.py` |```bash

```

| **Data Modeling** | Define schema and analytical views | `ddl_and_queries_sqlite.sql` |python pipeline_sqlite.py --sales superstore_sales.csv --products superstore_products.json --db retail.sqlite

The application opens at `http://localhost:8501`

| **Visualization** | Interactive analytics dashboard | `streamlit_app.py` |```

### Step 3: View Analytics

| **Documentation** | Project overview and instructions | `README.md` |Output: `Done. SQLite DB created at: ...\retail.sqlite`

1. Verify database path in sidebar (default: retail.sqlite)

2. Click "Load Data" button

3. Explore visualizations and metrics

---### Launch Dashboard

---

```bash

## Dashboard Features

## Data Modelpython -m streamlit run streamlit_app.py

**Key Metrics:**

- Total Revenue```

- Average Daily Revenue

- Days Tracked### Star Schema DesignEnter:  

- Top Customer Spend

```

**Visualizations:**

- Daily Revenue Trend (line chart with tooltips)The project implements a dimensional data model following star schema principles:retail.sqlite

- Sales by Category (bar chart)

- Top 5 Customers (table and bar chart)```



All charts are interactive with hover details and responsive layouts.**Fact Table:**Then click **Load Data** to view visuals.



---- `fact_sales` - Contains transactional sales data with foreign keys to dimension tables



## ETL Pipeline Details---



**Extract:****Dimension Tables:**

- CSV parsing for sales transactions

- JSON parsing for product catalog- `dim_product` - Product master data (ID, name, category)## Dashboard Visuals

- Data type validation

- `dim_customer` - Customer information (ID, name)

**Transform:**

- Column name standardization- `dim_date` - Date dimension with hierarchical attributes (year, quarter, month, day, weekday)1. **Daily Revenue** – Line chart showing daily sales trend  

- Missing value imputation (linear interpolation)

- Date parsing and normalization2. **Sales by Category** – Bar chart comparing product categories  

- Discount calculation and line total computation

- Dimension key generation**Analytical Views:**3. **Top 5 Customers** – Table displaying highest spenders  



**Load:**- `v_daily_revenue` - Aggregated daily sales performance

- Table creation with appropriate data types

- Bulk insert operations- `v_sales_by_category` - Revenue breakdown by product category---

- Foreign key indexing

- View materialization- `v_top5_customers` - Top five customers ranked by total spending



---## Insights



## File Structure---



```- **Technology** and **Furniture** categories generate the most revenue.  

DBA/

├── pipeline_sqlite.py              ETL processing script## Installation and Setup- Noticeable **revenue spikes in mid-May**, suggesting seasonal demand.  

├── ddl_and_queries_sqlite.sql      Schema definitions

├── streamlit_app.py                Dashboard application- **Top customer Zain Butt** contributes over **Rs. 500K** in total sales.  

├── superstore_sales.csv            Sales transaction data

├── superstore_products.json        Product master data### Prerequisites

├── retail.sqlite                   Generated database

├── README.md                       Documentation---

└── Screenshots/                    Dashboard screenshots

```- Python 3.7 or higher



---- pip package manager## Folder Structure



## Technical Details- SQLite (bundled with Python)```



**Data Quality:**DBA/

- Automated handling of missing values

- Type conversion with error handling### Step 1: Install Dependencies│

- Date format standardization

├── pipeline_sqlite.py

**Performance:**

- Indexed foreign keys for join optimization```bash├── ddl_and_queries_sqlite.sql

- Pre-aggregated views for common queries

- Batch loading for efficiencypython -m pip install pandas streamlit altair├── superstore_sales.csv



**Scalability:**```├── superstore_products.json

- Architecture supports migration to PostgreSQL/MySQL

- Incremental loading can be implemented├── retail.sqlite

- Compatible with orchestration tools (Airflow, Prefect)

### Step 2: Execute ETL Pipeline├── streamlit_app.py

---

├── README.md

## Key Insights

Run the data pipeline to extract, transform, and load the data:└── screenshots/

- Technology and Furniture categories generate highest revenue

- Revenue peaks observed in mid-May indicating seasonal patterns    ├── install.png

- Top 5 customers contribute significantly to total sales

- Customer Zain Butt accounts for over Rs. 500,000 in purchases```bash    ├── etl_done.png



**Recommendations:**python pipeline_sqlite.py --sales superstore_sales.csv --products superstore_products.json --db retail.sqlite    ├── retail_file.png

- Focus inventory on high-performing categories

- Implement loyalty programs for top customers```    ├── daily_revenue.png

- Schedule promotions during historical peak periods

- Expand successful product categories    ├── sales_by_category.png



---**Expected Output:**    └── top5_customers.png



## Troubleshooting``````



**Database not found:** Ensure ETL pipeline completed successfully and retail.sqlite existsDone. SQLite DB created at: C:\path\to\retail.sqlite



**Import errors:** Verify dependencies installed with `pip list````---



**Empty visualizations:** Confirm database contains data using SQLite client



**Port conflict:** Use alternate port with `streamlit run streamlit_app.py --server.port 8502`This command will:## Conclusion



---1. Read source data filesThis project demonstrates an end-to-end ETL and visualization process using lightweight tools.  



## References2. Perform data cleaning and validationIt showcases practical skills in **data wrangling, SQL modeling, and business analytics visualization.**



- Python: https://docs.python.org/3/3. Create dimension and fact tables

- Pandas: https://pandas.pydata.org/docs/

- Streamlit: https://docs.streamlit.io/4. Generate analytical views---

- SQLite: https://www.sqlite.org/docs.html

- Altair: https://altair-viz.github.io/5. Create indexes for query optimization



---**Submitted by:** *Team BW — Digital Business Analytics (DS-464)*  



**Submitted by Team BW**  ### Step 3: Launch Dashboard*Instructor:* Sir Hafiz Syed Muhammad Muslim  

Digital Business Analytics (DS-464)  

Instructor: Sir Hafiz Syed Muhammad Muslim

Start the Streamlit web application:

```bash
streamlit run streamlit_app.py
```

The dashboard will automatically open in your default web browser at `http://localhost:8501`.

### Step 4: Load and Explore Data

1. The database path `retail.sqlite` should be pre-populated in the sidebar
2. Click the "Load Data" button
3. Explore the analytical visualizations and metrics

---

## Dashboard Features

### Key Performance Indicators

The dashboard displays four primary metrics:
- **Total Revenue** - Cumulative sales across all transactions
- **Average Daily Revenue** - Mean daily sales performance
- **Days Tracked** - Data coverage period
- **Top Customer Spend** - Highest individual customer contribution

### Visualizations

**1. Daily Revenue Trend**
- Interactive line chart showing revenue over time
- Identifies seasonal patterns and anomalies
- Tooltip details for precise date and revenue values

**2. Sales by Category**
- Bar chart comparing category performance
- Sorted by revenue to highlight top performers
- Color-coded for easy distinction

**3. Top 5 Customers**
- Ranked table of highest-value customers
- Formatted currency display
- Horizontal bar chart for visual comparison

---

## Data Processing Pipeline

### ETL Workflow

**Extract Phase:**
- Load CSV file containing sales transactions
- Parse JSON file with product information
- Validate data types and handle missing values

**Transform Phase:**
- Standardize column names (lowercase, underscore-separated)
- Convert date strings to datetime objects
- Interpolate and impute missing numeric values
- Calculate line item totals with discount application
- Enrich sales data with product categories
- Generate surrogate keys for dimension tables

**Load Phase:**
- Create SQLite database and tables
- Bulk insert dimension and fact data
- Create indexes on foreign keys
- Define analytical views for reporting

---

## Key Insights and Findings

### Revenue Analysis

- The dataset captures comprehensive retail transactions across multiple product categories
- Technology and Furniture categories consistently drive the highest revenue
- Observable revenue peaks in mid-May suggest seasonal buying patterns or promotional activities

### Customer Behavior

- Customer concentration analysis reveals that top 5 customers contribute significantly to overall revenue
- The highest-value customer (Zain Butt) accounts for over Rs. 500,000 in total sales
- This indicates potential for targeted loyalty programs and personalized marketing strategies

### Operational Recommendations

1. **Inventory Management** - Prioritize stock levels for high-performing categories
2. **Customer Retention** - Implement VIP programs for top-spending customers
3. **Promotional Planning** - Schedule campaigns during historically high-revenue periods
4. **Category Expansion** - Consider expanding product lines in successful categories

---

## File Structure

```
DBA/
│
├── pipeline_sqlite.py              # ETL script for data processing
├── ddl_and_queries_sqlite.sql      # Database schema and view definitions
├── streamlit_app.py                # Interactive dashboard application
│
├── superstore_sales.csv            # Source: Sales transaction data
├── superstore_products.json        # Source: Product master data
├── retail.sqlite                   # Generated: SQLite database
│
├── README.md                       # Project documentation
└── Screenshots/                    # Dashboard screenshots
    ├── Picture1.png
    ├── Picture2.png
    ├── Picture3.png
    ├── Picture4.png
    ├── Picture5.png
    ├── Picture6.png
    ├── Picture7.png
    ├── Picture8.png
    └── Picture9.png
```

---

## Technical Specifications

### Data Quality Measures

- Missing value imputation using linear interpolation
- Median fallback for unrecoverable missing values
- Data type validation and coercion
- Date parsing with error handling

### Performance Optimizations

- Indexed foreign key columns for join performance
- Pre-aggregated views for common analytical queries
- Efficient data types selection (INTEGER, REAL, TEXT)
- Batch loading for improved insert performance

### Scalability Considerations

While SQLite is suitable for this project scope, the architecture can be extended to:
- PostgreSQL or MySQL for multi-user environments
- Cloud data warehouses (Snowflake, BigQuery) for larger datasets
- Incremental ETL for ongoing data updates
- Scheduled pipeline execution via orchestration tools (Airflow, Prefect)

---

## Future Enhancements

### Planned Features

1. **Advanced Analytics**
   - Time series forecasting for revenue prediction
   - Customer segmentation using clustering algorithms
   - Market basket analysis for product recommendations

2. **Dashboard Improvements**
   - Date range filters for flexible time period analysis
   - Category drill-down capabilities
   - Export functionality for reports (PDF, Excel)

3. **Data Pipeline Evolution**
   - Incremental update support (delta loading)
   - Data quality monitoring and alerting
   - Automated pipeline scheduling
   - Error handling and logging framework

4. **Integration Capabilities**
   - REST API for programmatic data access
   - Real-time data ingestion support
   - Integration with business intelligence tools (Tableau, Power BI)

---

## Troubleshooting

### Common Issues and Solutions

**Issue:** Database file not found  
**Solution:** Ensure the ETL pipeline has been executed successfully and `retail.sqlite` exists in the project directory

**Issue:** Package import errors  
**Solution:** Verify all dependencies are installed using `pip list` and reinstall if necessary

**Issue:** Empty visualizations  
**Solution:** Check that the database contains data by querying views directly using a SQLite client

**Issue:** Port already in use (Streamlit)  
**Solution:** Specify a different port using `streamlit run streamlit_app.py --server.port 8502`

---

## Conclusion

This project successfully demonstrates the implementation of a production-ready data pipeline and analytics solution. The system effectively handles data extraction, transformation, loading, and visualization while maintaining code quality, data integrity, and user experience standards.

The star schema design ensures optimal query performance, while the Streamlit dashboard provides stakeholders with intuitive access to critical business insights. This work showcases practical applications of data engineering principles and business analytics methodologies.

---

## References and Resources

- **Python Documentation:** https://docs.python.org/3/
- **Pandas Documentation:** https://pandas.pydata.org/docs/
- **Streamlit Documentation:** https://docs.streamlit.io/
- **SQLite Documentation:** https://www.sqlite.org/docs.html
- **Altair Visualization:** https://altair-viz.github.io/

---

**Submitted by Team BW**  
Digital Business Analytics (DS-464)  
Instructor: Sir Hafiz Syed Muhammad Muslim
