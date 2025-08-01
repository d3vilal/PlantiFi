"""
Groq API integration for LLM responses with rate limiting and error handling.
"""
import os
import requests
import time

LLM_API_URL = os.getenv("GROQ_API_URL", "https://api.groq.com/v1/chat/completions")
LLM_API_KEY = os.getenv("GROQ_API_KEY", "")

RATE_LIMIT = 3  # max 3 requests per second
_last_call = 0

def get_llm_response(prompt, context=None, lang="English", location=None):
    global _last_call
    now = time.time()
    if now - _last_call < 1.0 / RATE_LIMIT:
        time.sleep(1.0 / RATE_LIMIT - (now - _last_call))
    _last_call = time.time()
    headers = {"Authorization": f"Bearer {LLM_API_KEY}"}
    messages = context if context else []
    messages.append({"role": "user", "content": prompt})
    payload = {
        "model": "mixtral-8x7b-32768",
        "messages": messages,
        "max_tokens": 256,
        "temperature": 0.7
    }
    try:
        resp = requests.post(LLM_API_URL, headers=headers, json=payload, timeout=10)
        if resp.ok:
            return resp.json()["choices"][0]["message"]["content"]
        return "Sorry, the AI service is unavailable."
    except Exception:
        return "Sorry, the AI service is unavailable."
