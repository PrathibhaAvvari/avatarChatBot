from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

responses = {
    "hi": ["Hello!", "Hey there!", "Hi! How can I help you today?"],
    "how are you": ["I'm great! How are you?", "Doing awesome!"],
    "your name": ["I'm ChatBuddy, your friendly chatbot!"],
    "bye": ["Goodbye!", "See you later!", "Take care!"]
}

def get_response(message):
    message = message.lower()
    for key in responses:
        if key in message:
            return random.choice(responses[key])
    return random.choice([
        "That's interesting!",
        "Tell me more!",
        "Hmm, could you explain that a bit more?",
        "Let's talk about something fun!"
    ])

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def chat():
    user_message = request.json["message"]
    bot_reply = get_response(user_message)
    return jsonify({"reply": bot_reply})

if __name__ == "__main__":
    app.run(debug=True)
