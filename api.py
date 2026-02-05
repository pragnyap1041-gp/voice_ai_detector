import joblib, librosa, numpy as np, base64, io
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI()
model = joblib.load("voice_ai_model.pkl")
le = joblib.load("label_encoder.pkl")
scaler = joblib.load("scaler.pkl")

class AudioRequest(BaseModel):
    audioBase64: str
    language: Optional[str] = "English"

@app.post("/predict")
async def predict(req: AudioRequest):
    try:
        audio_bytes = base64.b64decode(req.audioBase64)
        y, sr = librosa.load(io.BytesIO(audio_bytes), sr=22050, duration=3)
        
        # Exact matching extraction
        mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)
        mfcc_std = np.std(mfcc, axis=1)
        flatness = np.mean(librosa.feature.spectral_flatness(y=y))
        
        harmonic, percussive = librosa.effects.hpss(y)
        hnr = np.mean(np.abs(harmonic)) / (np.mean(np.abs(percussive)) + 1e-6)
        
        feat = np.hstack([mfcc_std, flatness, hnr]).reshape(1, -1)
        
        scaled_feat = scaler.transform(feat)
        pred = model.predict(scaled_feat)
        prob = np.max(model.predict_proba(scaled_feat))

        return {
            "status": "success",
            "language": req.language,
            "classification": le.inverse_transform(pred)[0].upper(),
            "confidenceScore": round(float(prob), 4),
            "explanation": "Analysis: Harmonic stability and Spectral Flatness"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

