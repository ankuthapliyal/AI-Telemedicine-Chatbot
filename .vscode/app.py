import os
from flask import Flask, render_template, request, jsonify, session
from google import genai
from google.genai import types

app = Flask(__name__)
# Har baar app restart hone par naya session shuru karne ke liye random secret key
app.secret_key = os.urandom(24)

SYSTEM_INSTRUCTION = """
You are a helpful, empathetic AI Telemedicine Information Assistant.
Your tasks:
1. Provide clear, easy-to-understand information about symptoms, general medicines, and basic first-aid.
2. Always structure your response cleanly using bullet points (Possible Causes, General Care/Precautions, When to see a Doctor).
3. CRITICAL SAFETY RULE: If the user mentions severe symptoms (chest pain, difficulty breathing, severe bleeding, unconsciousness, stroke signs), immediately advise them to call emergency services (108 or 112 in India) or visit the nearest hospital emergency room right away.
4. Never prescribe restricted/schedule-H drugs or claim to be a real doctor. End every medical response with a short reminder to consult a qualified doctor.
"""

DEFAULT_WELCOME = (
    "Namaste! Main aapka **AI Telemedicine Information Assistant** hoon. "
    "Aap mujhse kisi dawai ki jaankari, normal symptoms, ya first-aid ke baare mein puch sakte hain."
)


def get_history():
    if "chat_history" not in session:
        session["chat_history"] = [
            {"role": "assistant", "content": DEFAULT_WELCOME}
        ]
    return session["chat_history"]


@app.route("/")
def index():
    history = get_history()
    saved_key = session.get("api_key") or os.environ.get("GEMINI_API_KEY", "")
    return render_template("index.html", messages=history, api_key=saved_key)


@app.route("/set-key", methods=["POST"])
def set_key():
    data = request.get_json(silent=True) or {}
    api_key = (data.get("api_key") or "").strip()
    if not api_key:
        return jsonify({"error": "Kripya valid Gemini API Key enter karein."}), 400
    session["api_key"] = api_key
    session.modified = True
    return jsonify({"status": "saved"})


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    user_message = (data.get("message") or "").strip()
    api_key = (
        (data.get("api_key") or "").strip()
        or session.get("api_key")
        or os.environ.get("GEMINI_API_KEY", "").strip()
    )

    if not api_key:
        return jsonify({"error": "API Key missing hai. Pehle API Key save karein ya env set karein."}), 400
    if not user_message:
        return jsonify({"error": "Kripya koi message ya symptom likhein."}), 400

    history = get_history()
    history.append({"role": "user", "content": user_message})

    try:
        client = genai.Client(api_key=api_key)

        contents = []
        for item in history:
            role = "model" if item["role"] == "assistant" else "user"
            contents.append(
                types.Content(
                    role=role,
                    parts=[types.Part.from_text(text=item["content"])],
                )
            )

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=contents,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_INSTRUCTION,
                temperature=0.4,
            ),
        )

        reply = response.text or "Maaf kijiye, main abhi response generate nahi kar paaya."
        history.append({"role": "assistant", "content": reply})
        session["chat_history"] = history
        session.modified = True

        return jsonify({"reply": reply})

    except Exception as e:
        history.pop()
        session["chat_history"] = history
        session.modified = True
        return jsonify({"error": f"Error: {str(e)}"}), 500


@app.route("/clear", methods=["POST"])
def clear_chat():
    session["chat_history"] = [
        {"role": "assistant", "content": DEFAULT_WELCOME}
    ]
    session.modified = True
    return jsonify({"status": "cleared", "welcome": DEFAULT_WELCOME})


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)