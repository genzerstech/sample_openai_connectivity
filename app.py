import os
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Define the API endpoint
API_URL = "https://api.openai.com/v1/chat/completions"

# Define the JSON payload
payload = {
    "model": "gpt-3.5-turbo",
    "messages": [
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Explain REST APIs in simple words."}
    ]
}

# Set up headers
headers = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {OPENAI_API_KEY}"
}

# Send POST request
response = requests.post(API_URL, headers=headers, json=payload)

# Print formatted response
if response.status_code == 200:
    data = response.json()
    print("Response:\n")
    print(data)
    print("\n\nText Response:\n")
    print(data["choices"][0]["message"]["content"])
else:
    print("Error:", response.status_code, response.text)

