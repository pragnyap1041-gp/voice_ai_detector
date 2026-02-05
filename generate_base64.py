import base64

audio_path = "/Users/pp/Downloads/sample_voice_1.mp3"

with open(audio_path, "rb") as f:
    audio_base64 = base64.b64encode(f.read()).decode("utf-8")

with open("audio_base64.txt", "w") as out:
    out.write(audio_base64)

print("✅ Base64 saved to audio_base64.txt")
print("Length:", len(audio_base64))

