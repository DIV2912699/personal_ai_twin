from flask import Flask, render_template, request, jsonify
from openai import OpenAI
from dotenv import load_dotenv
import os

# --- Load environment variables ---
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

# --- Initialize OpenAI client ---
client = OpenAI(api_key=api_key)

# --- Flask setup ---
app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    try:
        user_input = request.json.get("message", "")

        if not user_input.strip():
            return jsonify({"response": "Please enter a message."})

        # --- Chat response using GPT model ---
        response = client.chat.completions.create(
            model="gpt-4o-mini",  # You can change to gpt-4o or gpt-5 if available
            messages=[
                {"role": "system", "content": "You are a helpful digital twin assistant."},
                {"role": "user", "content": user_input}
            ]
        )

        reply = response.choices[0].message.content.strip()
        return jsonify({"response": reply})

    except Exception as e:
        print("Error:", e)
        return jsonify({"response": f"An error occurred: {str(e)}"})

if __name__ == "__main__":
    app.run(debug=True)















