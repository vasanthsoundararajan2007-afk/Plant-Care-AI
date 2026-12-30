
import streamlit as st
from pathlib import Path
from database import (
    get_recent_predictions,
    get_prediction_stats,
    get_disease_distribution,
    get_daily_prediction_activity
)

def apply_insights_theme():

    st.markdown("""
    <style>

    .stApp {
        background:
            radial-gradient(
                ellipse at 85% 5%,
                #123D29 0%,
                transparent 35%
            ),
            #06150F !important;
    }

    [data-testid="stAppViewContainer"] {
        background: transparent !important;
    }

    [data-testid="stMain"] {
        background: transparent !important;
    }

    [data-testid="stHeader"] {
        background: transparent !important;
    }

    [data-testid="stMainBlockContainer"] {
        background: transparent !important;
    }

    </style>
    """, unsafe_allow_html=True)
# --------------------------------------------------
# PREDICTION HISTORY
# --------------------------------------------------

def show_history():
    apply_insights_theme()
    st.title("Prediction History")
    st.caption("Review your previous plant disease analyses.")

    user_id = st.session_state.get("user_id")

    if user_id is None:
        st.error("Please log in again.")
        return

    records = get_recent_predictions(user_id, limit=100)

    if not records:
        st.info("No prediction history found. Analyze a plant to get started.")
        return

    st.metric("Total Predictions", len(records))

    uploads_dir = Path(__file__).resolve().parent.parent / "uploads"

    st.divider()

    for index, record in enumerate(records):

        image_filename = record["image_filename"]
        image_path = uploads_dir / str(image_filename) if image_filename else None

        with st.container(border=True):

            image_col, details_col = st.columns([1, 2])

            with image_col:

                if image_path and image_path.is_file():
                    st.image(str(image_path), width=220)
                else:
                    st.info("Image unavailable")

            with details_col:

                disease = record["predicted_class"].replace(
                    "___", " - "
                ).replace("_", " ")

                st.subheader(disease)

                st.write(
                    f"**Confidence:** {float(record['confidence']):.2f}%"
                )

                st.write(
                    f"**Date:** {record['created_at']}"
                )

        if index < len(records) - 1:
            st.write("")
# --------------------------------------------------
# ANALYTICS
# --------------------------------------------------

def show_analytics():
    apply_insights_theme()
    st.title("PlantCare Analytics")
    st.caption("Understand your plant analysis activity.")

    user_id = st.session_state.get("user_id")

    if user_id is None:
        st.error("Please log in again.")
        return

    stats = get_prediction_stats(user_id)

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Analyses", stats["total"])
    col2.metric("Healthy Results", stats["healthy"])
    col3.metric("Disease Results", stats["diseases"])

    st.divider()

    st.subheader("Disease Distribution")

    distribution = get_disease_distribution(user_id)

    if distribution:
        chart_data = {
            item["predicted_class"]: item["count"]
            for item in distribution
        }

        st.bar_chart(chart_data)
    else:
        st.info("No disease predictions recorded yet.")

    st.divider()

    st.subheader("Daily Prediction Activity")

    daily = get_daily_prediction_activity(user_id)

    if daily:
        chart_data = {
            "Date": [item["prediction_date"] for item in daily],
            "Healthy": [item["healthy"] or 0 for item in daily],
            "Diseases": [item["diseases"] or 0 for item in daily]
        }

        st.line_chart(
            chart_data,
            x="Date",
            y=["Healthy", "Diseases"]
        )
    else:
        st.info("No prediction activity recorded in the last 7 days.")


# --------------------------------------------------
# PLANT DISEASE GUIDE
# --------------------------------------------------

