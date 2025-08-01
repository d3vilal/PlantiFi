import json
import os

DB_FILE = "plantifi_db.json"

def get_history():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, "r") as f:
            return f.read()
    return "No history yet."
