import streamlit as st
import queries
import ui

conn = ui.setup("05 / Access-gap ranking", "Rank census tracts by poverty, vehicle access and likely fresh-retailer scarcity.")
d = queries.DEFAULT_WEIGHTS
with st.form("q5_sql"):
    top_n = st.number_input("Show the top N areas", 1, 500, 10, 1)
    with st.expander("Score settings"):
        w_p = st.number_input("Weight: poverty", 0.0, 1.0, d["w_poverty"], 0.05)
        w_v = st.number_input("Weight: no vehicle", 0.0, 1.0, d["w_vehicle"], 0.05)
        w_s = st.number_input("Weight: store scarcity", 0.0, 1.0, d["w_stores"], 0.05)
        ref = st.number_input("Adequate fresh stores per 10k", 0.5, 50.0, queries.DEFAULT_REF_DENSITY, 0.5)
    st.form_submit_button("Run query", type="primary")
df = queries.access_gap_ranking(conn, top_n, ref, w_poverty=w_p, w_vehicle=w_v, w_stores=w_s)
ui.show_results(df, "access_gap_ranking.csv", "census tracts")
if not df.empty:
    ui.show_gap_chart(df)
st.caption("Score = weighted poverty + no-vehicle percentage + fresh-store scarcity. Higher = larger gap.")
ui.show_sql(queries.Q5_SQL)
