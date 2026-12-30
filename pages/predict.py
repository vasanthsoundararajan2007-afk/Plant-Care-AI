
import streamlit as st
from pathlib import Path
import uuid
from PIL import Image
from html import escape


from database import save_prediction
from chatbot import show_floating_chatbot

# --------------------------------------------------
# DISEASE INFORMATION - ALL 15 MODEL CLASSES
# --------------------------------------------------

DISEASE_INFO = {
    "Pepper__bell___Bacterial_spot": {
        "status": "Disease Detected",
        "name": "Pepper Bacterial Spot",
        "description": "A bacterial disease affecting pepper leaves and fruit.",
        "symptoms": "Small dark spots, yellowing and leaf damage.",
        "prevention": "Use healthy planting material, avoid overhead watering and maintain good airflow."
    },
    "Pepper__bell___healthy": {
        "status": "Healthy",
        "name": "Healthy Pepper Leaf",
        "description": "The pepper leaf appears healthy according to the model.",
        "symptoms": "No obvious disease symptoms detected.",
        "prevention": "Continue suitable watering, sunlight and regular plant monitoring."
    },
    "Potato___Early_blight": {
        "status": "Disease Detected",
        "name": "Potato Early Blight",
        "description": "A fungal disease that commonly affects potato foliage.",
        "symptoms": "Brown circular spots, often with concentric rings.",
        "prevention": "Maintain good airflow, avoid wetting leaves and remove affected plant material."
    },
    "Potato___Late_blight": {
        "status": "Disease Detected",
        "name": "Potato Late Blight",
        "description": "A serious disease that can affect potato foliage and tubers.",
        "symptoms": "Dark irregular patches and rapid leaf deterioration.",
        "prevention": "Monitor plants regularly and seek local agricultural guidance when symptoms appear."
    },
    "Potato___healthy": {
        "status": "Healthy",
        "name": "Healthy Potato Leaf",
        "description": "The potato leaf appears healthy according to the model.",
        "symptoms": "No obvious disease symptoms detected.",
        "prevention": "Continue regular monitoring and suitable crop care."
    },
    "Tomato_Bacterial_spot": {
        "status": "Disease Detected",
        "name": "Tomato Bacterial Spot",
        "description": "A bacterial disease that affects tomato foliage and fruit.",
        "symptoms": "Small dark spots, leaf yellowing and possible fruit lesions.",
        "prevention": "Use healthy seeds, avoid overhead watering and maintain field sanitation."
    },
    "Tomato_Early_blight": {
        "status": "Disease Detected",
        "name": "Tomato Early Blight",
        "description": "A fungal disease that commonly affects older tomato leaves.",
        "symptoms": "Brown spots with concentric rings and surrounding yellow areas.",
        "prevention": "Remove affected leaves, maintain airflow and avoid prolonged leaf wetness."
    },
    "Tomato_Late_blight": {
        "status": "Disease Detected",
        "name": "Tomato Late Blight",
        "description": "A disease that can spread rapidly under favourable environmental conditions.",
        "symptoms": "Dark irregular leaf patches and possible pale growth around affected areas.",
        "prevention": "Monitor plants, improve airflow and seek agricultural advice promptly."
    },
    "Tomato_Leaf_Mold": {
        "status": "Disease Detected",
        "name": "Tomato Leaf Mold",
        "description": "A fungal disease commonly associated with humid growing conditions.",
        "symptoms": "Yellow patches on upper leaf surfaces and mold-like growth underneath.",
        "prevention": "Improve ventilation, reduce leaf wetness and remove affected plant material."
    },
    "Tomato_Septoria_leaf_spot": {
        "status": "Disease Detected",
        "name": "Tomato Septoria Leaf Spot",
        "description": "A fungal leaf disease that can cause premature leaf loss.",
        "symptoms": "Small circular spots with pale centres and dark borders.",
        "prevention": "Remove affected leaves, avoid overhead irrigation and maintain sanitation."
    },
    "Tomato_Spider_mites_Two_spotted_spider_mite": {
        "status": "Pest Detected",
        "name": "Tomato Spider Mites",
        "description": "Spider mites are tiny pests that feed on plant leaf tissue.",
        "symptoms": "Fine pale speckling, leaf discoloration and possible webbing.",
        "prevention": "Inspect leaf undersides regularly and seek appropriate local pest-management advice."
    },
    "Tomato__Target_Spot": {
        "status": "Disease Detected",
        "name": "Tomato Target Spot",
        "description": "A fungal disease that can affect tomato leaves and fruit.",
        "symptoms": "Brown circular lesions that may develop concentric patterns.",
        "prevention": "Maintain good airflow, reduce leaf wetness and remove affected plant material."
    },
    "Tomato__Tomato_YellowLeaf__Curl_Virus": {
        "status": "Disease Detected",
        "name": "Tomato Yellow Leaf Curl Virus",
        "description": "A viral disease that can affect tomato growth and productivity.",
        "symptoms": "Yellowing, upward leaf curling and stunted growth.",
        "prevention": "Monitor whitefly populations and use healthy planting material."
    },
    "Tomato__Tomato_mosaic_virus": {
        "status": "Disease Detected",
        "name": "Tomato Mosaic Virus",
        "description": "A viral disease that can affect tomato leaves and plant growth.",
        "symptoms": "Mottled leaf colouring, uneven green patterns and distorted growth.",
        "prevention": "Maintain tool hygiene, remove affected plants appropriately and use healthy seeds."
    },
    "Tomato_healthy": {
        "status": "Healthy",
        "name": "Healthy Tomato Leaf",
        "description": "The tomato leaf appears healthy according to the model.",
        "symptoms": "No obvious disease symptoms detected.",
        "prevention": "Continue suitable watering, sunlight and regular plant monitoring."
    }
}


