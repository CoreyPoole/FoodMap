import streamlit as st
import queries
import ui

conn = ui.setup("02 / Transportation gaps", "Find areas with limited vehicle access and no qualifying retailer near transit.")

with st.form("q2_sql"):
    pct = st.number_input("Households without a vehicle above (%)", 0.0, 100.0, 10.0, 0.5)
    walk = st.number_input("Walking distance (meters)", 50, 2000, 800, 50)
    st.form_submit_button("Run query", type="primary")
df = queries.no_vehicle_no_walkable_fresh(conn, pct, walk)
ui.show_results(df, "no_vehicle_gaps.csv", "census tracts")
st.caption("Walking distance is estimated as straight-line distance × 1.3 (max stored: 2,000 m).")
ui.show_sql(queries.Q2_SQL)
