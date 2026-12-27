
import streamlit as st
from pathlib import Path
from html import escape

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="PlantCare AI",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# HIDE STREAMLIT DEFAULT NAVIGATION
# --------------------------------------------------

st.markdown("""
<style>
[data-testid="stSidebarNav"] {
    display: none !important;
}
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# DATABASE
# --------------------------------------------------

from database import create_database

create_database()


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""

if "user_id" not in st.session_state:
    st.session_state.user_id = None

if "current_page" not in st.session_state:
    st.session_state.current_page = "Dashboard"


# --------------------------------------------------
# FIND EXISTING LOGO
# --------------------------------------------------

def find_existing_logo():

    assets_folder = Path(__file__).resolve().parent / "assets"

    if not assets_folder.exists():
        return None

    extensions = [".png", ".jpg", ".jpeg", ".webp"]

    for file in assets_folder.iterdir():

        if (
            file.is_file()
            and "logo" in file.stem.lower()
            and file.suffix.lower() in extensions
        ):
            return file

    return None


# --------------------------------------------------
# CUSTOM SIDEBAR
# --------------------------------------------------

def show_custom_sidebar():

    st.markdown("""
    <style>

    [data-testid="stSidebar"] {
        background: linear-gradient(
            180deg,
            #031B10 0%,
            #06160E 100%
        );
        border-right: 1px solid #245B37;
    }

    [data-testid="stSidebar"] > div:first-child {
        padding: 22px 15px;
    }

    [data-testid="stSidebar"] .stButton > button {
        width: 100%;
        min-height: 45px;
        text-align: left;
        background: linear-gradient(
            110deg,
            #0A2918,
            #0C2115
        );
        color: #D8EBDD;
        border: 1px solid #214B31;
        border-radius: 10px;
        font-size: 14px;
        font-weight: 600;
        transition: 0.2s ease;
    }

    [data-testid="stSidebar"] .stButton > button:hover {
        background: linear-gradient(
            110deg,
            #176B38,
            #104B2A
        );
        border-color: #80F59A;
        color: white;
        box-shadow: 0 0 14px rgba(83,255,119,0.18);
    }

    .brand-name {
        color: #F2FFF4;
        font-size: 25px;
        font-weight: 800;
        text-align: center;
        margin-top: 8px;
    }

    .brand-name span {
        color: #8BFF32;
    }

    .brand-tagline {
        color: #A8C9B2;
        font-size: 10px;
        text-align: center;
        letter-spacing: 0.5px;
    }

    .sidebar-divider {
        border-top: 1px solid #28563A;
        margin: 22px 0;
    }

    .sidebar-label {
        color: #A6C6AF;
        font-size: 11px;
        font-weight: 800;
        letter-spacing: 2px;
        margin: 16px 0 10px 5px;
    }

    .sidebar-user {
        color: #E5F6E9;
        background: #0A2818;
        border: 1px solid #28563A;
        padding: 12px;
        border-radius: 10px;
        font-size: 14px;
        margin-bottom: 12px;
    }

    </style>
    """, unsafe_allow_html=True)

    with st.sidebar:

        # Logo
        logo_path = find_existing_logo()

        if logo_path:
            st.image(str(logo_path), use_container_width=True)

        # Branding
        st.markdown("""
        <div class="brand-name">
            PlantCare <span>AI</span>
        </div>

        <div class="brand-tagline">
            Smarter Plants. Healthier Tomorrow.
        </div>

        <div class="sidebar-divider"></div>
        """, unsafe_allow_html=True)

        # Navigation
        st.markdown(
            '<div class="sidebar-label">WORKSPACE</div>',
            unsafe_allow_html=True
        )

        current_page = st.session_state.current_page

        pages = [
            ("Dashboard", "Dashboard"),
            ("Disease Prediction", "Prediction"),
            ("AI Plant Assistant", "Chatbot")
        ]

        for label, page in pages:

            if current_page == page:

                st.markdown(
                    f"""
                    <div style="
                        background:linear-gradient(
                            110deg,#176B38,#104B2A
                        );
                        border:1px solid #80F59A;
                        border-radius:10px;
                        padding:13px;
                        margin-bottom:8px;
                        color:white;
                        font-size:14px;
                        font-weight:700;
                        box-shadow:0 0 12px rgba(83,255,119,0.15);
                    ">
                        {label}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            else:

                if st.button(
                    label,
                    key=f"navigation_{page}",
                    use_container_width=True
                ):
                    st.session_state.current_page = page
                    st.rerun()

        # Account section
        st.markdown(
            '<div class="sidebar-divider"></div>'
            '<div class="sidebar-label">ACCOUNT</div>',
            unsafe_allow_html=True
        )

        username = escape(
            str(st.session_state.username or "User")
        )

        st.markdown(
            f"""
            <div class="sidebar-user">
                <strong>{username}</strong>
            </div>
            """,
            unsafe_allow_html=True
        )

        # Logout
        if st.button(
            "Logout",
            key="sidebar_logout",
            use_container_width=True
        ):

            st.session_state.logged_in = False
            st.session_state.username = ""
            st.session_state.user_id = None
            st.session_state.current_page = "Dashboard"

            st.rerun()


# --------------------------------------------------
# MAIN APP ROUTING
# --------------------------------------------------

if not st.session_state.logged_in:

    # Login page: no sidebar
    from pages.login import show_login

    show_login()

else:

    # Logged-in pages: custom sidebar
    show_custom_sidebar()

    if st.session_state.current_page == "Dashboard":

        from pages.dashboard import show_dashboard

        show_dashboard()

    elif st.session_state.current_page == "Prediction":

        from pages.predict import show_prediction

        show_prediction()

    elif st.session_state.current_page == "Chatbot":

        from chatbot import show_chatbot

        show_chatbot()

    else:

        st.session_state.current_page = "Dashboard"
        st.rerun()
