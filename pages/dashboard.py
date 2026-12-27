
import streamlit as st
from pathlib import Path
from html import escape
import base64
import textwrap

from database import get_prediction_stats, get_recent_predictions
@st.cache_data
def get_hero_image_base64(image_path):

    with open(image_path, "rb") as image_file:
        return base64.b64encode(
            image_file.read()
        ).decode("utf-8")

def show_dashboard():

    # --------------------------------------------------
    # USER DATA
    # --------------------------------------------------

    username = escape(
        str(st.session_state.get("username", "User"))
    )

    user_id = st.session_state.get("user_id")

    if user_id is not None:

        stats = get_prediction_stats(user_id)
        recent_predictions = get_recent_predictions(user_id)

    else:

        stats = {
            "total": 0,
            "healthy": 0,
            "diseases": 0,
            "health_percentage": 0
        }

        recent_predictions = []

        # --------------------------------------------------
    # LOAD HERO IMAGE (CACHED)
    # --------------------------------------------------

    project_folder = Path(__file__).resolve().parent.parent
    image_path = project_folder / "assets" / "hero_plant.png"

    hero_image_html = ""

    if image_path.exists():

        image_data = get_hero_image_base64(str(image_path))

        hero_image_html = f"""
        <img
            class="hero-image"
            src="data:image/png;base64,{image_data}"
            alt="Green plant growing in soil"
        >
        """

    # --------------------------------------------------
    # DASHBOARD CSS
    # --------------------------------------------------

    st.markdown("""
    <style>

    .stApp {
        background:
            radial-gradient(
                ellipse at 85% 5%,
                #123D29 0%,
                transparent 35%
            ),
            #06150F;
    }

    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 2rem;
        max-width: 1500px;
    }

    /* HERO */
.hero {
    position: relative;
    display: flex;
    align-items: center;
    width: 100%;
    min-height: 320px;
    padding: 38px;
    margin-bottom: 30px;
    overflow: hidden;
    border-radius: 24px;
    border: 1px solid rgba(80,220,130,0.35);
    background: #061B11;
    box-shadow: 0 12px 40px rgba(0,0,0,0.3);
    isolation: isolate;
}

.hero-image {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    object-fit: cover;
    object-position: center 52%;
    z-index: 0;
}

.hero::after {
    content: "";
    position: absolute;
    inset: 0;
    background: linear-gradient(
        90deg,
        rgba(2,24,12,0.98) 0%,
        rgba(2,30,13,0.91) 35%,
        rgba(2,30,13,0.48) 58%,
        rgba(2,30,13,0.04) 100%
    );
    z-index: 1;
    pointer-events: none;
}

.hero-copy {
    position: relative;
    z-index: 2;
    width: 62%;
    max-width: 680px;
}
    .hero-label {
        color: #69E99A;
        font-size: 12px;
        font-weight: 800;
        letter-spacing: 3px;
        margin-bottom: 12px;
    }

    .hero h1 {
        color: #F3FFF6;
        font-size: 39px;
        font-weight: 800;
        line-height: 1.2;
        margin: 10px 0 15px 0;
    }

    .hero h1 span {
        color: #8BFF32;
    }

    .hero p {
        color: #D0E6D6;
        font-size: 15px;
        line-height: 1.7;
        max-width: 550px;
        margin-bottom: 20px;
    }

    .explore-label {
        display: inline-block;
        background: #8BEA62;
        color: #08200F;
        padding: 11px 24px;
        border-radius: 25px;
        font-size: 14px;
        font-weight: 800;
    }

    /* SECTION HEADINGS */

    .section-heading {
        color: #F0FFF4;
        font-size: 23px;
        font-weight: 800;
        margin-top: 30px;
        margin-bottom: 18px;
    }

    /* STATISTICS */

    .stat-card {
        background: linear-gradient(
            145deg,
            #123B27,
            #0B2117
        );
        border: 1px solid #28583D;
        border-radius: 18px;
        padding: 22px;
        min-height: 145px;
        box-shadow: 0 8px 25px rgba(0,0,0,0.15);
        transition: 0.25s ease;
    }

    .stat-card:hover {
        transform: translateY(-5px);
        border-color: #52D98B;
        box-shadow: 0 8px 30px rgba(45,220,120,0.12);
    }

    .stat-label {
        color: #A9C9B4;
        font-size: 12px;
        font-weight: 700;
        text-transform: uppercase;
    }

    .stat-value {
        color: #FFFFFF;
        font-size: 34px;
        font-weight: 800;
        margin-top: 14px;
    }

    .stat-note {
        color: #72D995;
        font-size: 12px;
        margin-top: 5px;
    }

    /* FEATURE CARDS */

    .feature-card {
        background: linear-gradient(
            145deg,
            #103B25,
            #0A2518
        );
        border: 1px solid #286541;
        border-radius: 20px;
        padding: 25px;
        min-height: 200px;
        transition: 0.25s ease;
    }

    .feature-card:hover {
        transform: translateY(-5px);
        border-color: #52D98B;
    }

    .feature-number {
        color: #8BFF32;
        font-size: 13px;
        font-weight: 800;
        letter-spacing: 2px;
    }

    .feature-card h3 {
        color: #FFFFFF;
        font-size: 20px;
        margin-top: 18px;
    }

    .feature-card p {
        color: #B8D7C2;
        font-size: 14px;
        line-height: 1.6;
    }

    /* HISTORY */

    .history-card {
        background: linear-gradient(
            145deg,
            #102D1E,
            #0B2117
        );
        border: 1px solid #28583D;
        border-radius: 18px;
        padding: 22px;
        margin-bottom: 12px;
    }

    .history-card h3 {
        color: #FFFFFF;
        font-size: 18px;
    }

    .history-card p {
        color: #A9C9B4;
        font-size: 13px;
    }

    /* BUTTONS */

    div.stButton > button {
        background: linear-gradient(
            100deg,
            #138A42,
            #39C957
        );
        color: white;
        border: 1px solid #50E47A;
        border-radius: 12px;
        font-weight: 700;
        min-height: 45px;
        transition: 0.2s ease;
    }

    div.stButton > button:hover {
        background: #28A94F;
        border-color: #83FF9B;
        color: white;
    }

    /* MOBILE */

    @media (max-width: 700px) {

        .hero {
            min-height: 300px;
            padding: 25px;
        }

        .hero-copy {
            width: 100%;
            max-width: 100%;
        }

        .hero h1 {
            font-size: 29px;
        }

        .hero::after {
            background: rgba(2,24,12,0.78);
        }

    }

    </style>
    """, unsafe_allow_html=True)

    # --------------------------------------------------
    # HERO BANNER
    # --------------------------------------------------

    hero_html = f"""
    <div class="hero">

        {hero_image_html}

        <div class="hero-copy">

            <div class="hero-label">
                INTELLIGENT AGRICULTURE PLATFORM
            </div>

            <h1>
                Welcome, {username}!<br>
                PlantCare <span>AI</span>
            </h1>

            <p>
                Grow healthier plants with intelligent disease
                detection. Analyse leaf images, explore plant
                health information and get assistance from AI.
            </p>

            <div class="explore-label">
                Explore Now &rarr;
            </div>

        </div>

    </div>
    """
    st.html(textwrap.dedent(hero_html))

    # --------------------------------------------------
    # DASHBOARD STATISTICS
    # --------------------------------------------------

    st.markdown(
        '<div class="section-heading">Plant Health Overview</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3, col4 = st.columns(4, gap="medium")

    statistics = [
        (
            col1,
            "01",
            "Total Predictions",
            str(stats["total"]),
            "Completed analyses"
        ),
        (
            col2,
            "02",
            "Healthy Plants",
            str(stats["healthy"]),
            "Healthy predictions"
        ),
        (
            col3,
            "03",
            "Diseases Detected",
            str(stats["diseases"]),
            "Disease predictions"
        ),
        (
            col4,
            "04",
            "Overall Health",
            f'{stats["health_percentage"]:.1f}%',
            "Healthy prediction percentage"
        )
    ]

    for column, number, label, value, note in statistics:

        with column:

            st.html(textwrap.dedent(f"""
                <div class="stat-card">

                    <div class="feature-number">
                        {number}
                    </div>

                    <div class="stat-label">
                        {label}
                    </div>

                    <div class="stat-value">
                        {value}
                    </div>

                    <div class="stat-note">
                        {note}
                    </div>

                </div>
            """))

    # --------------------------------------------------
    # FEATURES
    # --------------------------------------------------

    st.markdown("""
        <div class="section-heading">
            Explore PlantCare AI
        </div>
    """, unsafe_allow_html=True)

    card1, card2, card3 = st.columns(3, gap="medium")

    with card1:

        st.html("""
        <div class="feature-card">

            <div class="feature-number">
                01 / DETECTION
            </div>

            <h3>AI Disease Detection</h3>

            <p>
                Upload a plant leaf image and identify
                possible plant diseases using AI.
            </p>

        </div>
        """, )

        if st.button(
            "Start Prediction",
            use_container_width=True,
            key="dashboard_prediction"
        ):

            st.session_state.current_page = "Prediction"
            st.rerun()

    with card2:

        st.html("""
        <div class="feature-card">

            <div class="feature-number">
                02 / ASSISTANT
            </div>

            <h3>AI Plant Assistant</h3>

            <p>
                Ask questions about plant health,
                diseases and plant care.
            </p>

        </div>
        """, )

        if st.button(
            "Chat Now",
            use_container_width=True,
            key="dashboard_chatbot"
        ):

            st.session_state.current_page = "Chatbot"
            st.rerun()

    with card3:

        st.html("""
        <div class="feature-card">

            <div class="feature-number">
                03 / KNOWLEDGE
            </div>

            <h3>Plant Care Guide</h3>

            <p>
                Learn useful practices for
                maintaining healthy plant growth.
            </p>

        </div>
        """, )

        if st.button(
            "Learn More",
            use_container_width=True,
            key="dashboard_plant_guide"
        ):

            st.session_state.current_page = "Chatbot"
            st.rerun()

    # --------------------------------------------------
    # RECENT PREDICTION HISTORY
    # --------------------------------------------------

    st.markdown(
        '<div class="section-heading">Recent Prediction History</div>',
        unsafe_allow_html=True
    )

    if recent_predictions:

        for record in recent_predictions:

            
            image_path = (
                Path(__file__).resolve().parent.parent
                / "uploads"
                / str(record["image_filename"])
            )

            if image_path.is_file():
                st.image(
                    str(image_path),
                    width=220
                )
            disease_name = (    
                str(record["predicted_class"])
                .replace("___", " - ")
                .replace("_", " ")
            )

            history_html = f"""
            <div class="history-card">

                <h3>{escape(disease_name)}</h3>


                <p>
                    Confidence:
                    {float(record["confidence"]):.2f}%
                </p>

                <p>
                    Date:
                    {escape(str(record["created_at"]))}
                </p>

            </div>
            """

            st.html(textwrap.dedent(history_html))

    else:

        st.html("""
        <div class="history-card">

            <h3>Your plant activity</h3>

            <p>
                Your completed plant predictions will appear here.
            </p>

            <p style="color:#72D995;">
                Ready for your first analysis?
            </p>

        </div>
        """, )

    # --------------------------------------------------
    # FOOTER
    # --------------------------------------------------

    st.markdown("""
    <div style="
        text-align:center;
        color:#779783;
        padding:30px 0 10px 0;
        font-size:13px;
    ">
        PlantCare AI | Intelligent Agriculture Technology
    </div>
    """, unsafe_allow_html=True)






