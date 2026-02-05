import base64
import requests

API_URL = "https://rey-uncoloured-waneta.ngrok-free.dev/predict"  # replace with ngrok URL if needed
API_KEY = "sk_test_123456789"
AUDIO_PATH = "/Users/pp/Downloads/sample voice 1.mp3"
LANGUAGE = "English"

# Read and encode audio
with open(AUDIO_PATH, "rb") as f:
    audio_base64 = base64.b64encode(f.read()).decode('utf-8')

# Prepare payload
payload = {
    "language": LANGUAGE,
    "audioFormat": "mp3",
    "audioBase64": audio_base64
}

# Send request
headers = {"x-api-key": API_KEY, "Content-Type": "application/json"}
response = requests.post(API_URL, json=payload, headers=headers)

print("Status code:", response.status_code)
print("Response:", response.json())

