from flask import Flask, request, jsonify
from flask_cors import CORS
from .utils import format_kanha_reply

app = Flask(__name__)
CORS(app)

@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_text = data.get("message", "").strip()

    if not user_text:
        return jsonify({"error": "Empty message"}), 400

    result = format_kanha_reply(user_text)

    # Crisis keyword detection
    crisis_keywords = ["suicide", "kill myself", "end my life", "self harm"]
    crisis_detected = any(k.lower() in user_text.lower() for k in crisis_keywords)

    if crisis_detected:
        result["reply"] += (
            "\n\n⚠️ I sense deep pain in your words. "
            "I am here to support you, but please also reach out to someone you trust "
            "or a mental health professional immediately."
        )

    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
