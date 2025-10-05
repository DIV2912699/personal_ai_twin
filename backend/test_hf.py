import requests

# Your Hugging Face token (keep it secret!)
import os
HF_API_TOKEN = os.getenv("HF_API_TOKEN")
  # <-- paste your actual token

# The model you want to test
MODEL = "facebook/blenderbot-400M-distill"   # a free chatbot model
API_URL = f"https://api-inference.huggingface.co/models/{MODEL}"

# Headers with token
headers = {
    "Authorization": f"Bearer {HF_TOKEN}"
}

# A simple user input to send
data = {
    "inputs": "Hello! Can you tell me a fun fact?"
}

# Make the request
response = requests.post(API_URL, headers=headers, json=data)

# Print the response
print(response.json())
