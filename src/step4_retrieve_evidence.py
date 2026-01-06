from typing import List, Dict
from step2_claim_extractor import extract_claim
from step3_chunk_novel import load_novel, chunk_text, filter_chunks_by_character


def keywords_from_claim(claim: Dict) -> List[str]:
    """
    Convert structured claim into search keywords.
    """
    keywords = []

    if claim["event"] == "head_injury":
        keywords += ["head", "injury", "hit", "hurt"]

    if claim["effect"] == "disorientation":
        keywords += ["confused", "mistake", "wrong", "lost", "direction"]

    if claim["domain"] == "navigation":
        keywords += ["map", "route", "direction", "latitude", "longitude"]

    if claim["domain"] == "linguistics":
        keywords += ["language", "dialect", "translate", "speak"]

    if claim["domain"] == "psychology":
        keywords += ["fear", "panic", "trauma", "nervous"]

    return list(set(keywords))


def retrieve_evidence(
    chunks: List[str],
    keywords: List[str],
    top_k: int = 5
) -> List[str]:
    """
    Rank chunks by keyword match count.
    """
    scored = []

    for chunk in chunks:
        score = 0
        chunk_lower = chunk.lower()

        for kw in keywords:
            if kw in chunk_lower:
                score += 1

        if score > 0:
            scored.append((score, chunk))

    scored.sort(reverse=True, key=lambda x: x[0])

    top_chunks = [c for _, c in scored[:top_k]]
    return top_chunks


# -----------------------------
# TEST
# -----------------------------
if __name__ == "__main__":
    # Sample backstory
    backstory = (
        "During an Algerian geological survey he was struck on the head "
        "and afterwards often mixed up dates and directions."
    )

    # Step 1 & 2
    claim = extract_claim(backstory)
    print("CLAIM:", claim)

    # Step 3
    novel = load_novel("In Search of the Castaways")
    chunks = chunk_text(novel)
    paganel_chunks = filter_chunks_by_character(chunks, "Paganel")

    # Step 4
    keywords = keywords_from_claim(claim)
    print("KEYWORDS:", keywords)

    evidence = retrieve_evidence(paganel_chunks, keywords)
