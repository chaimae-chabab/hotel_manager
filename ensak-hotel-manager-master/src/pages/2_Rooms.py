import streamlit as st
import pandas as pd

from db.engine import get_engine

# ===================== Page configuration =====================
st.set_page_config(page_title="Hotel Rooms", page_icon="🏨", layout="wide")

# ===================== Custom CSS =====================
st.markdown(
    """
<style>
.room-card {
    background-color:#F0F4F8     ;
    padding: 45px;
    border-radius: 10px;
    box-shadow: 0 3px 10px rgba(0,0,0,0.08);
    margin-bottom: 70px;
    margin-right  : 300px;
}
.room-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 16px rgba(44, 62, 80, 0.15);
}
.room-title {
    font-size: 16px;
    font-weight: 600;
    color: #000000;   /* BLACK */
    margin-bottom: 6px;
}
.room-info {
    font-size: 13px;
    color: #444;
    line-height: 1.5;
}
h1, h2, h3, h4, h5, h6 {
     color: #ffd700;
}
</style>
""",
    unsafe_allow_html=True,
)


# ===================== Database connection =====================
engine = get_engine()

# ===================== Header =====================
st.title("🏨 Hotel Rooms")
st.markdown("""
This page allows users to browse and filter hotel rooms by type, amenities, and kitchen availability.
Filtered results are displayed in a structured table.
""")

# ===================== Filters =====================
with st.expander("🔎 Filters", expanded=True):
    c1, c2, c3 = st.columns(3)

    with c1:
        # Select the desired room type
        room_type = st.radio(
            "🛏️ Room Type",
            ["Single", "Double", "Triple", "All"],
            horizontal=True,
            index=3,
        )
    with c2:
        # Retrieve available amenities and store them in a list
        amenities = pd.read_sql(
            "SELECT DISTINCT AMENITIES_Amenity FROM HAS_AMENITIES", engine
        )["AMENITIES_Amenity"].tolist()
        selected_amenities = st.multiselect("🧰 Amenities", amenities)

    with c3:
        kitchen = st.checkbox("🍽️ Kitchen Available")

# Select required room attributes
query = """
SELECT DISTINCT R.CodR,
       R.Floor,
       R.SurfaceArea,
       R.Type
FROM ROOM R
LEFT JOIN HAS_AMENITIES A
       ON A.ROOM_CodR = R.CodR
WHERE 1=1
"""

# Filter by room type
if room_type != "All":
    query += f" AND R.Type = '{room_type}'"

# Filter rooms that have a kitchen
if kitchen:
    query += """
    AND EXISTS (
        SELECT 1
        FROM HAS_SPACES s
        WHERE R.CodR = s.ROOM_CodR
          AND SPACES_Space = 'kitchen'
    )
    """
# Filter by selected amenities
if selected_amenities:
    selected_amenities = ",".join([f"'{a}'" for a in selected_amenities])
    query += f" AND A.AMENITIES_Amenity IN ({selected_amenities})"

# Load data into DataFrame and Display results
df = pd.read_sql(query, engine)

# ===================== Table =====================
st.subheader("📋 Results")

if df.empty:
    st.warning(" ** No rooms match your filters ** ")
else:
    st.dataframe(df, use_container_width=True, hide_index=True)

# ===================== Room Preview Cards =====================
st.subheader("🖼️ Room Preview")

# Iterate over the first 5 rooms only
NUM_COLS = 3
MAX_ITEMS = 5

cols = st.columns(NUM_COLS)

for i, (_, row) in enumerate(df.head(MAX_ITEMS).iterrows()):
    col = cols[i % NUM_COLS]

    with col:
        st.markdown(
            """
            <div style="
                border-radius: 10px;
                padding: 12px;
                text-align: center;
                margin-bottom: 16px;
            ">
            """,
            unsafe_allow_html=True,
        )

        # Image selection
        img_path = "assets/one.jpeg"
        if row.Type.lower() == "double":
            img_path = "assets/two.jpeg"
        elif row.Type.lower() == "suite":
            img_path = "assets/three.jpeg"

        st.image(img_path)

        # Card content
        st.markdown(
            f"""
            <div style="font-weight:600; font-size:16px; margin-top:10px;">
                Room {row.CodR}
            </div>
            <div style="margin-top:6px;">🏢 Floor: {row.Floor}</div>
            <div>📐 Surface: {row.SurfaceArea} m²</div>
            <div>🛏️ Type: {row.Type}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
