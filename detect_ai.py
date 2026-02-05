from pathlib import Path

BASE_PATH = Path("data")
HUMAN_PATH = BASE_PATH / "human"
AI_PATH = BASE_PATH / "ai"

def count_files(base_path):
    counts = {}
    for lang_folder in base_path.iterdir():
        if lang_folder.is_dir():
            counts[lang_folder.name] = len(
                [f for f in lang_folder.iterdir() if f.suffix == ".mp3"]
            )
    return counts

print("\nHuman file counts:")
human_counts = count_files(HUMAN_PATH)
for lang, count in human_counts.items():
    print(f"{lang}: {count} file(s)")

print("\nAI file counts:")
ai_counts = count_files(AI_PATH)
for lang, count in ai_counts.items():
    print(f"{lang}: {count} file(s)")

