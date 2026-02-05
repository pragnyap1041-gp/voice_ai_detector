import base64

audio_path = "sample1.mp3"   # put your audio file here

with open(audio_path, "rb") as f:
    audio_bytes = f.read()

audio_base64 = base64.b64encode(audio_bytes).decode("utf-8")

print(audio_base64)

