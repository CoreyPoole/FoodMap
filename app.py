"""FoodMap overview and public-source data inventory."""
from pathlib import Path

import pandas as pd
import streamlit as st

import ui

conn = ui.setup(
    "FoodMap",
    "A regional food-access analysis platform for researchers, planners and communities.",
)

st.markdown(
    "Explore how household income, grocery availability and transportation intersect. "
    "FoodMap brings public datasets into one relational database to help identify "
    "communities that may benefit from improved food access."
)

st.subheader("Dataset overview")
metrics = [
    ("Areas", "Areas"),
    ("Retailers", "Stores"),
    ("Transit stops", "TransitStops"),
    ("Retailer–stop links", "StoreStopAccess"),
]
for col, (label, table) in zip(st.columns(4), metrics):
    count = conn.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
    col.metric(label, f"{count:,}")

st.divider()
st.subheader("Explore the data")
left, right = st.columns(2)
with left:
    st.markdown("**01 / Food-desert candidates**")
    st.write("Find areas below an income threshold and a selected density of likely fresh-produce retailers.")
    st.markdown("**02 / Transportation gaps**")
    st.write("Identify areas with limited vehicle access and no qualifying retailer near a transit stop.")
    st.markdown("**03 / SNAP near transit**")
    st.write("Locate SNAP retailers within an estimated walking distance of a stop.")
with right:
    st.markdown("**04 / Retailer mix**")
    st.write("Compare supermarket, convenience and likely fresh-produce retailer shares by county.")
    st.markdown("**05 / Access-gap ranking**")
    st.write("Prioritize areas using a configurable score based on poverty, vehicles and retailer scarcity.")
    st.markdown("**Maps and data management**")
    st.write("Explore geographic patterns or browse, add, edit and remove database records.")

st.divider()
st.subheader("Data and methodology")
st.write(
    "The current regional study covers Bexar, Comal and Guadalupe counties, Texas. "
    "The project establishes a reproducible foundation for future work in rural and underserved communities."
)
st.caption(
    "FoodMap identifies screening candidates, not official food-desert classifications. "
    "Fresh-produce availability is inferred from retailer type; walking distances are estimates."
)
meta = ui.read_manifest()
if meta:
    with st.expander("Source information and USDA Atlas reference"):
        st.json(meta)
        atlas = Path(meta["atlas_reference"])
        if not atlas.is_file():
            # A copied database may have a manifest with the original absolute path.
            atlas = Path(__file__).resolve().parent / "real_data" / "usda_atlas_reference.csv"
        if atlas.is_file():
            st.dataframe(pd.read_csv(atlas, dtype=str), hide_index=True, use_container_width=True)
            st.download_button("Download USDA Atlas reference (CSV)", atlas.read_bytes(),
                               "usda_atlas_reference.csv", "text/csv")
        else:
            st.caption("The Atlas reference CSV is not available at the recorded location.")
        st.caption("USDA reference indicators are separate from FoodMap's custom screening estimates.")
conn.close()
