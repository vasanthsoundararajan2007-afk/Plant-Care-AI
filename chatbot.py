
import streamlit as st
import re
from html import escape


# ==================================================
# PLANTCARE AI KNOWLEDGE BASE
# ==================================================

KNOWLEDGE = {

    "greeting": {
        "keywords": ["hello", "hi", "hey", "good morning", "good evening"],
        "answer": """
Hello! Welcome to PlantCare AI.

I'm your plant health assistant.

I can help you with:
- Plant disease information
- Tomato and potato care
- Disease symptoms
- Prevention practices
- Watering guidance
- Understanding CNN predictions

What would you like to know?
"""
    },

    "early_blight": {
        "keywords": ["early blight", "early disease"],
        "answer": """
### Early Blight

Early blight is a fungal disease affecting tomato and potato plants.

**Common symptoms**
- Brown circular spots.
- Target-like rings inside spots.
- Yellowing around affected areas.
- Older leaves may be affected first.

**Prevention**
1. Maintain good airflow.
2. Avoid prolonged leaf wetness.
3. Remove affected plant material.
4. Keep the growing area clean.
5. Monitor plants regularly.

Consult an agricultural expert for confirmation.
"""
    },

    "late_blight": {
        "keywords": ["late blight", "late disease"],
        "answer": """
### Late Blight

Late blight is a serious disease that can affect tomato and potato crops.

**Common symptoms**
- Irregular dark patches on leaves.
- Rapid deterioration of affected foliage.
- Pale growth may appear around affected areas.

**Prevention**
1. Monitor plants regularly.
2. Maintain suitable spacing.
3. Avoid prolonged leaf wetness.
4. Remove affected plant material appropriately.

Seek agricultural guidance if you suspect late blight.
"""
    },

    "bacterial_spot": {
        "keywords": ["bacterial spot", "bacteria spot"],
        "answer": """
### Bacterial Spot

Bacterial spot can affect tomato and pepper plants.

**Symptoms**
- Small dark leaf spots.
- Yellow areas around some spots.
- Possible fruit lesions.

**Prevention**
- Use healthy planting material.
- Keep tools clean.
- Avoid handling wet plants unnecessarily.
- Maintain growing-area sanitation.
"""
    },

    "leaf_mold": {
        "keywords": ["leaf mold", "leaf mould"],
        "answer": """
### Tomato Leaf Mold

Leaf mold is a fungal disease commonly associated with humid conditions.

**Symptoms**
- Yellow patches on upper leaf surfaces.
- Olive-green or greyish growth underneath.
- Affected leaves may dry.

**Prevention**
- Improve air circulation.
- Avoid overcrowding.
- Manage humidity.
- Remove affected plant material.
"""
    },

    "septoria": {
        "keywords": ["septoria", "septoria leaf spot"],
        "answer": """
### Tomato Septoria Leaf Spot

Septoria leaf spot is a fungal disease affecting tomato foliage.

**Symptoms**
- Small circular spots.
- Pale centres with darker borders.
- Yellowing and premature leaf loss.

**Prevention**
- Remove affected leaves.
- Avoid overhead watering.
- Maintain good airflow.
- Keep the growing area clean.
"""
    },

    "spider_mites": {
        "keywords": ["spider mite", "spider mites", "mites"],
        "answer": """
### Spider Mites

Spider mites are tiny pests that feed on plant leaf tissue.

**Symptoms**
- Fine pale speckling.
- Leaf discoloration.
- Possible fine webbing.
- Reduced plant vigour.

**Management**
- Inspect the undersides of leaves.
- Monitor plants regularly.
- Seek suitable local pest-management guidance.
"""
    },

    "target_spot": {
        "keywords": ["target spot"],
        "answer": """
### Tomato Target Spot

Target spot is a fungal disease that can affect tomato leaves and fruit.

**Symptoms**
- Brown circular lesions.
- Concentric patterns may develop.
- Leaf damage can increase over time.

**Prevention**
- Maintain airflow.
- Reduce prolonged leaf wetness.
- Remove affected plant material.
- Monitor plants regularly.
"""
    },

    "yellow_leaf_curl": {
        "keywords": ["yellow leaf curl", "leaf curl virus", "yellow curl"],
        "answer": """
### Tomato Yellow Leaf Curl Virus

This viral disease can affect tomato growth and productivity.

**Symptoms**
- Yellowing leaves.
- Upward leaf curling.
- Stunted growth.

**Prevention**
- Monitor whitefly populations.
- Use healthy planting material.
- Remove infected plants appropriately.
- Seek agricultural advice.
"""
    },

    "mosaic_virus": {
        "keywords": ["mosaic virus", "tomato mosaic"],
        "answer": """
### Tomato Mosaic Virus

Tomato mosaic virus can affect leaf appearance and plant growth.

**Symptoms**
- Mottled leaf colouring.
- Uneven green patterns.
- Distorted growth.

**Prevention**
- Maintain tool hygiene.
- Use healthy seeds.
- Remove affected plants appropriately.
- Follow local agricultural recommendations.
"""
    },

    "watering": {
        "keywords": ["water", "watering", "irrigation"],
        "answer": """
### Plant Watering Guidance

Good watering practices support healthy plant growth.

1. Check soil moisture before watering.
2. Water near the soil rather than directly over foliage.
3. Ensure proper drainage.
4. Adjust watering according to weather and plant needs.
5. Avoid waterlogged soil.

Different plants need different watering schedules.
"""
    },

    "yellow_leaves": {
        "keywords": ["yellow leaves", "leaves yellow", "yellowing"],
        "answer": """
### Why Are Plant Leaves Turning Yellow?

Possible causes include:

1. Too much or too little water.
2. Nutrient deficiencies.
3. Insufficient light.
4. Natural ageing.
5. Pest or disease problems.

**What to check**
- Soil moisture.
- Which leaves are affected.
- Light conditions.
- Presence of spots or other symptoms.

Yellow leaves alone are not enough to identify a disease.
"""
    },

    "prevention": {
        "keywords": ["prevention", "prevent disease", "avoid disease"],
        "answer": """
### Plant Disease Prevention

Useful general practices:

1. Start with healthy seeds and seedlings.
2. Maintain suitable plant spacing.
3. Keep tools and growing areas clean.
4. Monitor leaves regularly.
5. Remove affected plant material appropriately.
6. Manage watering and drainage.
7. Check plants for pests.

Early observation helps identify potential problems sooner.
"""
    },

    "tomato": {
        "keywords": ["tomato", "tomatoes"],
        "answer": """
### Tomato Plant Care

Tomato plants need suitable growing conditions.

**Important practices**
- Provide adequate sunlight.
- Maintain consistent soil moisture.
- Ensure good airflow.
- Support growing plants where needed.
- Monitor leaves regularly.

PlantCare AI supports several tomato leaf categories.
You can upload a tomato leaf image on the Prediction page.
"""
    },

    "potato": {
        "keywords": ["potato", "potatoes"],
        "answer": """
### Potato Plant Care

Important practices include:

- Use healthy planting material.
- Maintain suitable soil moisture.
- Provide appropriate growing conditions.
- Monitor leaves regularly.
- Watch for early and late blight symptoms.

Use the Prediction page to analyse a potato leaf image.
"""
    },

    "pepper": {
        "keywords": ["pepper", "bell pepper", "capsicum"],
        "answer": """
### Pepper Plant Care

Pepper plants benefit from:

- Suitable sunlight.
- Well-drained soil.
- Consistent soil moisture.
- Regular pest monitoring.
- Good airflow.

PlantCare AI supports pepper bacterial spot and healthy pepper leaf categories.
"""
    },

    "model": {
        "keywords": [
            "your model", "cnn", "machine learning",
            "how do you predict", "prediction model",
            "how does it work", "deep learning"
        ],
        "answer": """
### How PlantCare AI Works

PlantCare AI uses a Convolutional Neural Network (CNN).

**Prediction process**

1. Upload a plant leaf image.
2. The image is converted to RGB.
3. The image is resized to 128 × 128 pixels.
4. The CNN processes the image.
5. The model selects one of its 15 trained classes.
6. The application displays the prediction and confidence.

The output is an AI estimate, not a confirmed diagnosis.
"""
    },

    "healthy": {
        "keywords": ["healthy plant", "healthy leaves", "plant healthy"],
        "answer": """
### Maintaining Healthy Plants

- Provide suitable sunlight.
- Maintain appropriate soil moisture.
- Use suitable growing conditions.
- Monitor unusual leaf changes.
- Provide balanced nutrients according to plant needs.

A healthy AI prediction does not guarantee that a plant is disease-free.
"""
    },

    "thanks": {
        "keywords": ["thank you", "thanks"],
        "answer": "You're welcome! Keep learning about plant health and good growing practices."
    }
}


