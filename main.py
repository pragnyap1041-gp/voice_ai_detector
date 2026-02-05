from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel
import base64
import io
import librosa
import numpy as np

app = FastAPI(title="AI Generated Voice Detection API")

API_KEY = "demo_api_key"

class AudioRequest(BaseModel):
    audio_base64: str

@app.post("/detect-voice")
def detect_voice(request: AudioRequest, x_api_key: str = Header(None)):
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API Key")

    try:
        audio_bytes = base64.b64decode(request.audio_base64)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid Base64 audio")

    try:
        audio_data, sr = librosa.load(io.BytesIO(audio_bytes), sr=None)
    except Exception:
        raise HTTPException(status_code=400, detail="Could not load audio")

    # Extract MFCC features
    mfccs = librosa.feature.mfcc(y=audio_data, sr=sr, n_mfcc=13)
    mfccs_mean = np.mean(mfccs.T, axis=0).tolist()

    return {
        "classification": "HUMAN",
        "confidence": 0.5,
        "language": "Unknown",
        "mfccs_mean": mfccs_mean,
        "audio_length_samples": len(audio_data),
        "sample_rate": sr,
        "explanation": ["MFCC features extracted successfully"]
    }

