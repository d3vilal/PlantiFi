# PlantiFi – AI-Powered Farm Assistant 🌱

PlantiFi is a production-ready, multi-platform farm assistant for Indian and global farmers. It features a Streamlit web app, CLI tools, plant and pest identification, weather-based advice, crop planning, and multi-language support (English/Hindi).

## Features
- Farmer chatbot (web & CLI) with Groq LLM and offline fallback
- Plant/pest photo analysis
- Weather-based recommendations (OpenWeatherMap)
- Crop calendar & planning
- Market price integration
- Multi-language (English/Hindi)
- Local database for chat/farm data
- Professional UI and CLI (Rich)
- Error handling, rate limiting, offline mode

## Setup
1. Clone the repo and install requirements:
   ```
   pip install -r requirements.txt
   ```
2. Copy `.env.example` to `.env` and add your API keys.
3. Run the web app:
   ```
   streamlit run src/app.py
   ```
4. Use the CLI:
   ```
   python src/cli.py --help
   ```

## Directory Structure
- `src/` – Main application code
- `data/` – Agricultural databases
- `.env.example` – Environment variable template

## Screenshots
<!-- Add screenshots here -->

## Demo
<!-- Add demo link or GIF here -->

---
