import os
import json
import random

# Get the directory of the current file
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Load intents safely from the same folder
with open(os.path.join(BASE_DIR, "intents.json"), "r", encoding="utf-8") as f:
    intents = json.load(f)

def get_response(user_input):
    user_input = user_input.lower().strip()

    for intent in intents["intents"]:
        for pattern in intent["patterns"]:
            if pattern.lower() in user_input:
                return random.choice(intent["responses"])

    return "Sorry, I didn’t understand that. Can you please rephrase?"