# --------------------------------------------------
# PAGE STYLING
# --------------------------------------------------

def show_prediction():

    st.markdown("""
    <style>
    .stApp {
        background: #06150F;
    }

    .block-container {
        max-width: 1450px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    .predict-hero {
        position: relative;
        overflow: hidden;
        padding: 36px;
        border-radius: 22px;
        border: 1px solid rgba(95, 225, 145, 0.22);
        background:
            radial-gradient(circle at 85% 15%,
            rgba(61, 190, 110, 0.22), transparent 35%),
            linear-gradient(120deg, #0A2418, #103B27);
        margin-bottom: 25px;
    }

    .predict-eyebrow {
        color: #81E9A6;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 2px;
        text-transform: uppercase;
        margin-bottom: 12px;
    }

    .predict-title {
        color: #F2FFF6;
        font-size: 34px;
        font-weight: 750;
        margin: 0 0 10px 0;
    }

    .predict-description {
        color: #B5D3BF;
        font-size: 15px;
        line-height: 1.7;
        max-width: 700px;
    }

    .upload-panel {
        padding: 24px;
        border-radius: 18px;
        border: 1px solid rgba(110, 210, 145, 0.18);
        background: linear-gradient(145deg, #0C2117, #10291C);
        margin-bottom: 20px;
    }

    .panel-heading {
        color: #E9FFF0;
        font-size: 19px;
        font-weight: 700;
        margin-bottom: 8px;
    }

    .panel-description {
        color: #A7C4B1;
        font-size: 13px;
        line-height: 1.6;
    }

    .result-panel {
        padding: 25px;
        border-radius: 18px;
        border: 1px solid rgba(112, 230, 150, 0.24);
        background: linear-gradient(145deg, #0C2519, #102E20);
        margin-top: 20px;
        margin-bottom: 20px;
    }

    .result-label {
        color: #81E9A6;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 1.5px;
        text-transform: uppercase;
    }

    .result-name {
        color: #F1FFF5;
        font-size: 27px;
        font-weight: 750;
        margin-top: 9px;
        margin-bottom: 12px;
    }

    .info-card {
        padding: 20px;
        height: 100%;
        min-height: 145px;
        border-radius: 15px;
        border: 1px solid rgba(105, 200, 135, 0.17);
        background: #0C2117;
    }

    .info-title {
        color: #83E9A5;
        font-size: 14px;
        font-weight: 700;
        margin-bottom: 12px;
    }

    .info-text {
        color: #C0D6C7;
        font-size: 13px;
        line-height: 1.7;
    }

    div.stButton > button {
        background: linear-gradient(100deg, #37B86B, #70E49A);
        color: #062012;
        border: none;
        border-radius: 10px;
        font-weight: 750;
        min-height: 46px;
    }

    div.stButton > button:hover {
        background: linear-gradient(100deg, #54D986, #8AF0AC);
        color: #062012;
        border: none;
    }

    [data-testid="stFileUploader"] {
        background: rgba(13, 43, 27, 0.65);
        border: 1px dashed rgba(112, 230, 150, 0.4);
        border-radius: 13px;
        padding: 12px;
    }

    [data-testid="stMetric"] {
        background: #102B1D;
        border: 1px solid rgba(112, 230, 150, 0.2);
        border-radius: 13px;
        padding: 15px;
    }

    [data-testid="stMetricLabel"] {
        color: #A9CBB5;
    }

    [data-testid="stMetricValue"] {
        color: #83E9A5;
    }

    </style>
    """, unsafe_allow_html=True)

    # Floating AI Chatbot
    show_floating_chatbot("prediction")

    # --------------------------------------------------
    # HERO
    # --------------------------------------------------

    st.markdown("""
    <div class="predict-hero">
        <div class="predict-eyebrow">PLANTCARE AI / INTELLIGENT ANALYSIS</div>
        <div class="predict-title">Plant Disease Detection</div>
        <div class="predict-description">
            Upload a clear image of a plant leaf. Our trained deep learning
            model will analyse the image and identify its most likely
            condition.
        </div>
    </div>
    """, unsafe_allow_html=True)


    # --------------------------------------------------
    # UPLOAD
    # --------------------------------------------------

    st.markdown("""
    <div class="upload-panel">
        <div class="panel-heading">Upload Leaf Image</div>
        <div class="panel-description">
            Supported formats: JPG, JPEG and PNG.
            For better results, use a clear image with the leaf visible.
        </div>
    </div>
    """, unsafe_allow_html=True)

    uploaded_file = st.file_uploader(
        "Choose a plant leaf image",
        type=["jpg", "jpeg", "png"],
        key="plant_prediction_upload"
    )

    if uploaded_file is None:
        st.info("Upload a plant leaf image to begin the analysis.")
        return

    try:
        image = Image.open(uploaded_file).convert("RGB")
    except Exception:
        st.error("The uploaded file could not be opened as an image.")
        return

    preview_col, details_col = st.columns([1.15, 0.85], gap="large")

    with preview_col:
        st.image(
            image,
            caption="Uploaded plant leaf",
            width="stretch"
        )

    with details_col:
        st.markdown("""
        <div class="upload-panel">
            <div class="panel-heading">Image Details</div>
        """, unsafe_allow_html=True)

        st.write("**File name**")
        st.write(escape(uploaded_file.name))

        st.write("**Image dimensions**")
        st.write(f"{image.width} Ã— {image.height} pixels")

        st.write("**Image format**")
        st.write("RGB")

        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("")

    analyse = st.button(
        "Analyse Plant Image",
        width="stretch",
        type="primary"
    )

    if not analyse:
        return


    # --------------------------------------------------
    # PREDICTION
    # --------------------------------------------------

    with st.spinner("Analysing plant image using the trained CNN model..."):

        try:
            from prediction import predict_plant

            predicted_class, confidence = predict_plant(image)

            user_id = st.session_state.get("user_id")

            if user_id is None:
                st.error("Your login session was not found. Please log in again.")
                return

            upload_dir = Path(__file__).resolve().parent.parent / "uploads"
            upload_dir.mkdir(parents=True, exist_ok=True)

            image_filename = f"{uuid.uuid4().hex}{Path(uploaded_file.name).suffix.lower()}"
            image_path = upload_dir / image_filename
            image_path.write_bytes(uploaded_file.getvalue())

            save_prediction(
                user_id=user_id,
                image_filename=image_filename,
                predicted_class=predicted_class,
                confidence=confidence
            )

        except Exception as error:
            st.error("Prediction could not be completed.")
            st.exception(error)
            return


    # --------------------------------------------------
    # RESULT
    # --------------------------------------------------

    info = DISEASE_INFO.get(predicted_class)

    if info is None:
        info = {
            "status": "Prediction Available",
            "name": predicted_class.replace("_", " ").replace("___", " - "),
            "description": "The model identified this class, but detailed information is not available.",
            "symptoms": "Refer to an agricultural expert for further assessment.",
            "prevention": "Monitor the plant and seek local agricultural advice."
        }

    is_healthy = info["status"] == "Healthy"

    st.markdown("---")

    st.markdown("""
    <div class="result-panel">
        <div class="result-label">AI ANALYSIS COMPLETE</div>
    </div>
    """, unsafe_allow_html=True)

    if is_healthy:
        st.success("Healthy plant prediction")
    elif info["status"] == "Pest Detected":
        st.warning("Possible pest detected")
    else:
        st.warning("Possible disease detected")

    st.markdown(
        f'<div class="result-name">{escape(info["name"])}</div>',
        unsafe_allow_html=True
    )

    metric_col, status_col = st.columns(2)

    with metric_col:
        st.metric(
            "Model Confidence",
            f"{confidence:.2f}%"
        )

    with status_col:
        st.metric(
            "Predicted Category",
            info["status"]
        )

    st.progress(
        max(0.0, min(float(confidence) / 100, 1.0))
    )

    st.caption(
        "Confidence represents the model's score for its selected class. "
        "It is not a guarantee that the prediction is correct."
    )


    # --------------------------------------------------
    # INFORMATION CARDS
    # --------------------------------------------------

    st.markdown("---")
    st.subheader("Plant Health Information")

    col1, col2, col3 = st.columns(3, gap="medium")

    with col1:
        st.markdown(f"""
        <div class="info-card">
            <div class="info-title">Overview</div>
            <div class="info-text">{escape(info["description"])}</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="info-card">
            <div class="info-title">Common Symptoms</div>
            <div class="info-text">{escape(info["symptoms"])}</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="info-card">
            <div class="info-title">Prevention Suggestions</div>
            <div class="info-text">{escape(info["prevention"])}</div>
        </div>
        """, unsafe_allow_html=True)


    st.markdown("---")

    st.info(
        "This result is an AI-assisted estimate, not a confirmed diagnosis. "
        "Image quality and model limitations can affect accuracy. "
        "Consult an agricultural expert before making crop-management decisions."
    )
