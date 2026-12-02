"""Shared layout, data provenance and presentation helpers."""
import json
from pathlib import Path

import streamlit as st

from db import DB_PATH, ensure_db, get_conn

COLUMN_LABELS = {
    "area_id": "Area ID",
    "store_id": "Store ID",
    "stop_id": "Stop ID",
    "type_id": "Type ID",
    "zip_code": "Area ZIP",
    "county": "County",
    "population": "Population",
    "median_income": "Median income ($)",
    "poverty_rate": "Poverty (%)",
    "pct_households_no_vehicle": "No vehicle (%)",
    "fresh_stores": "Likely fresh retailers",
    "fresh_stores_per_10k": "Likely fresh retailers / 10k",
    "fresh_stores_in_area": "Likely fresh retailers in area",
    "transit_stops": "Transit stops",
    "name": "Store name",
    "address": "Address",
    "type_name": "Store type",
    "accepts_snap": "Accepts SNAP",
    "sells_fresh_produce": "Likely fresh produce",
    "latitude": "Latitude",
    "longitude": "Longitude",
    "stop_name": "Transit stop",
    "nearest_stop": "Nearest transit stop",
    "walk_distance_m": "Estimated walk (m)",
    "rank_by_fresh_share": "Rank",
    "total_stores": "Total retailers",
    "supermarkets": "Supermarkets",
    "convenience_or_dollar": "Convenience / dollar",
    "pct_supermarket": "Supermarket (%)",
    "pct_convenience_or_dollar": "Convenience / dollar (%)",
    "pct_fresh": "Likely fresh produce (%)",
    "access_gap_score": "Access-gap score",
    "stores": "Stores",
    "store_name": "Store name",
}


def read_manifest():
    path = Path(str(DB_PATH) + ".sources.json")
    if not path.exists():
        return None
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError):
        return None


def setup(title, caption=None):
    """Configure a consistent, unbranded page and identify the data source."""
    st.set_page_config(
        page_title="FoodMap" if title == "FoodMap" else f"{title} | FoodMap",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    st.sidebar.markdown("**FoodMap**")
    st.sidebar.caption("Food access and transportation analysis")
    st.title(title)
    if caption:
        st.caption(caption)
    try:
        ensure_db()
    except FileNotFoundError:
        st.error("The requested database does not exist. Import the public data first, or launch the sample database.")
        st.code("python import_real_data.py --accept-via-terms", language="bash")
        st.stop()
    meta = read_manifest()
    if meta:
        st.caption(
            f"Public-source data  |  {meta['region']}  |  {meta['acs']}  |  "
            f"SNAP snapshot: {meta['snap_as_of']}"
        )
        with st.expander("Data coverage and limitations"):
            st.write(meta["limitations"])
            st.caption("Transit data provided by VIA Metropolitan Transit. Local edits may differ from the original import.")
    elif DB_PATH.name == "foodmap.db":
        st.warning("Synthetic demonstration data. These records are not real-world observations.")
    else:
        st.warning("Database provenance is not recorded. Do not treat these records as verified public-source data.")
    st.divider()
    return get_conn()


def show_table(df):
    """Use human-readable headings without altering the underlying CSV data."""
    display = df.rename(columns=COLUMN_LABELS).copy()
    for label in ("Accepts SNAP", "Likely fresh produce"):
        if label in display:
            display[label] = display[label].map({1: "Yes", 0: "No"})
    st.dataframe(display, hide_index=True, use_container_width=True)


def show_results(df, filename, noun="records"):
    st.subheader("Results")
    st.caption(f"{len(df):,} matching {noun}")
    if df.empty:
        st.info("No records match these criteria. Adjust the filters and run the query again.")
        return
    show_table(df)
    st.download_button("Download results (CSV)", df.to_csv(index=False), filename, "text/csv")


def show_sql(sql):
    with st.expander("SQL query"):
        st.code(sql.strip(), language="sql")


def show_gap_chart(df):
    if df.empty:
        return
    chart = df.assign(
        area=[f"{i:02d} | {z} ({a})" for i, (z, a) in enumerate(
            zip(df["zip_code"], df["area_id"]), start=1
        )]
    ).set_index("area")
    st.bar_chart(
        chart["access_gap_score"],
        x_label="Rank | Area ZIP (ID)",
        y_label="Access-gap score",
        color="#246B52",
    )
