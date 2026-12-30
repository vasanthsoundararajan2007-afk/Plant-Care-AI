
import streamlit as st
from pathlib import Path
from html import escape
import base64
import textwrap

import plotly.express as px
import pandas as pd

from database import get_dashboard_data

from chatbot import show_floating_chatbot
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
        (
        stats,
        recent_predictions,
        disease_data,
        activity_data
        ) = get_dashboard_data(user_id)

    else:
        stats = {
        "total": 0,
        "healthy": 0,
        "diseases": 0,
        "health_percentage": 0
        }
        recent_predictions = []
        disease_data = []
        activity_data = []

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
        color: #72D995;
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 2.5px;
        margin-bottom: 14px;
    }
    .hero h1 {
        color: #F1F7F2;
        font-size: 43px;
        font-weight: 750;
        line-height: 1.2;
        letter-spacing: -1.5px;
        margin: 12px 0 16px 0;
    }

    .hero h1 span {
        color: #72D995;
    }

    .hero h1 span {
        color: #8BFF32;
    }

    .hero p {
        color: #B8CBBE;
        font-size: 14px;
        line-height: 1.8;
        max-width: 520px;
        margin-bottom: 22px;
    }

    .explore-label {
        display: inline-block;
        background: #72D995;
        color: #092014;
        padding: 11px 23px;
        border-radius: 9px;
        font-size: 13px;
        font-weight: 700;
        letter-spacing: 0.3px;
        transition: 0.2s ease;
    }
    /* SECTION HEADINGS */

    .section-heading {
        color: #E8F2EB;
        font-size: 21px;
        font-weight: 650;
        letter-spacing: -0.4px;
        margin-top: 36px;
        margin-bottom: 20px;
        padding-left: 13px;
        border-left: 3px solid #72D995;
    }

    /* STATISTICS */

    .stat-card {
        background: #12271C;
        border: 1px solid rgba(151, 190, 164, 0.16);
        border-radius: 16px;
        padding: 25px;
        min-height: 158px;
        box-shadow: 0 10px 25px rgba(0,0,0,0.15);
        transition: 0.25s ease;
    }

    .stat-card:hover {
        transform: translateY(-3px);
        border-color: #72D995;
    }

    .stat-label {
        color: #A8B8AE;
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 1px;
        text-transform: uppercase;
    }

    .stat-value {
        color: #F2F8F3;
        font-size: 32px;
        font-weight: 700;
        margin-top: 12px;
    }

    .stat-note {
        color: #82998A;
        font-size: 12px;
        margin-top: 7px;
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
        background: #173B28;
        color: #E8F5EB;
        border: 1px solid #315B40;
        border-radius: 10px;
        font-weight: 600;
        min-height: 44px;
        transition: 0.2s ease;
    }

    div.stButton > button:hover {
        background: #24583A;
        border-color: #72D995;
        color: #FFFFFF;
    }

    /* MOBILE */

    @media (max-width: 700px) {

        .hero {
            position: relative;
            display: flex;
            align-items: center;
            width: 100%;
            min-height: 340px;
            padding: 45px;
            margin-bottom: 35px;
            overflow: hidden;
            border-radius: 20px;
            border: 1px solid rgba(151, 190, 164, 0.18);
            background: #0C2116;
            box-shadow: 0 18px 45px rgba(0,0,0,0.25);
            isolation: isolate;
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
    # PLANT HEALTH ANALYTICS
    # --------------------------------------------------

    st.markdown("""
    <div style="margin-top:30px; margin-bottom:20px;">
        <h2 style="color:#72F59A;">Plant Health Analytics</h2>
        <p style="color:#A8B8AE;">
            Visual insights from your plant disease predictions.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # HEALTH DISTRIBUTION CHART

    health_data = pd.DataFrame({
        "Category": ["Healthy", "Diseased"],
        "Count": [stats["healthy"], stats["diseases"]]
   })

    fig = px.pie(
        health_data,
        names="Category",
        values="Count",
        hole=0.65,
        title="Plant Health Distribution",
        color="Category",
        color_discrete_map={
            "Healthy": "#72F59A",
            "Diseased": "#FF6B6B"
        }
    )

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="white"
    )

    st.plotly_chart(fig, width="stretch")

    # DISEASE-WISE PREDICTION CHART

    if disease_data:

        disease_df = pd.DataFrame(disease_data)

        fig2 = px.bar(
            disease_df,
            x="count",
            y="predicted_class",
            orientation="h",
            title="Disease-wise Prediction Analysis",
            labels={
                "count": "Number of Predictions",
                "predicted_class": "Plant Disease"
            },
            color="count",
            color_continuous_scale=["#174D32", "#72F59A"]
        )

        fig2.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="white",
            yaxis={"categoryorder": "total ascending"}
       )

        st.plotly_chart(fig2, width="stretch")
        

    else:
        st.info("No disease prediction data available yet.")
    
    # DAILY PREDICTION ACTIVITY

    if activity_data: 

        activity_df = pd.DataFrame(activity_data)

        fig3 = px.line(
            activity_df,
            x="prediction_date",
            y=["healthy", "diseases"],
            markers=True,
            title="Daily Prediction Activity",
            labels={
                "prediction_date": "Date",
                "value": "Predictions",
                "variable": "Category"
            },
            color_discrete_map={
                "healthy": "#72F59A",
                "diseases": "#FF6B6B"
           }
        )

        fig3.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="white"
        )

        st.plotly_chart(fig3, width="stretch")

    else:
        st.info("No recent prediction activity available.")

   
    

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

    # --------------------------------------------------
    # FLOATING AI CHATBOT
    # --------------------------------------------------

    show_floating_chatbot("dashboard")
    




