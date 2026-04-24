import streamlit as st
import base64

# Global configuration
st.set_page_config(
    page_title="Hotel Management",
    page_icon="🏨",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Hide Streamlit default footer (header kept)
custom_styles = """
<style>
footer {
    visibility: hidden !important;
}
</style>
"""
st.markdown(custom_styles, unsafe_allow_html=True)

USER_NAME = "Jean Dupont"
HERO_IMAGE_PATH = "./hero.png"
LOGO_PATH = "./logo.png"


# Encode image to base64
def get_base64(image_path: str) -> str:
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode()


HERO_IMAGE_BASE64 = get_base64(HERO_IMAGE_PATH)


# Top navigation bar
def navbar(user_name: str):
    col_logo, col_title, col_user = st.columns([1, 5, 2])

    with col_logo:
        st.image(LOGO_PATH, width=100)

    with col_title:
        st.markdown(
            "<h2 style='margin-bottom:0;'>HOTEL MANAGEMENT SYSTEM</h2>",
            unsafe_allow_html=True,
        )
        st.caption("Reservations • Rooms • Agencies")

    with col_user:
        st.caption(f"👤 **Student:** {user_name}")

    st.divider()


# Hero section
def hero_section():
    st.markdown(
        f"""
        <div style="
            background: linear-gradient(rgba(0,0,0,0.5), rgba(0,0,0,0.5)),
                        url('data:image/jpg;base64,{HERO_IMAGE_BASE64}');
            background-size: cover;
            background-position: center;
            border-radius: 16px;
            padding: 90px 40px;
            text-align: center;
            color: white;
            margin-bottom: 40px;
        ">
            <h1>Hotel Reservation Management</h1>
            <p style="font-size:22px; max-width:900px; margin:auto;">
                Web application developed with <b>Streamlit</b> and <b>MySQL</b><br>
                Manage rooms, travel agencies, and reservations efficiently.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )


# Room presentation cards
def room_card(col, title: str, description: str):
    with col:
        with st.container(border=True):
            st.subheader(title)
            st.write(description)


# Rooms section
def rooms_section():
    st.header("🛏️ Rooms Overview")
    st.markdown(
        "The hotel offers several types of rooms, each identified by a unique number "
        "and characterized by floor, surface area, type, and available amenities."
    )
    st.divider()

    col1, col2, col3 = st.columns(3)

    room_card(
        col1,
        "Single Room",
        "Ideal for one guest. Includes basic amenities such as minibar and Wi-Fi.",
    )
    room_card(
        col2,
        "Double Room",
        "Perfect for two guests. More space and additional comfort.",
    )
    room_card(
        col3,
        "Suite",
        "Premium accommodation with multiple spaces (bedroom, living room, dining area).",
    )


# Services section
def services_section():
    st.header("🏨 Hotel Services")
    st.markdown(
        "Our hotel provides services designed to enhance guest comfort and satisfaction."
    )
    st.divider()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.write("✔️ Secure parking")
        st.write("✔️ Room service")

    with col2:
        st.write("✔️ Restaurant and lounge")
        st.write("✔️ Spa and wellness area")

    with col3:
        st.write("✔️ Free high-speed Wi-Fi")
        st.write("✔️ 24/7 reception")


# Footer
def footer():
    st.divider()
    st.caption("© 2025 Hotel Management System")
    st.caption("Academic project — Streamlit & MySQL")
    st.caption(
        "Made By -- Rhadir Aniba, Imane Jouhari, Adam Laouani, Chaimae chabab, Nabil Hamid, Fatima zahra Elhalfi, Windyam Juste Yannel Belemsigri"
    )


# ================= MAIN PAGE =================
navbar(USER_NAME)

st.title(f"Welcome, **{USER_NAME}**")

hero_section()
rooms_section()
services_section()
footer()
