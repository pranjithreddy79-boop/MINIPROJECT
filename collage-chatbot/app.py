from flask import Flask, render_template, request
from chatbot import get_response

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get")
def get_bot_response():
    userText = request.args.get("msg")  # Get user message from URL
    return get_response(userText)       # Return bot's response

if __name__ == "__main__":
    app.run(debug=True)
