import requests
import os

def farmer_chatbot(question, lang="English"):
    # Example: Use OpenAI or Google Generative AI (fallback to offline)
    try:
        api_key = os.getenv("OPENAI_API_KEY")
        if api_key:
            resp = requests.post(
                "https://api.openai.com/v1/chat/completions",
                headers={"Authorization": f"Bearer {api_key}"},
                json={
                    "model": "gpt-3.5-turbo",
                    "messages": [{"role": "system", "content": "You are an agricultural expert."}, {"role": "user", "content": question}],
                    "max_tokens": 256
                }, timeout=10
            )
            if resp.ok:
                return resp.json()["choices"][0]["message"]["content"]
        # Fallback: simple offline answer
        return "Sorry, I can't answer that right now. Please check your internet connection."
    except Exception:
        return "Sorry, I can't answer that right now. Please check your internet connection."
