import os
import time
from gtts import gTTS

lang = "Malayalam"
num_files_to_generate = 5
folder = f"data/ai/{lang}"

# Make sure folder exists
os.makedirs(folder, exist_ok=True)

# Find the starting index (so we don't overwrite existing files)
existing_files = [f for f in os.listdir(folder) if f.endswith(".mp3")]
start_index = len(existing_files) + 1

for i in range(start_index, start_index + num_files_to_generate):
    text = f"Sample AI Malayalam sentence {i}"
    try:
        tts = gTTS(text=text, lang="ml")
        filepath = os.path.join(folder, f"sample_{i}.mp3")
        tts.save(filepath)
        print(f"Generated AI voice for {lang} sample {i}")
    except Exception as e:
        print(f"Error generating {lang} sample {i}: {e}")
        print("Waiting 10 seconds before retrying...")
        time.sleep(10)