# ==================================================
# RESPONSE ENGINE
# ==================================================

def get_bot_response(message):

    message = message.lower().strip()
    message = re.sub(r"[^a-z0-9\s]", " ", message)
    message = re.sub(r"\s+", " ", message)

    if not message:
        return "Please enter a plant health question."

    # Match the longest relevant keyword first
    matches = []

    for topic, details in KNOWLEDGE.items():

        for keyword in details["keywords"]:

            normalized_keyword = keyword.lower()

            pattern = r"\b" + re.escape(normalized_keyword) + r"\b"

            if re.search(pattern, message):
                matches.append(
                    (len(normalized_keyword), details["answer"])
                )

    if matches:
        matches.sort(key=lambda item: item[0], reverse=True)
        return matches[0][1]

    return """
### I'm here to help with plant health!

I couldn't identify the exact topic of your question.

Try asking about:

- Tomato diseases
- Potato diseases
- Pepper plant care
- Early blight
- Late blight
- Leaf mold
- Septoria leaf spot
- Spider mites
- Yellow leaves
- Plant watering
- Disease prevention
- CNN prediction process

You can also upload a leaf image using the Prediction page.
"""


# ==================================================
# CHATBOT PAGE
# ==================================================

def show_chatbot():

    # --------------------------------------------------
    # PAGE STYLE
    # --------------------------------------------------

    st.markdown("""
    <style>

    .stApp {
        background: #06150F;
    }

    .block-container {
        max-width: 1350px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    .chat-hero {
        padding: 34px;
        border-radius: 22px;
        border: 1px solid rgba(95, 225, 145, 0.23);
        background:
            radial-gradient(circle at 85% 15%,
            rgba(61, 190, 110, 0.22), transparent 35%),
            linear-gradient(120deg, #0A2418, #103D27);
        margin-bottom: 25px;
    }

    .chat-eyebrow {
        color: #81E9A6;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 2px;
        margin-bottom: 12px;
    }

    .chat-title {
        color: #F1FFF5;
        font-size: 32px;
        font-weight: 750;
        margin-bottom: 10px;
    }

    .chat-description {
        color: #B5D3BF;
        font-size: 14px;
        line-height: 1.7;
    }

    .chat-info {
        padding: 18px;
        border-radius: 15px;
        background: #0D281B;
        border: 1px solid rgba(100, 210, 140, 0.18);
        margin-bottom: 20px;
    }

    .chat-info-title {
        color: #82E9A5;
        font-size: 14px;
        font-weight: 700;
        margin-bottom: 6px;
    }

    .chat-info-text {
        color: #B5D3BF;
        font-size: 13px;
    }

    div.stButton > button {
        border-radius: 10px;
        border: 1px solid rgba(112, 230, 150, 0.25);
        background: #103522;
        color: #E9FFF0;
        min-height: 42px;
        font-weight: 600;
    }

    div.stButton > button:hover {
        background: #1C5938;
        color: white;
        border-color: #70E49A;
    }

    [data-testid="stChatMessage"] {
        border: 1px solid rgba(112, 230, 150, 0.12);
        border-radius: 14px;
        background: rgba(13, 40, 27, 0.65);
        padding: 12px;
    }

    [data-testid="stChatInput"] {
        border-color: rgba(112, 230, 150, 0.3);
    }

    </style>
    """, unsafe_allow_html=True)


    # --------------------------------------------------
    # HERO
    # --------------------------------------------------

    st.markdown("""
    <div class="chat-hero">
        <div class="chat-eyebrow">PLANTCARE AI / PLANT HEALTH SUPPORT</div>
        <div class="chat-title">PlantCare AI Assistant</div>
        <div class="chat-description">
            Your digital plant health assistant for understanding
            diseases, identifying common symptoms and learning
            better plant-care practices.
        </div>
    </div>
    """, unsafe_allow_html=True)


    # --------------------------------------------------
    # INITIAL CHAT
    # --------------------------------------------------

    if "chat_history" not in st.session_state:

        st.session_state.chat_history = [
            {
                "role": "assistant",
                "content": (
                    "Hello! Welcome to PlantCare AI. "
                    "Ask me about plant diseases, symptoms, "
                    "prevention or plant care."
                )
            }
        ]


    # --------------------------------------------------
    # CHAT CONTROLS
    # --------------------------------------------------

    control_col, clear_col = st.columns([4, 1])

    with control_col:
        st.markdown("""
        <div class="chat-info">
            <div class="chat-info-title">Plant Health Knowledge Assistant</div>
            <div class="chat-info-text">
                Ask a question or select one of the suggested topics below.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with clear_col:

        if st.button("Clear Chat", use_container_width=True):
            st.session_state.chat_history = [
                {
                    "role": "assistant",
                    "content": "Conversation cleared. What would you like to learn about plant health?"
                }
            ]
            st.rerun()


    # --------------------------------------------------
    # SUGGESTED QUESTIONS
    # --------------------------------------------------

    st.markdown("#### Explore plant health")

    suggestions = [
        "What is early blight?",
        "Why are leaves yellow?",
        "How do I care for tomatoes?",
        "Explain your CNN model."
    ]

    suggestion_cols = st.columns(4)

    for index, question in enumerate(suggestions):

        with suggestion_cols[index]:

            if st.button(
                question,
                key=f"plantcare_suggestion_{index}",
                use_container_width=True
            ):

                st.session_state.chat_history.append({
                    "role": "user",
                    "content": question
                })

                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": get_bot_response(question)
                })

                st.rerun()


    st.divider()


    # --------------------------------------------------
    # DISPLAY CONVERSATION
    # --------------------------------------------------

    for chat in st.session_state.chat_history:

        with st.chat_message(chat["role"]):
            st.markdown(chat["content"])


    # --------------------------------------------------
    # USER INPUT
    # --------------------------------------------------

    user_message = st.chat_input(
        "Ask about plant diseases, symptoms or plant care..."
    )

    if user_message:

        st.session_state.chat_history.append({
            "role": "user",
            "content": user_message
        })

        answer = get_bot_response(user_message)

        st.session_state.chat_history.append({
            "role": "assistant",
            "content": answer
        })

        st.rerun()
