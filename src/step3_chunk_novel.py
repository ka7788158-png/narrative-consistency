from pathlib import Path
from typing import List

def chunk_text(
    text: str,
    chunk_size: int = 1000,
    overlap: int = 200
) -> List[str]:
    """
    Split long text into overlapping chunks.
    chunk_size & overlap are in characters (simple & reliable).
    """

    chunks = []
    start = 0
    text_len = len(text)

    while start < text_len:
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        start = end - overlap  # overlap for continuity

        if start < 0:
            start = 0

    return chunks


def load_novel(book_name: str) -> str:
    novel_path = Path("data/novels") / f"{book_name}.txt"
    with open(novel_path, "r", encoding="utf-8") as f:
        return f.read()


def filter_chunks_by_character(chunks: List[str], character: str) -> List[str]:
    """
    Keep only chunks where character is mentioned.
    Simple baseline filter.
    """
    char_lower = character.lower()
    filtered = [c for c in chunks if char_lower in c.lower()]
    return filtered


# -----------------------------
# TEST
# -----------------------------
if __name__ == "__main__":
    book_name = "In Search of the Castaways"
    character = "Paganel"

    novel_text = load_novel(book_name)
    chunks = chunk_text(novel_text)

    print("Total chunks:", len(chunks))

    char_chunks = filter_chunks_by_character(chunks, character)
    print("Chunks mentioning character:", len(char_chunks))

    print("\n--- SAMPLE CHUNK ---\n")
    print(char_chunks[0][:500])
