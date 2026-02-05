import os
import librosa
import numpy as np

DATA_PATH = "data"
MAX_ENGLISH = 2000   # limit English samples
N_MFCC = 13

X = []
y = []

def extract_mfcc(file_path):
    try:
        audio, sr = librosa.load(file_path, sr=16000)
        mfcc = librosa.feature.mfcc(y=audio, sr=sr, n_mfcc=N_MFCC)
        return np.mean(mfcc.T, axis=0)
    except Exception as e:
        return None

def process_category(category, label):
    category_path = os.path.join(DATA_PATH, category)

    for lang in os.listdir(category_path):
        lang_path = os.path.join(category_path, lang)
        if not os.path.isdir(lang_path):
            continue

        files = os.listdir(lang_path)
        if lang.lower() == "english":
            files = files[:MAX_ENGLISH]

        print(f"Processing {category}/{lang} ({len(files)} files)")

        for file in files:
            file_path = os.path.join(lang_path, file)
            features = extract_mfcc(file_path)

            if features is not None:
                X.append(features)
                y.append(label)

# Human = 0, AI = 1
process_category("human", 0)
process_category("ai", 1)

X = np.array(X)
y = np.array(y)

np.savez("features.npz", X=X, y=y)

print("✅ Feature extraction complete")
print("X shape:", X.shape)
print("y shape:", y.shape)

