
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer,
    PageBreak, Table, TableStyle
)
from reportlab.lib.units import inch
from pathlib import Path

OUTPUT = Path("knowledge_base/plantcare_knowledge.pdf")
OUTPUT.parent.mkdir(parents=True, exist_ok=True)

doc = SimpleDocTemplate(
    str(OUTPUT),
    pagesize=A4,
    rightMargin=45,
    leftMargin=45,
    topMargin=48,
    bottomMargin=45
)

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(
    name="MainTitle",
    parent=styles["Title"],
    fontSize=25,
    leading=32,
    textColor=colors.HexColor("#14532D"),
    alignment=TA_CENTER,
    spaceAfter=18
))
styles.add(ParagraphStyle(
    name="Section",
    parent=styles["Heading1"],
    textColor=colors.HexColor("#166534"),
    fontSize=17,
    leading=22,
    spaceBefore=15,
    spaceAfter=9
))
styles.add(ParagraphStyle(
    name="SubSection",
    parent=styles["Heading2"],
    textColor=colors.HexColor("#15803D"),
    fontSize=12,
    leading=16,
    spaceBefore=9,
    spaceAfter=5
))
styles.add(ParagraphStyle(
    name="BodyCustom",
    parent=styles["BodyText"],
    fontSize=9.5,
    leading=14,
    spaceAfter=7
))

story = []

def heading(text):
    story.append(Paragraph(text, styles["Section"]))

def subheading(text):
    story.append(Paragraph(text, styles["SubSection"]))

def para(text):
    story.append(Paragraph(text, styles["BodyCustom"]))

story.append(Spacer(1, 0.8 * inch))
story.append(Paragraph(
    "PlantCare AI",
    styles["MainTitle"]
))
story.append(Paragraph(
    "AI-Powered Plant Disease Detection and Assistance System",
    styles["Heading2"]
))
story.append(Spacer(1, 20))
para("<b>Knowledge Base for Retrieval-Augmented Generation (RAG)</b>")
para("Prepared for the PlantCare AI application.")
para("Supported crops: Tomato, Potato and Pepper (Bell Pepper).")
para("Dataset: PlantVillage-style dataset containing 20,638 images across 15 classes.")
story.append(PageBreak())

heading("1. Project Overview")
para(
    "PlantCare AI is an AI-assisted plant disease detection application. "
    "It accepts a leaf image, processes it and uses a trained Convolutional "
    "Neural Network (CNN) to classify the image into one of the supported "
    "plant disease or healthy classes."
)
para(
    "The application also provides user authentication, a dashboard, "
    "prediction history, disease analytics and an AI chatbot."
)

heading("2. Supported Crops and Disease Classes")

classes = {
    "Pepper (Bell Pepper)": [
        "Bacterial Spot",
        "Healthy"
    ],
    "Potato": [
        "Early Blight",
        "Late Blight",
        "Healthy"
    ],
    "Tomato": [
        "Bacterial Spot",
        "Early Blight",
        "Late Blight",
        "Leaf Mold",
        "Septoria Leaf Spot",
        "Spider Mites",
        "Target Spot",
        "Yellow Leaf Curl Virus",
        "Mosaic Virus",
        "Healthy"
    ]
}

for crop, diseases in classes.items():
    subheading(crop)
    for disease in diseases:
        para(f"• {disease}")

heading("3. Plant Disease Reference Information")

disease_info = [
    (
        "Pepper - Bacterial Spot",
        "Possible signs include small, dark, water-soaked-looking lesions "
        "on leaves. Severe infections may cause leaf yellowing and leaf drop.",
        "Bacterial pathogens can spread through infected plant material, "
        "water splash and contaminated tools.",
        "Use clean planting material, avoid working with wet foliage, "
        "maintain sanitation and seek local agricultural guidance."
    ),
    (
        "Potato - Early Blight",
        "Older leaves may develop brown spots with concentric ring patterns.",
        "Commonly associated with the fungus Alternaria solani.",
        "Use healthy seed tubers, rotate crops, remove infected debris "
        "and follow locally approved disease-management guidance."
    ),
    (
        "Potato - Late Blight",
        "Dark, irregular lesions may develop on leaves. Under suitable "
        "conditions, pale growth may appear around affected areas.",
        "Caused by the oomycete Phytophthora infestans.",
        "Use healthy seed, monitor crop conditions, remove infected "
        "material safely and obtain timely agricultural advice."
    ),
    (
        "Tomato - Bacterial Spot",
        "Small dark lesions may appear on leaves and sometimes on fruit.",
        "Caused by bacterial species in the Xanthomonas group.",
        "Use clean seeds and transplants, maintain sanitation and avoid "
        "unnecessary handling of wet plants."
    ),
    (
        "Tomato - Early Blight",
        "Brown leaf spots may show concentric rings and yellowing nearby.",
        "Commonly associated with Alternaria species, especially "
        "Alternaria solani.",
        "Rotate crops, remove infected debris, improve airflow and "
        "use locally recommended disease-management practices."
    ),
    (
        "Tomato - Late Blight",
        "Irregular dark lesions can spread rapidly under favourable "
        "environmental conditions.",
        "Caused by Phytophthora infestans.",
        "Use healthy planting material, monitor plants frequently and "
        "seek prompt local agricultural advice."
    ),
    (
        "Tomato - Leaf Mold",
        "Pale or yellow areas may appear on the upper leaf surface, "
        "with olive-coloured growth sometimes visible underneath.",
        "Associated with the fungus Passalora fulva.",
        "Improve ventilation, reduce prolonged leaf wetness and remove "
        "infected plant debris."
    ),
    (
        "Tomato - Septoria Leaf Spot",
        "Numerous small circular spots may develop, sometimes with "
        "pale centres and darker borders.",
        "Caused by the fungus Septoria lycopersici.",
        "Remove infected debris, avoid overhead watering and maintain "
        "good spacing between plants."
    ),
    (
        "Tomato - Spider Mites",
        "Fine stippling, leaf discolouration and sometimes webbing "
        "may be visible.",
        "Caused by feeding activity of spider mites.",
        "Inspect leaf undersides, monitor infestations and seek "
        "appropriate integrated pest-management advice."
    ),
    (
        "Tomato - Target Spot",
        "Brown lesions may develop on leaves, sometimes with "
        "concentric patterns.",
        "Associated with the fungal pathogen Corynespora cassiicola.",
        "Maintain sanitation, improve airflow and avoid prolonged "
        "leaf wetness."
    ),
    (
        "Tomato - Yellow Leaf Curl Virus",
        "Leaves may curl upward, become smaller or yellow, and plants "
        "may show reduced growth.",
        "Caused by Tomato yellow leaf curl virus; whiteflies can "
        "transmit the virus.",
        "Use healthy seedlings, monitor whiteflies and follow local "
        "integrated pest-management recommendations."
    ),
    (
        "Tomato - Mosaic Virus",
        "Leaves may show mottled light and dark green patterns, "
        "distortion or reduced growth.",
        "Tomato mosaic disease is associated with tobamoviruses.",
        "Use clean tools and planting material, maintain hygiene and "
        "avoid handling healthy plants after infected plants."
    )
]

