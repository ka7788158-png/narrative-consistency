import pandas as pd
from pathlib import Path

from step2_claim_extractor import extract_claim
from step3_chunk_novel import load_novel, chunk_text, filter_chunks_by_character
from step4_retrieve_evidence import keywords_from_claim, retrieve_evidence
from step5_reasoner import reason_over_evidence


# -----------------------------
# PATHS
# -----------------------------
DATASET_PATH = Path("data/dataset.csv")
RESULTS_PATH = Path("results/results.csv")

RESULTS_PATH.parent.mkdir(exist_ok=True)


# -----------------------------
# LOAD DATASET
# -----------------------------
df = pd.read_csv(DATASET_PATH)

results = []


# -----------------------------
# CACHE NOVELS (IMPORTANT)
# -----------------------------
novel_cache = {}


def get_novel_chunks(book_name, character):
    """
    Load novel once and reuse chunks (speed + clean).
    """
    if book_name not in novel_cache:
        novel_text = load_novel(book_name)
        chunks = chunk_text(novel_text)
        novel_cache[book_name] = chunks

    chunks = novel_cache[book_name]
    return filter_chunks_by_character(chunks, character)


# -----------------------------
# MAIN LOOP
# -----------------------------
for _, row in df.iterrows():
    story_id = row["id"]
    book_name = row["book_name"]
    character = row["char"]
    backstory = row["content"]

    # Step 2
    claim = extract_claim(backstory)

    # Step 3
    character_chunks = get_novel_chunks(book_name, character)

    # Step 4
    keywords = keywords_from_claim(claim)
    evidence = retrieve_evidence(character_chunks, keywords)

    # Step 5
    reasoning = reason_over_evidence(claim, evidence)

    results.append({
        "id": story_id,
        "prediction": reasoning["decision"],
        "support_score": reasoning["support_score"],
        "contradict_score": reasoning["contradict_score"]
    })


# -----------------------------
# SAVE RESULTS
# -----------------------------
results_df = pd.DataFrame(results)
results_df.to_csv(RESULTS_PATH, index=False)

print("✅ results.csv generated at:", RESULTS_PATH)
print(results_df.head())
