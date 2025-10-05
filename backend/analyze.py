import requests
import os

HF_TOKEN = os.getenv("HF_TOKEN")  # store in environment variable for safety
MODEL = "facebook/bart-large-cnn"  # example summarization model

headers = {"Authorization": f"Bearer {HF_TOKEN}"}

def analyze_text(text):
    url = f"https://api-inference.huggingface.co/models/{MODEL}"
    payload = {"inputs": text}
    response = requests.post(url, headers=headers, json=payload)
    try:
        return response.json()
    except:
        return {"error": "Invalid response"}