for name, symptoms, cause, prevention in disease_info:
    subheading(name)
    para(f"<b>Symptoms:</b> {symptoms}")
    para(f"<b>Cause:</b> {cause}")
    para(f"<b>Prevention and management:</b> {prevention}")

heading("4. Healthy Plant Classes")
para(
    "Healthy classes represent leaf images without the target disease "
    "symptoms associated with the dataset labels. A model prediction of "
    "healthy is not a guarantee that the entire plant is disease-free. "
    "Other diseases, pests or nutrient problems may not be represented."
)

heading("5. Dataset and Preprocessing")
para(
    "The project dataset contains 20,638 images distributed across "
    "15 classes covering Tomato, Potato and Pepper. Approximately "
    "16,511 images are used for training and 4,127 for validation."
)
para(
    "Images are resized to 128 x 128 pixels before being passed to the "
    "CNN. Preprocessing must remain consistent with the preprocessing "
    "used during model training."
)

heading("6. CNN Model")
para(
    "A Convolutional Neural Network learns visual patterns from leaf "
    "images. Convolution layers extract features, activation functions "
    "introduce non-linearity, pooling reduces feature-map dimensions, "
    "and dense layers use extracted features for classification."
)
para(
    "The final classification layer produces scores for the 15 dataset "
    "classes. The class with the highest model score is selected as "
    "the predicted class."
)

heading("7. Application Modules")
for item in [
    "Login and Registration: authenticates users using SQLite and Bcrypt.",
    "Dashboard: displays prediction statistics and disease analytics.",
    "Prediction: accepts leaf images and displays model predictions.",
    "Prediction History: stores and displays previous user predictions.",
    "AI Chatbot: provides conversational plant-care assistance through Gemini API."
]:
    para("• " + item)

heading("8. RAG Chatbot Knowledge Retrieval")
para(
    "Retrieval-Augmented Generation combines information retrieval with "
    "large-language-model generation. A user question is converted into "
    "an embedding. Relevant knowledge chunks are retrieved from a vector "
    "index and supplied as context to the language model."
)
para(
    "The intended PlantCare AI pipeline is PDF text extraction, text "
    "chunking, embedding generation, FAISS similarity search and "
    "Gemini-based response generation."
)
para(
    "The RAG pipeline is a planned or under-development component until "
    "its indexing, retrieval and grounded response behaviour have been "
    "implemented and tested."
)

heading("9. Important Limitations")
for item in [
    "The classifier supports only the 15 classes in its training dataset.",
    "Image quality, lighting and leaf orientation may affect predictions.",
    "Different diseases can have visually similar symptoms.",
    "A model prediction is not a substitute for expert diagnosis.",
    "The chatbot should not present uncertain information as confirmed diagnosis."
]:
    para("• " + item)

heading("10. Future Enhancements")
for item in [
    "Add more crops and disease classes.",
    "Expand and diversify the image dataset.",
    "Improve model generalisation and evaluation.",
    "Complete and validate the RAG chatbot.",
    "Add multilingual plant-care assistance.",
    "Explore mobile support and additional environmental information."
]:
    para("• " + item)

heading("11. Safety and Answering Guidance")
para(
    "The chatbot should explain that image-based predictions are "
    "AI-generated estimates. It should encourage users to consult "
    "agricultural experts when symptoms are severe, unclear or spreading. "
    "It should avoid recommending chemical treatments without reliable, "
    "locally applicable guidance."
)

heading("12. Project Summary")
para(
    "PlantCare AI combines CNN-based image classification with a "
    "Streamlit application and conversational assistance. Its goal is "
    "to make preliminary plant disease information more accessible "
    "for the three supported crops."
)

doc.build(story)

print(f"PDF created successfully: {OUTPUT.resolve()}")
print(f"PDF size: {OUTPUT.stat().st_size:,} bytes")
