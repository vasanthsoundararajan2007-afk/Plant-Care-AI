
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
@st.cache_resource
def initialize_database():
    create_database()

initialize_database()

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
    
    /* PREMIUM PROFILE CARD */

    [data-testid="stSidebar"] [data-testid="stVerticalBlockBorderWrapper"] {
    background: linear-gradient(145deg, #103D27, #092718) !important;
    border: 1px solid #34734A !important;
    border-radius: 16px !important;
    padding: 8px !important;
    }

    /* Profile avatar */

    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] div[style*="border-radius:50%"] {
        box-shadow: 0 0 15px rgba(139,255,50,0.25);
    }

    /* Profile text */

    [data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
        color: #8BFF9D;
    }

    /* Profile divider */

    [data-testid="stSidebar"] hr {
         border-color: #34734A !important;
    }

    </style>
    """, unsafe_allow_html=True)

    with st.sidebar:

        # Logo
        logo_path = find_existing_logo()

        if logo_path:
            st.image(str(logo_path), width="stretch")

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
            ("Prediction History", "History"),
            ("Disease Guide", "Guide")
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
                    width="stretch"
                ):
                    st.session_state.current_page = page
                    st.rerun()

        
        
        # --------------------------------------------------
        # PREMIUM PROFILE CARD
        # --------------------------------------------------

        username = str(st.session_state.username or "User")
        initial = username[0].upper()
        email = str(st.session_state.get("email", ""))

        st.markdown(
            '<div class="sidebar-divider"></div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="sidebar-label">YOUR PROFILE</div>',
            unsafe_allow_html=True
        )

        with st.container(border=True):

            col1, col2 = st.columns([1, 3])

            with col1:
                st.markdown(
                    f"""
                    <div style="
                        background:#8BFF32;
                        color:#052010;
                        border-radius:50%;
                        width:45px;
                        height:45px;
                        display:flex;
                        align-items:center;
                        justify-content:center;
                        font-size:21px;
                        font-weight:800;
                    ">{escape(initial)}</div>
                    """,
                    unsafe_allow_html=True
                )

            with col2:
                st.markdown(f"**{escape(username)}**")
                st.caption(escape(email) if email else "Email unavailable")
                st.caption("Active")
                

            st.divider()

            st.caption("PlantCare AI Member")

            

        # --------------------------------------------------
        # LOGOUT
        # --------------------------------------------------
        if st.button("Logout", key="sidebar_logout", width="stretch"):
            st.session_state.logged_in = False
            st.session_state.username = ""
            st.session_state.email = ""
            st.session_state.user_id = None
            st.session_state.current_page = "Dashboard"
            st.session_state.pop("email_notifications", None)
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

    elif st.session_state.current_page == "History":

        from pages.insights import show_history

        show_history()

    elif st.session_state.current_page == "Analytics":

        from pages.insights import show_analytics

        show_analytics()

    elif st.session_state.current_page == "Guide":

        from pages.insights import show_disease_guide

        show_disease_guide()


    

    else:

        st.session_state.current_page = "Dashboard"
        st.rerun()
