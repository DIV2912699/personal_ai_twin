import sqlite3
from collections import Counter
import openai
import os

DB_NAME = "personal_ai.db"

# Set your OpenAI API key (or set it as environment variable)
openai.api_key = "YOUR_OPENAI_API_KEY"

def fetch_user_data():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT data_type, content FROM user_data")
    rows = cursor.fetchall()
    conn.close()
    return rows

def analyze_habits():
    data = fetch_user_data()
    if not data:
        return "No user data available to analyze."

    types_counter = Counter([row[0] for row in data])
    
    # Build a summary string for GPT
    summary_text = "User data summary:\n"
    for dtype, count in types_counter.items():
        summary_text += f"- {dtype}: {count} entries\n"

    # Include last 3 emails/meetings
    emails = [row[1] for row in data if row[0] == "email"]
    if emails:
        summary_text += "Recent Emails/Meetings:\n"
        for e in emails[-3:]:
            summary_text += f"  • {e}\n"

    # Use GPT to generate advice
    prompt = f"""
You are a personal AI assistant. Here is the user's data summary:
{summary_text}

Provide 3 concise habit or health suggestions for the user in friendly natural language.
"""
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "system", "content": "You are a helpful AI assistant."},
                      {"role": "user", "content": prompt}],
            max_tokens=150
        )
        advice = response.choices[0].message.content.strip()
    except Exception as e:
        advice = f"Error generating advice: {e}"

    return advice

# Test
if __name__ == "__main__":
    print(analyze_habits())

