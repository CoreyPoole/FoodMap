import streamlit as st
import queries
import ui

conn = ui.setup("04 / Retailer mix by county", "Compare the composition of SNAP-authorized retailers across counties.")

with st.form("q4_sql"):
    min_stores = st.number_input("Minimum stores per county", 1, 10000, 10, 1)
    st.form_submit_button("Run query", type="primary")
df = queries.store_mix_by_county(conn, min_stores)
ui.show_results(df, "store_mix.csv", "counties")
if not df.empty:
    st.subheader("Retailer composition")
    st.caption("Categories overlap: supermarkets are also counted among likely fresh-produce retailers.")
    chart = df.set_index("county")[["pct_supermarket", "pct_convenience_or_dollar", "pct_fresh"]]
    chart = chart.rename(columns={"pct_supermarket": "Supermarkets",
                                  "pct_convenience_or_dollar": "Convenience / dollar",
                                  "pct_fresh": "Likely fresh produce"})
    st.bar_chart(chart, stack=False, y_label="Share of retailers (%)",
                 color=["#246B52", "#BD8550", "#7F9B8B"])
ui.show_sql(queries.Q4_SQL)
