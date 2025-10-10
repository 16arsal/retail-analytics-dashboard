
import sqlite3
import pandas as pd
import streamlit as st
import altair as alt

st.title("Retail Mini-Dashboard (SQLite)")

db = st.text_input("SQLite file path", "retail.sqlite")
if st.button("Load Data"):
    try:
        with sqlite3.connect(db) as conn:
            daily = pd.read_sql_query("SELECT * FROM v_daily_revenue", conn, parse_dates=["date"])
            bycat = pd.read_sql_query("SELECT * FROM v_sales_by_category", conn, parse_dates=["date"])
            top5 = pd.read_sql_query("SELECT * FROM v_top5_customers", conn)

        st.subheader("Daily Revenue")
        chart1 = alt.Chart(daily).mark_line().encode(x="date:T", y="revenue:Q")
        st.altair_chart(chart1, use_container_width=True)

        st.subheader("Sales by Category")
        chart2 = alt.Chart(bycat).mark_bar().encode(x="category:N", y="revenue:Q", color="category:N")
        st.altair_chart(chart2, use_container_width=True)

        st.subheader("Top 5 Customers")
        st.dataframe(top5)
    except Exception as e:
        st.error(str(e))
