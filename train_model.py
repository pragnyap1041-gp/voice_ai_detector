import os, librosa, joblib, numpy as np
from tqdm import tqdm
from joblib import Parallel, delayed
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder, StandardScaler

def extract_final_features(file_path):
    try:
        # Load 3s at a higher sample rate for better harmonic detail
        y, sr = librosa.load(file_path, sr=22050, duration=3)
        if len(y) < sr: return None

        # 1. MFCC Variance (AI voices are unnaturally stable/robotic)
        mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)
        mfcc_std = np.std(mfcc, axis=1)

        # 2. Spectral Flatness (Detects 'mechanical' vs 'organic' sound)
        flatness = np.mean(librosa.feature.spectral_flatness(y=y))

        # 3. Harmonics vs Percussive (Humans have more breath/air noise)
        harmonic, percussive = librosa.effects.hpss(y)
        hnr = np.mean(np.abs(harmonic)) / (np.mean(np.abs(percussive)) + 1e-6)

        return np.hstack([mfcc_std, flatness, hnr])
    except: return None

if __name__ == "__main__":
    DATA_DIR = "data"
    tasks = []
    for label in ["human", "ai"]:
        p = os.path.join(DATA_DIR, label)
        for lang in os.listdir(p):
            l_p = os.path.join(p, lang)
            if os.path.isdir(l_p):
                for f in os.listdir(l_p):
                    if f.endswith(('.mp3', '.wav')): tasks.append((os.path.join(l_p, f), label))

    print(f"Training on {len(tasks)} samples...")
    results = Parallel(n_jobs=-1)(delayed(extract_final_features)(f) for f, l in tqdm(tasks))
    
    X = np.array([r for r in results if r is not None])
    y = [tasks[i][1] for i in range(len(results)) if results[i] is not None]
    
    le = LabelEncoder()
    y_enc = le.fit_transform(y)
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    # LOWER max_depth=4 prevents the 0.999 overfitting. 
    # It forces the model to actually look at vocal traits.
    clf = RandomForestClassifier(n_estimators=100, max_depth=4, random_state=42)
    clf.fit(X_scaled, y_enc)

    joblib.dump(clf, "voice_ai_model.pkl")
    joblib.dump(le, "label_encoder.pkl")
    joblib.dump(scaler, "scaler.pkl")
    print("✅ Final Model Saved. Now run api.py.")

