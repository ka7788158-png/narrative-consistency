import pandas as pd
from pathlib import Path

# ----------------------------
# 1. Load dataset.csv
# ----------------------------
DATASET_PATH = Path("data/dataset.csv")
df = pd.read_csv(DATASET_PATH)

print("Dataset loaded")
print(df.head())


# ----------------------------
# 2. Function to load novel text
# ----------------------------
def load_novel(book_name: str) -> str:
    novel_path = Path("data/novels") / f"{book_name}.txt"
    with open(novel_path, "r", encoding="utf-8") as f:
        text = f.read()
    return text


# ----------------------------
# 3. Pick ONE row (example)
# ----------------------------
row = df.iloc[0]

story_id = row["id"]
book_name = row["book_name"]
character = row["char"]
backstory = row["content"]

novel_text = load_novel(book_name)

print("\n--- SAMPLE ROW ---")
print("Story ID:", story_id)
print("Book:", book_name)
print("Character:", character)
print("Backstory:", backstory[:200], "...")
print("Novel length (chars):", len(novel_text))
