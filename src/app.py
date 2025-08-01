"""
Streamlit App for PlantiFi – AI-Powered Farm Assistant
"""
import streamlit as st
from src.chatbot.farmer_assistant import FarmerAssistant
from PIL import Image
import os

st.set_page_config(page_title="PlantiFi Farm Assistant", page_icon="🌱", layout="wide")
st.title("🌱 PlantiFi – AI-Powered Farm Assistant")

lang = st.sidebar.selectbox("Language", ["English", "Hindi"])
location = st.sidebar.text_input("Your Location (city/village)")

assistant = FarmerAssistant(lang=lang)

menu = st.sidebar.selectbox("Choose a tool", [
    "👨‍🌾 Chatbot",
    "🌿 Plant Identification",
    "🦠 Disease Detection",
    "☁️ Weather Advice",
    "📅 Crop Planner",
    "🗂️ History"
])

if menu == "👨‍🌾 Chatbot":
    st.header("👨‍🌾 Farmer Chatbot")
    if 'messages' not in st.session_state:
        st.session_state['messages'] = []
    for msg in st.session_state['messages']:
        st.chat_message(msg['role']).write(msg['content'])
    user_input = st.chat_input("Ask about crops, pests, weather, or farming...")
    if user_input:
        response = assistant.chat(user_input, user_location=location)
        st.session_state['messages'].append({"role": "user", "content": user_input})
        st.session_state['messages'].append({"role": "assistant", "content": response})
        st.chat_message("assistant").write(response)

elif menu == "🌿 Plant Identification":
    st.header("🌿 Plant Identification")
    uploaded = st.file_uploader("Upload a plant photo", type=["jpg", "jpeg", "png"])
    if uploaded:
        # TODO: Integrate plant ID model
        st.success("Plant: Tomato (Solanum lycopersicum)\nCare: Medium")

elif menu == "🦠 Disease Detection":
    st.header("🦠 Disease Detection")
    uploaded = st.file_uploader("Upload a leaf photo", type=["jpg", "jpeg", "png"])
    if uploaded:
        # TODO: Integrate disease detection model
        st.success("Status: Healthy (Confidence: 98%)\nAdvice: No action needed.")

elif menu == "☁️ Weather Advice":
    st.header("☁️ Weather-based Farming Advice")
    if location:
        advice = assistant.get_weather(location)
        st.info(advice)
    else:
        st.warning("Please enter your location in the sidebar.")

elif menu == "📅 Crop Planner":
    st.header("📅 Crop Planning & Seasonal Recommendations")
    st.info("Coming soon: Crop calendar and planning tools.")

elif menu == "🗂️ History":
    st.header("🗂️ Chat & Farm Data History")
    # TODO: Show chat/farm history
    st.info("History feature coming soon.")