def show_disease_guide():
    apply_insights_theme()
    st.title("Plant Disease Guide")
    st.caption("Learn about common tomato, potato and pepper plant diseases.")

    diseases = {
        "Early Blight": {
            "plant": "Tomato and Potato",
            "symptoms": [
                "Brown circular spots on leaves.",
                "Target-like rings inside spots.",
                "Yellowing around affected areas."
            ],
            "prevention": [
                "Maintain good airflow.",
                "Avoid prolonged leaf wetness.",
                "Remove affected plant material.",
                "Keep the growing area clean."
            ]
        },

        "Late Blight": {
            "plant": "Tomato and Potato",
            "symptoms": [
                "Dark, irregular leaf patches.",
                "Rapid spreading of leaf damage.",
                "White growth may appear in humid conditions."
            ],
            "prevention": [
                "Avoid overhead watering.",
                "Provide good plant spacing.",
                "Remove affected plant material safely.",
                "Monitor plants regularly."
            ]
        },

        "Bacterial Spot": {
            "plant": "Tomato and Pepper",
            "symptoms": [
                "Small dark spots on leaves.",
                "Yellow areas around some spots.",
                "Leaf damage may increase in wet conditions."
            ],
            "prevention": [
                "Use clean planting material.",
                "Avoid handling wet plants.",
                "Maintain good spacing.",
                "Remove affected plant material."
            ]
        },

        "Leaf Mold": {
            "plant": "Tomato",
            "symptoms": [
                "Pale green or yellow patches on upper leaves.",
                "Olive-green growth underneath leaves.",
                "Often develops in humid conditions."
            ],
            "prevention": [
                "Improve air circulation.",
                "Reduce excess humidity.",
                "Avoid wetting leaves.",
                "Keep plants properly spaced."
            ]
        },

        "Septoria Leaf Spot": {
            "plant": "Tomato",
            "symptoms": [
                "Small circular spots on leaves.",
                "Dark borders around spots.",
                "Affected leaves may turn yellow."
            ],
            "prevention": [
                "Remove infected leaves.",
                "Avoid overhead irrigation.",
                "Keep the garden free of plant debris.",
                "Maintain proper spacing."
            ]
        },

        "Spider Mites": {
            "plant": "Tomato",
            "symptoms": [
                "Tiny pale spots on leaves.",
                "Leaves may appear discoloured.",
                "Fine webbing may be visible."
            ],
            "prevention": [
                "Inspect the undersides of leaves.",
                "Monitor plants regularly.",
                "Remove heavily affected plant material.",
                "Maintain plant health."
            ]
        },

        "Target Spot": {
            "plant": "Tomato",
            "symptoms": [
                "Brown circular leaf lesions.",
                "Concentric rings may appear.",
                "Spots can merge as damage increases."
            ],
            "prevention": [
                "Improve airflow.",
                "Avoid prolonged leaf wetness.",
                "Remove affected leaves.",
                "Keep surrounding areas clean."
            ]
        },

        "Mosaic Virus": {
            "plant": "Tomato",
            "symptoms": [
                "Mottled light and dark green leaf patterns.",
                "Leaves may become distorted.",
                "Plant growth may be affected."
            ],
            "prevention": [
                "Use healthy planting material.",
                "Clean gardening tools.",
                "Remove infected plants appropriately.",
                "Control insect vectors where relevant."
            ]
        },

        "Yellow Leaf Curl Virus": {
            "plant": "Tomato",
            "symptoms": [
                "Upward curling of leaves.",
                "Yellowing of leaf margins.",
                "Reduced plant growth."
            ],
            "prevention": [
                "Use healthy seedlings.",
                "Monitor whitefly populations.",
                "Remove infected plants appropriately.",
                "Control weeds around the growing area."
            ]
        }
    }

    for name, details in diseases.items():

        with st.expander(name):

            st.caption("Commonly affects: " + details["plant"])

            st.markdown("**Common symptoms**")

            for symptom in details["symptoms"]:
                st.markdown(f"- {symptom}")

            st.markdown("**Prevention**")

            for prevention in details["prevention"]:
                st.markdown(f"- {prevention}")

    st.info(
        "AI predictions are preliminary guidance, not a confirmed diagnosis. "
        "Consult an agricultural expert when needed."
    )
