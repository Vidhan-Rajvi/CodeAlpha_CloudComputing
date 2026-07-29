from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from chatbot import get_response, reset_chat_session
import json
import os
import uuid
from datetime import datetime

app = Flask(__name__)
CORS(app)

CHAT_FILE = "chat_history.json"


def load_history():
    if os.path.exists(CHAT_FILE):
        with open(CHAT_FILE, "r") as f:
            history = json.load(f)
            # Ensure existing entries have an ID
            for entry in history:
                if "id" not in entry:
                    entry["id"] = str(uuid.uuid4())
            return history
    return []


def save_history(history):
    with open(CHAT_FILE, "w") as f:
        json.dump(history, f, indent=4)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "").strip()

    if not user_message:
        return jsonify({"error": "Empty message"}), 400

    bot_response = get_response(user_message)

    history = load_history()
    new_entry = {
        "id": str(uuid.uuid4()),
        "user": user_message,
        "bot": bot_response,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    history.append(new_entry)
    save_history(history)

    return jsonify({"response": bot_response, "id": new_entry["id"]})


@app.route("/history")
def get_history():
    return jsonify(load_history())

@app.route("/history/<entry_id>", methods=["DELETE"])
def delete_history_entry(entry_id):
    history = load_history()
    new_history = [entry for entry in history if entry.get("id") != entry_id]
    
    if len(history) == len(new_history):
        return jsonify({"error": "Entry not found"}), 404
        
    save_history(new_history)
    return jsonify({"message": "Entry deleted successfully"})


@app.route("/clear", methods=["POST", "GET"])
def clear():
    save_history([])
    reset_chat_session()
    return jsonify({"message": "Chat cleared successfully"})


@app.route("/health")
def health():
    return jsonify({"status": "ok", "version": "2.0.0"})


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
