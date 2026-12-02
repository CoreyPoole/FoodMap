import streamlit as st
import queries
import ui

conn = ui.setup("03 / SNAP near transit", "Find SNAP retailers within an estimated walking distance of transit.")
zips = [r[0] for r in conn.execute("SELECT DISTINCT zip_code FROM Areas ORDER BY zip_code")]
with st.form("q3_sql"):
    walk = st.number_input("Walking distance (meters)", 50, 2000, 500, 50)
    zip_code = st.selectbox("Area ZIP (approximate)", [""] + zips, format_func=lambda z: z or "All ZIP codes")
    st.form_submit_button("Run query", type="primary")
df = queries.snap_stores_near_transit(conn, walk, zip_code)
ui.show_results(df, "snap_near_transit.csv", "retailers")

ui.show_sql(queries.Q3_SQL)
