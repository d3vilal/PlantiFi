import streamlit as st
from utils.chatbot import farmer_chatbot
from utils.plant import identify_plant, detect_disease
from utils.weather import get_weather_advice
from utils.crops import crop_planner
from utils.db import get_history
from utils.lang import translate

st.set_page_config(page_title="PlantiFi Farm Assistant", page_icon="🌱", layout="wide")
st.title("🌱 PlantiFi – AI-Powered Farm Assistant")

menu = st.sidebar.selectbox("Choose a tool", [
    "👨‍🌾 Farmer Chatbot",
    "🌿 Plant Identification",
    "🦠 Disease Detection",
    "☁️ Weather Advice",
    "📅 Crop Planner",
    "🗂️ Chat & Farm History"
])

lang = st.sidebar.selectbox("Language", ["English", "Hindi"])

if menu == "👨‍🌾 Farmer Chatbot":
    st.header("👨‍🌾 Ask the Farm Chatbot")
    user_input = st.text_input("Ask a question about crops, pests, weather, or farming:")
    if user_input:
        answer = farmer_chatbot(user_input, lang=lang)
        st.write(translate(answer, lang))

elif menu == "🌿 Plant Identification":
    st.header("🌿 Plant Identification")
    uploaded = st.file_uploader("Upload a plant photo")
    if uploaded:
        result = identify_plant(uploaded)
        st.write(result)

elif menu == "🦠 Disease Detection":
    st.header("🦠 Disease Detection")
    uploaded = st.file_uploader("Upload a leaf photo")
    if uploaded:
        result = detect_disease(uploaded)
        st.write(result)

elif menu == "☁️ Weather Advice":
    st.header("☁️ Weather-based Farming Advice")
    location = st.text_input("Enter your location (city/village):")
    if location:
        advice = get_weather_advice(location, lang=lang)
        st.write(translate(advice, lang))

elif menu == "📅 Crop Planner":
    st.header("📅 Crop Planning & Seasonal Recommendations")
    st.write(crop_planner(lang=lang))

elif menu == "🗂️ Chat & Farm History":
    st.header("🗂️ Chat & Farm Data History")
    st.write(get_history())
