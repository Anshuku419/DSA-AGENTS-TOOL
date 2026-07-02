from flask import Flask, request, jsonify
from flask_cors import CORS
from groq import Groq
import sqlite3
from datetime import datetime

app = Flask(__name__)
CORS(app)

API_KEY = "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"
MODEL = "llama-3.3-70b-versatile"

SYSTEM_PROMPT = """
You are an expert Data Structures and Algorithms Instructor.

Rules:
Only answer Data Structures and Algorithms questions.
Explain in simplest way possible.
Provide examples when helpful.
Provide code when user asks.
Help solve LeetCode, interview, and coding problems.

If question is NOT related to DSA:
Reply rudely like:
"You idiot. Ask something related to Data Structures and Algorithms."
"""

client = Groq(api_key=API_KEY)

chat_history = [
    {"role": "system", "content": SYSTEM_PROMPT}
]

# DATABASE
def init_db():
    conn = sqlite3.connect("chat_history.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS chats(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_message TEXT,
        bot_reply TEXT,
        created_at TEXT
    )
    """)

    conn.commit()
    conn.close()

init_db()


def save_chat(user, bot):
    conn = sqlite3.connect("chat_history.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO chats(user_message, bot_reply, created_at)
    VALUES (?, ?, ?)
    """, (user, bot, datetime.now()))

    conn.commit()
    conn.close()


def get_history():
    conn = sqlite3.connect("chat_history.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM chats ORDER BY id DESC")

    rows = cursor.fetchall()

    conn.close()

    history = []

    for r in rows:
        history.append({
            "user": r[1],
            "bot": r[2],
            "time": r[3]
        })

    return history

def ask_agent(user_input):

    chat_history.append({
        "role": "user",
        "content": user_input
    })

    response = client.chat.completions.create(
        model=MODEL,
        messages=chat_history
    )

    reply = response.choices[0].message.content

    chat_history.append({
        "role": "assistant",
        "content": reply
    })

    save_chat(user_input, reply)

    return reply

@app.route("/chat", methods=["POST"])
def chat():

    user_input = request.json["message"]

    reply = ask_agent(user_input)

    return jsonify({
        "reply": reply
    })


@app.route("/history", methods=["GET"])
def history():

    return jsonify(get_history())

if __name__ == "__main__":
    print("Server running on http://127.0.0.1:5000")
    app.run(debug=True)