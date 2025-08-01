"""
Offline agricultural knowledge base for fallback answers.
"""
def get_offline_answer(question, lang="English"):
    # TODO: Implement with local data/ JSONs
    if lang == "Hindi":
        return "[हिंदी] यह ऑफलाइन उत्तर है।"
    return "This is an offline fallback answer."
