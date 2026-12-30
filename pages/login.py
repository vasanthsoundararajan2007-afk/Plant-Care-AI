
import streamlit as st
import textwrap
from database import (
    register_user,
    login_user,
    get_user_id,
    get_user_email
)


def show_login():

    # --------------------------------------------------
    # LOGIN PAGE DESIGN
    # --------------------------------------------------

    st.markdown("""
    <style>

    [data-testid="stSidebar"] {
        display: none !important;
    }

    [data-testid="stSidebarNav"] {
        display: none !important;
    }

    header[data-testid="stHeader"] {
        background: transparent;
    }

    .stApp {
        background:
            radial-gradient(
                circle at 50% 15%,
                #12452A 0%,
                #092417 42%,
                #04140C 100%
            );
        color: #E8F5EB;
    }

    .block-container {
        max-width: 540px;
        padding-top: 7vh;
        padding-bottom: 5vh;
    }

    .login-brand {
        text-align: center;
        margin-bottom: 30px;
    }

    .login-icon {
        width: 76px;
        height: 76px;
        margin: 0 auto 18px auto;
        display: flex;
        align-items: center;
        justify-content: center;
        border-radius: 22px;
        background: linear-gradient(
            145deg,
            #1C8D4C,
            #0B4527
        );
        border: 1px solid rgba(126,255,160,0.45);
        box-shadow: 0 0 35px rgba(53,207,98,0.18);
        color: #C7FFD4;
        font-size: 36px;
        font-weight: 800;
    }

    .login-title {
        text-align: center;
        font-size: 38px;
        font-weight: 850;
        letter-spacing: -1px;
        color: #F1FFF4;
        margin-bottom: 5px;
    }

    .login-title span {
        color: #72F59A;
    }

    .login-subtitle {
        text-align: center;
        color: #A8CBB2;
        font-size: 14px;
        letter-spacing: 0.5px;
        margin-bottom: 30px;
    }

    [data-testid="stTabs"] [data-testid="stTab"] {
        color: #B9D9C2;
        font-weight: 650;
    }

    [data-testid="stTabs"] [aria-selected="true"] {
        color: #80F59A !important;
    }

    [data-testid="stForm"] {
        background: linear-gradient(
            145deg,
            rgba(17,48,31,0.97),
            rgba(8,32,19,0.97)
        );
        border: 1px solid #28583B;
        padding: 28px;
        border-radius: 20px;
        box-shadow: 0 18px 55px rgba(0,0,0,0.25);
    }

    [data-testid="stForm"] h3 {
        color: #F1FFF4;
    }

    .stTextInput label {
        color: #D7EBDD !important;
        font-weight: 600;
    }

    .stTextInput input {
        background: #091E12 !important;
        color: white !important;
        border: 1px solid #396849 !important;
        border-radius: 10px !important;
        min-height: 44px;
    }

    .stTextInput input:focus {
        border-color: #72F59A !important;
        box-shadow: 0 0 0 1px #72F59A !important;
    }

    .stButton button,
    [data-testid="stFormSubmitButton"] button {
        background: linear-gradient(
            100deg,
            #118B45,
            #35CF62
        );
        color: white;
        border: 1px solid #56E77B;
        border-radius: 10px;
        font-weight: 750;
        min-height: 46px;
        transition: 0.2s ease;
    }

    .stButton button:hover,
    [data-testid="stFormSubmitButton"] button:hover {
        background: linear-gradient(
            100deg,
            #20A957,
            #54E77C
        );
        border-color: #A0FFB3;
        box-shadow: 0 0 18px rgba(53,207,98,0.2);
    }

    .login-footer {
        text-align: center;
        color: #759984;
        font-size: 12px;
        margin-top: 28px;
    }

    </style>
    """, unsafe_allow_html=True)


         # --------------------------------------------------
    # BRANDING TEST
    # --------------------------------------------------

    st.html("""
        <div style="
            text-align:center;
            padding:25px;
            background:#103D27;
            border-radius:18px;
            color:white;
        ">
            <h1>PlantCare <span style="color:#72F59A;">AI</span></h1>
            <p>INTELLIGENT PLANT DISEASE DETECTION</p>
        </div>
    """)
    # --------------------------------------------------
    # LOGIN AND REGISTRATION TABS
    # --------------------------------------------------

    login_tab, register_tab = st.tabs(
        ["Login", "Create Account"]
    )


    # --------------------------------------------------
    # LOGIN
    # --------------------------------------------------

    with login_tab:

        st.markdown("### Sign in to your account")

        with st.form("login_form"):

            username = st.text_input("Username")

            password = st.text_input(
                "Password",
                type="password"
            )

            login_button = st.form_submit_button(
                "Login",
                width="stretch"
            )

            if login_button:

                clean_username = username.strip()

                if not clean_username or not password:

                    st.warning("Please enter all details.")

                elif login_user(clean_username, password):

                    user_id = get_user_id(clean_username)

                    if user_id is None:

                        st.error(
                            "Unable to retrieve your account. "
                            "Please contact the administrator."
                        )

                    else:

                        st.session_state.logged_in = True
                        st.session_state.username = clean_username
                        st.session_state.user_id = user_id
                        st.session_state.email = get_user_email(user_id)
                        st.session_state.current_page = "Dashboard"

                        st.rerun()

                else:

                    st.error("Invalid username or password.")


    # --------------------------------------------------
    # REGISTRATION
    # --------------------------------------------------

    with register_tab:

        st.markdown("### Create your account")

        with st.form("register_form"):

            new_username = st.text_input("Username")

            email = st.text_input("Email Address")

            new_password = st.text_input(
                "Password",
                type="password"
            )

            confirm_password = st.text_input(
                "Confirm Password",
                type="password"
            )

            register_button = st.form_submit_button(
                "Create Account",
                width="stretch"
            )

            if register_button:

                clean_username = new_username.strip()
                clean_email = email.strip().lower()

                if not all([
                    clean_username,
                    clean_email,
                    new_password,
                    confirm_password
                ]):

                    st.warning("Please fill in all fields.")

                elif "@" not in clean_email or "." not in clean_email:

                    st.warning("Enter a valid email address.")

                elif len(new_password) < 8:

                    st.warning(
                        "Password must contain at least 8 characters."
                    )

                elif len(new_password.encode("utf-8")) > 72:

                    st.warning("Password is too long.")

                elif new_password != confirm_password:

                    st.error("Passwords do not match.")

                else:

                    success, message = register_user(
                        clean_username,
                        clean_email,
                        new_password
                    )

                    if success:

                        st.success(message)
                        st.info("You can now log in.")

                    else:

                        st.error(message)


    # --------------------------------------------------
    # FOOTER
    # --------------------------------------------------


    st.markdown(
        textwrap.dedent("""
        <div class="login-footer">
            PlantCare AI · Smart Agriculture Intelligence
        </div>
        """),
        unsafe_allow_html=True
    )
