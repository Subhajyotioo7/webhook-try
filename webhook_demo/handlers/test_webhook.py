
import hmac
import hashlib
import requests
import json

# Must match your Django webhook secret
secret = "mysecret123"

# Fake payload
payload = {"test": "hello from local webhook test"}

# Convert to JSON bytes
body = json.dumps(payload).encode("utf-8")

# Create signature (like GitHub/WhatsApp does)
sig = "sha256=" + hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()

# Send request to your ngrok public URL
url = "https://shareable-jair-inherited.ngrok-free.dev/handlers/webhook/"  # 👈 replace with your ngrok URL
headers = {
    "Content-Type": "application/json",
    "X-Hub-Signature-256": sig
}

response = requests.post(url, data=body, headers=headers)
print("Status:", response.status_code)
print("Response:", response.text)
