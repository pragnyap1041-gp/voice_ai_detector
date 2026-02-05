from gtts import gTTS
import os

texts = {
    "English": "Hello, this is an AI voice sample.",
    "Hindi": "नमस्ते, यह एक एआई आवाज़ नमूना है।",
    "Tamil": "வணக்கம், இது ஒரு ஏ.ஐ குரல் மாதிரி.",
    "Telugu": "హలో, ఇది ఒక AI వాయిస్ నమూనా.",
    "Malayalam": "ഹലോ, ഇത് ഒരു AI ശബ്ദ സാമ്പിൾ ആണ്."
}

# Correct language codes for gTTS
lang_codes = {
    "English": "en",
    "Hindi": "hi",
    "Tamil": "ta",
    "Telugu": "te",
    "Malayalam": "ml"
}

# Create directories if they don't exist
for lang in texts.keys():
    os.makedirs(f"data/ai/{lang}", exist_ok=True)

# Generate voices
for lang, text in texts.items():
    tts = gTTS(text=text, lang=lang_codes[lang])
    tts.save(f"data/ai/{lang}/sample.mp3")
    print(f"Generated AI voice for {lang}")

