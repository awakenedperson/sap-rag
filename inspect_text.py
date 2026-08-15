import collections
import re
from pathlib import Path

for path in sorted(Path("data/txt").glob("*.txt")):
    text = path.read_text(encoding="utf-8")
    lines = [line.strip() for line in text.splitlines() if line.strip()]

    print(f"\n{'=' * 62}")
    print(f"{path.name}  —  {len(text):,} chars, {len(lines):,} non-empty lines")
    print("=" * 62)

    print("\nMOST REPEATED LINES  (page furniture?)")
    for line, n in collections.Counter(lines).most_common(10):
        print(f"  {n:4d}x  {line[:68]!r}")

    print("\nNON-ASCII CHARACTERS")
    for ch, n in collections.Counter(c for c in text if ord(c) > 127).most_common(10):
        tag = "  <- private use (icon font)" if 0xE000 <= ord(ch) <= 0xF8FF else ""
        print(f"  {n:5d}x  U+{ord(ch):04X}  {ch!r}{tag}")

    print("\nSPLIT WORDS  (capital, space, lowercase)")
    broken = collections.Counter(re.findall(r"\b[A-Z] [a-z]{2,}", text))
    print(f"  {sum(broken.values())} total occurrences")
    for frag, n in broken.most_common(8):
        print(f"  {n:4d}x  {frag!r}")

    short = sum(1 for line in lines if len(line) < 40)
    print(f"\nSHORT LINES (<40 chars): {short}/{len(lines)} = {short / len(lines):.0%}")