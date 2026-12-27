import matplotlib.pyplot as plt
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay
import matplotlib.pyplot as plt
import tensorflow as tf
import numpy as np

from sklearn.metrics import classification_report
from prediction import load_model

# Dataset settings - same split used during training
DATASET_PATH = "dataset"
IMAGE_SIZE = (128, 128)
BATCH_SIZE = 32

# Load validation dataset
validation_data = tf.keras.utils.image_dataset_from_directory(
    DATASET_PATH,
    validation_split=0.2,
    subset="validation",
    seed=42,
    image_size=IMAGE_SIZE,
    batch_size=BATCH_SIZE,
    shuffle=True
)

# Get class names
class_names = validation_data.class_names

print("\nTotal classes:", len(class_names))
print("Validation images:", validation_data.cardinality().numpy()
      * BATCH_SIZE)

# Load trained model
model = load_model()

# Get actual labels and predictions together

y_true_batches = []
y_pred_batches = []

for images, labels in validation_data:

    predictions = model(images, training=False).numpy()

    predicted_labels = np.argmax(predictions, axis=1)

    y_true_batches.append(labels.numpy())
    y_pred_batches.append(predicted_labels)


# Combine all batches

y_true = np.concatenate(y_true_batches)
y_pred = np.concatenate(y_pred_batches)

print("Actual validation images:", len(y_true))
print("Predicted images:", len(y_pred))
# Generate classification report
print("\n========== CLASSIFICATION REPORT ==========\n")

print(
    classification_report(
        y_true,
        y_pred,
        labels=list(range(len(class_names))),
        target_names=class_names,
        zero_division=0
    )
)
# CONFUSION MATRIX

cm = confusion_matrix(
    y_true,
    y_pred,
    labels=range(len(class_names))
)

fig, ax = plt.subplots(figsize=(18, 15))

disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=class_names
)

disp.plot(
    cmap="Blues",
    xticks_rotation=90,
    ax=ax,
    colorbar=False
)

plt.title("PlantCare AI - Confusion Matrix")
plt.tight_layout()

plt.savefig("confusion_matrix.png", dpi=300)

print("\nConfusion matrix saved successfully!")

plt.show()