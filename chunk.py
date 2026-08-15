from pathlib import Path

TXT = Path("data/txt")

CHUNK_TOKENS = 800
OVERLAP_TOKENS = 100
CHARS_PER_TOKEN = 4

SIZE = CHUNK_TOKENS * CHARS_PER_TOKEN        # 3200 characters
OVERLAP = OVERLAP_TOKENS * CHARS_PER_TOKEN   # 400 characters
STEP = SIZE - OVERLAP                        # 2800 characters


def chunk_text(text: str, source: str) -> list[dict]:
    """Split text into overlapping fixed-size pieces."""
    chunks = []
    start = 0
    while start < len(text):
        chunks.append({
            "text": text[start:start + SIZE],
            "source": source,
            "index": len(chunks),
        })
        start += STEP
    return chunks


def load_chunks() -> list[dict]:
    all_chunks = []
    for path in sorted(TXT.glob("*.txt")):
        text = path.read_text(encoding="utf-8")
        pieces = chunk_text(text, path.name)
        all_chunks.extend(pieces)
        print(f"{path.name}: {len(text):,} chars -> {len(pieces)} chunks")
    return all_chunks


if __name__ == "__main__":
    chunks = load_chunks()
    print(f"\nTotal: {len(chunks)} chunks")
    print("\n" + "=" * 60)
    print(f"CHUNK 7  (source: {chunks[7]['source']})")
    print("=" * 60)
    print(chunks[7]["text"])