import base64

# Path to your audio
audio_file = "/Users/pp/Downloads/sample voice 1.mp3"

# Open and read the file
with open(audio_file, "rb") as f:
    audio_bytes = f.read()

# Encode to base64
audio_base64 = base64.b64encode(audio_bytes).decode("utf-8")

# Save to a text file (optional)
with open("audio_base64.txt", "w") as f:
    f.write(audio_base64)

print("✅ Audio converted to Base64!")
print("You can find it in 'audio_base64.txt'")

