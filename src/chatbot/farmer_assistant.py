"""
Farmer Assistant Chatbot
- Groq API integration for LLM
- Agricultural knowledge base with offline fallback
- Weather API integration
- Multi-language (English/Hindi)
- Conversation history/context
- Farming advice (crops, pests, diseases, weather, fertilizers)
"""
import os
from src.apis.llm_service import get_llm_response
from src.apis.weather_service import get_weather_advice
from src.apis.market_prices import get_market_price
from src.chatbot.kb import get_offline_answer
from src.chatbot.utils import translate, load_history, save_history

class FarmerAssistant:
    def __init__(self, lang="English"):
        self.lang = lang
        self.history = load_history()

    def chat(self, question, user_location=None):
        context = self.history[-5:] if self.history else []
        try:
            response = get_llm_response(question, context=context, lang=self.lang, location=user_location)
            self.history.append({"role": "user", "content": question})
            self.history.append({"role": "assistant", "content": response})
            save_history(self.history)
            return translate(response, self.lang)
        except Exception:
            # Offline fallback
            answer = get_offline_answer(question, lang=self.lang)
            self.history.append({"role": "user", "content": question})
            self.history.append({"role": "assistant", "content": answer})
            save_history(self.history)
            return translate(answer, self.lang)

    def get_weather(self, location):
        return get_weather_advice(location, lang=self.lang)

    def get_market_price(self, crop, location):
        return get_market_price(crop, location)
