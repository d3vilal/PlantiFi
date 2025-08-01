from PIL import Image
import numpy as np

def identify_plant(image_file):
    # Placeholder: In production, use a lightweight ML model
    try:
        img = Image.open(image_file)
        arr = np.array(img)
        # Dummy logic
        return "Plant: Tomato (Solanum lycopersicum)\nCare: Medium"
    except Exception:
        return "Could not identify plant. Please upload a clear photo."

def detect_disease(image_file):
    # Placeholder: In production, use a lightweight CNN
    try:
        img = Image.open(image_file)
        arr = np.array(img)
        # Dummy logic
        return "Status: Healthy\nAdvice: No action needed."
    except Exception:
        return "Could not detect disease. Please upload a clear leaf photo."
