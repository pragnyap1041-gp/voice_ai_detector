import librosa
import numpy as np
import joblib
import sys
from pathlib import Path

# Load trained model
model = joblib.load("voice_ai_model.pkl")

def extract_mfcc(file_path):
    audio, sr = librosa.load(file_path, sr=16000)
    mfcc = librosa.feature.mfcc(y=audio, sr=sr, n_mfcc=13)
    mfcc_mean = np.mean(mfcc.T, axis=0)
    return mfcc_mean

if len(sys.argv) < 2:
    print("Usage: python3 predict_audio.py path/to/audio.mp3")
    sys.exit(1)

audio_file = sys.argv[1]

if not Path(audio_file).exists():
    print("File not found!")
    sys.exit(1)

features = extract_mfcc(audio_file).reshape(1, -1)
prediction = model.predict(features)[0]

if prediction == 0:
    print("🎤 Prediction: HUMAN voice")
else:
    print("🤖 Prediction: AI-generated voice")

