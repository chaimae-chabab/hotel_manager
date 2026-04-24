import streamlit as st
import pandas as pd
from sqlalchemy import text
from db.engine import get_engine

# Page configuration
st.set_page_config(
    page_title="DB Hotel - Agencies",
    page_icon="🏨",
    layout="wide",
)

st.title("Travel Agencies")

st.markdown("""
This page displays information about travel agencies associated with the hotel.
It includes key metrics, geographic locations, and a searchable table of agencies.
""")

# Database engine
engine = get_engine()

# KPIs
st.subheader("Key Indicators")

query = """
SELECT
    (SELECT COUNT(*) FROM TRAVEL_AGENCY) AS nb_agences,
    (SELECT COUNT(*) FROM CITY) AS nb_villes,
    (
        SELECT C.Name
        FROM TRAVEL_AGENCY T
        JOIN CITY C ON T.City_Address = C.Name
        GROUP BY C.Name
        ORDER BY COUNT(*) DESC
        LIMIT 1
    ) AS top_city
"""
kpi = pd.read_sql(query, engine).iloc[0]

# Show KPIs using three Metric widgets
c1, c2, c3 = st.columns(3)
c1.metric("Agencies", kpi.nb_agences)
c2.metric("Available Cities", kpi.nb_villes)
c3.metric("Top City", kpi.top_city or "None")

# City filter input
st.subheader("Search Agencies")
city_filter = st.text_input("Search by City (e.g., Rabat)")

# Query agency data
query = """
SELECT
    T.CodA AS AgencyCode,
    T.Tel AS PhoneNumber,
    T.WebSite AS Website,
    CONCAT(
        T.Num_Address, ' ',
        T.Street_Address, ', ',
        T.ZIP_Address, ' ',
        C.Name
    ) AS FullAddress,
    C.Name AS CityName,
    CAST(C.Latitude AS FLOAT) AS lat,
    CAST(C.Longitude AS FLOAT) AS lon
FROM TRAVEL_AGENCY T
JOIN CITY C ON T.City_Address = C.Name
"""

params = {}
if city_filter:
    query += " WHERE C.Name LIKE :city"
    params["city"] = f"%{city_filter}%"

df = pd.read_sql(text(query), engine, params=params)

# Layout: Map and Table
col_map, col_table = st.columns([1, 2])

# Map visualization
with col_map:
    st.subheader("Location")
    if not df.empty:
        st.map(df[["lat", "lon"]])
    else:
        st.warning("No geographic data available.")

# Table of agency details
with col_table:
    st.subheader("Detailed Information")
    if not df.empty:
        st.dataframe(
            df[["AgencyCode", "FullAddress", "PhoneNumber", "Website"]],
            use_container_width=True,
            hide_index=True,
        )
    else:
        st.info("No agencies match your search.")
