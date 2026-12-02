import streamlit as st
import queries
import ui

conn = ui.setup("01 / Food-desert candidates", "Identify lower-income areas with fewer likely fresh-produce retailers.")

with st.form("q1_sql"):
    max_income = st.number_input("Median income below ($)", 0.0, 500000.0, 40000.0, 1000.0)
    max_per_10k = st.number_input("Fresh-produce stores per 10,000 residents below", 0.0, 100.0, 2.0, 0.25)
    st.form_submit_button("Run query", type="primary")
df = queries.food_desert_candidates(conn, max_income, max_per_10k)
ui.show_results(df, "food_desert_candidates.csv", "census tracts")

ui.show_sql(queries.Q1_SQL)
