import streamlit as st
import pandas as pd

from db.engine import get_engine

st.set_page_config(
    page_title="DB Hotel - Reservations",
    page_icon="🏨",
    layout="wide",
)

st.title("Reservations Overview")
st.markdown(
    "This page shows reservation trends and rooms with highest average daily prices per month."
)

engine = get_engine()

# Get list of rooms and agencies for potential booking form
with engine.connect() as conn:
    rooms = pd.read_sql("SELECT CodR FROM ROOM", conn)["CodR"].tolist()
    agencies = pd.read_sql("SELECT CodA FROM TRAVEL_AGENCY", conn)["CodA"].tolist()

# Tabs for separating existing bookings and analytics
tab_bookings, tab_analytics = st.tabs(["Existing Bookings", "Analytics"])

# Tab 1: show all existing bookings
with tab_bookings:
    st.subheader("Existing Reservations")
    with engine.connect() as conn:
        df_bookings = pd.read_sql("SELECT * FROM BOOKING", conn)
    st.dataframe(df_bookings, use_container_width=True)

# Tab 2: analytics on highest average daily cost
with tab_analytics:
    st.subheader("Rooms with Highest Daily Average Cost per Month")

    # Compute average daily cost per room per month
    query_avg = """
    SELECT 
        r.CodR,
        r.Floor AS Etage,
        r.SurfaceArea AS Superficie,
        r.Type,
        MONTH(b.StartDate) AS mois,
        YEAR(b.StartDate) AS annee,
        AVG(b.Cost / DATEDIFF(b.EndDate, b.StartDate)) AS avg_daily_cost
    FROM BOOKING b
    JOIN ROOM r ON b.ROOM_CodR = r.CodR
    WHERE DATEDIFF(b.EndDate, b.StartDate) > 0
    GROUP BY r.CodR, r.Floor, r.SurfaceArea, r.Type, mois, annee
    """

    with engine.connect() as conn:
        df_avg = pd.read_sql(query_avg, conn)

    # Find max average cost per month
    df_max = df_avg.groupby(["annee", "mois"], as_index=False)["avg_daily_cost"].max()

    # Get top rooms by month
    df_monthly = df_avg.merge(
        pd.DataFrame(df_max), on=["annee", "mois", "avg_daily_cost"]
    )

    # Prepare month_year column for chart
    df_monthly["month_year"] = (
        df_monthly["annee"].astype(str) + "-" + df_monthly["mois"].astype(str)
    )
    df_monthly = df_monthly.sort_values(["annee", "mois"])

    # Display table
    st.dataframe(
        df_monthly[
            ["CodR", "Etage", "Superficie", "Type", "month_year", "avg_daily_cost"]
        ],
        use_container_width=True,
    )

    # Display line chart of average daily cost over time
    st.line_chart(df_monthly.set_index("month_year")["avg_daily_cost"])

engine = get_engine()
with engine.connect() as conn:
    rooms = pd.read_sql("SELECT CodR FROM ROOM", conn)["CodR"].tolist()
    agencies = pd.read_sql("SELECT CodA FROM TRAVEL_AGENCY", conn)["CodA"].tolist()

# # booking form
# st.subheader("➕ Add a new booking")
#
# room = st.selectbox("Room", rooms)
# agency = st.selectbox("Travel Agency", agencies)
# start_date = st.date_input("Start Date", date.today())
# end_date = st.date_input("End Date", date.today())
# cost = st.number_input("Cost", min_value=0.0, step=10.0)
#
# if end_date < start_date:
#     st.error("End Date cannot be before Start Date")
#
# # insert booking
# if st.button("Save Booking"):
#     if end_date < start_date:
#         st.warning("Please correct the dates before saving.")
#     else:
#         with engine.begin() as conn:
#             conn.execute(
#                 text("""
#                     INSERT INTO BOOKING
#                     (ROOM_CodR, StartDate, EndDate, Cost, TRAVEL_AGENCY_CodA)
#                     VALUES (:room, :start, :end, :cost, :agency)
#                 """),
#                 {
#                     "room": room,
#                     "start": start_date,
#                     "end": end_date,
#                     "cost": cost,
#                     "agency": agency,
#                 },
#             )
#         st.success("Booking added successfully!")
