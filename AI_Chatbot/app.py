from flask import Flask, render_template, request, jsonify
import json
import re

app = Flask(__name__)

# Load dataset
with open("dataset.json", "r") as file:
    dataset = json.load(file)

def tokenize(text):
    text = text.lower()
    return re.findall(r"\b\w+\b", text)

def get_response(user_input):
    words = tokenize(user_input)
    scores = {}

    for intent, data in dataset.items():
        match_count = sum(word in data["keywords"] for word in words)
        scores[intent] = match_count

    best_intent = max(scores, key=scores.get)
    if scores[best_intent] == 0:
        return "I'm not sure about that. Could you rephrase?"
    return dataset[best_intent]["response"]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json.get("message")
    response = get_response(user_input)
    return jsonify({"reply": response})

if __name__ == "__main__":
    app.run(debug=True)
