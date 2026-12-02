import sqlite3
from contextlib import closing
from pathlib import Path
import pandas as pd
import streamlit as st
import altair as alt

st.set_page_config(
    page_title="Retail Analytics Dashboard",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        font-size: 1rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-container {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown('<p class="main-header">Retail Analytics Dashboard</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Digital Business Analytics - Team BW</p>', unsafe_allow_html=True)

with st.sidebar:
    st.header("Configuration")
    db = st.text_input("SQLite Database Path", "retail.sqlite", help="Enter the path to your SQLite database file")
    
    st.markdown("---")
    st.subheader("About")
    st.info("""
    This dashboard provides analytical insights into retail sales data including:
    - Revenue trends over time
    - Category performance analysis
    - Top customer identification
    """)
    
    load_button = st.button("Load Data", type="primary")

if load_button:
    try:
        database_uri = Path(db).expanduser().resolve().as_uri() + "?mode=ro"
        with closing(sqlite3.connect(database_uri, uri=True)) as conn:
            daily = pd.read_sql_query("SELECT * FROM v_daily_revenue", conn, parse_dates=["date"])
            bycat = pd.read_sql_query("SELECT * FROM v_sales_by_category", conn, parse_dates=["date"])
            top5 = pd.read_sql_query("SELECT * FROM v_top5_customers", conn)
            
            total_revenue = daily['revenue'].sum()
            avg_daily_revenue = daily['revenue'].mean()
            total_days = len(daily)
            top_customer_spend = top5['total_spend'].iloc[0] if not top5.empty else 0

        st.success("Data loaded successfully!")
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Total Revenue", f"Rs. {total_revenue:,.2f}")
        with col2:
            st.metric("Avg Daily Revenue", f"Rs. {avg_daily_revenue:,.2f}")
        with col3:
            st.metric("Days Tracked", f"{total_days}")
        with col4:
            st.metric("Top Customer Spend", f"Rs. {top_customer_spend:,.2f}")
        
        st.markdown("---")
        
        st.subheader("Daily Revenue Trend")
        st.caption("Track daily revenue performance over time")
        chart1 = alt.Chart(daily).mark_line(point=True, color="#1f77b4").encode(
            x=alt.X("date:T", title="Date"),
            y=alt.Y("revenue:Q", title="Revenue (Rs.)", axis=alt.Axis(format=',.0f')),
            tooltip=[
                alt.Tooltip("date:T", title="Date", format="%Y-%m-%d"),
                alt.Tooltip("revenue:Q", title="Revenue", format=",.2f")
            ]
        ).properties(height=400).interactive()
        st.altair_chart(chart1, use_container_width=True)
        
        st.markdown("---")
        
        col_left, col_right = st.columns(2)
        
        with col_left:
            st.subheader("Sales by Category")
            st.caption("Compare revenue across product categories")
            category_totals = bycat.groupby('category')['revenue'].sum().reset_index()
            chart2 = alt.Chart(category_totals).mark_bar().encode(
                x=alt.X("category:N", title="Category", sort="-y"),
                y=alt.Y("revenue:Q", title="Total Revenue (Rs.)", axis=alt.Axis(format=',.0f')),
                color=alt.Color("category:N", legend=None, scale=alt.Scale(scheme='category10')),
                tooltip=[
                    alt.Tooltip("category:N", title="Category"),
                    alt.Tooltip("revenue:Q", title="Revenue", format=",.2f")
                ]
            ).properties(height=400)
            st.altair_chart(chart2, use_container_width=True)
        
        with col_right:
            st.subheader("Top 5 Customers")
            st.caption("Highest spending customer IDs by total revenue")
            
            top5_display = top5.copy()
            top5_display.columns = ['Customer ID', 'Customer Name', 'Total Spend (Rs.)']
            top5_display['Total Spend (Rs.)'] = top5_display['Total Spend (Rs.)'].apply(lambda x: f"Rs. {x:,.2f}")
            
            st.dataframe(
                top5_display,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "Customer ID": st.column_config.NumberColumn(width="small"),
                    "Customer Name": st.column_config.TextColumn(width="medium"),
                    "Total Spend (Rs.)": st.column_config.TextColumn(width="medium")
                }
            )
            
            top5_chart = top5.copy()
            top5_chart["customer_label"] = (
                top5_chart["customer_name"]
                + " (#"
                + top5_chart["customer_key"].astype(str)
                + ")"
            )

            chart3 = alt.Chart(top5_chart).mark_bar(color="#ff7f0e").encode(
                x=alt.X("total_spend:Q", title="Total Spend (Rs.)", axis=alt.Axis(format=',.0f')),
                y=alt.Y("customer_label:N", title="Customer", sort="-x"),
                tooltip=[
                    alt.Tooltip("customer_name:N", title="Customer"),
                    alt.Tooltip("customer_key:Q", title="Customer ID", format=".0f"),
                    alt.Tooltip("total_spend:Q", title="Total Spend", format=",.2f")
                ]
            ).properties(height=250)
            st.altair_chart(chart3, use_container_width=True)
        
        st.markdown("---")
        st.caption("Data Source: Superstore Sales Dataset | Dashboard built with Streamlit & Altair")
        
    except Exception as e:
        st.error(f"Error loading data: {str(e)}")
        st.info("Please ensure the database file exists and contains the required views.")
else:
    st.info("Click 'Load Data' in the sidebar to begin analyzing your retail data.")
