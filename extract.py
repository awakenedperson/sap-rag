from pathlib import Path
from pypdf import PdfReader

DATA = Path ("data")
OUT = DATA / "txt"
OUT.mkdir(exist_ok=True)
#None, none = the whole file.
SOURCE = [
    ("Getting Started with SAP Datasphere.pdf", None, None)
]
NOISE = {
    "Getting Started with SAP Datasphere",
}

def clean(text: str) -> str:
    kept = [line for line in text.splitlines() if line.strip() not in NOISE]
    return "\n".join(kept)

for name, first, last in SOURCE:
    reader = PdfReader (DATA / name)
    start = (first or 1) -1
    end = last or len (reader.pages)
    pages = reader.pages[start:end]
    
    text = "\n\n".join(page.extract_text() or "" for page in pages)
    
    text = clean("\n\n".join(page.extract_text() or "" for page in pages))
    
    stem = Path(name).stem
    label = f"-p{first}-{last}" if first else ""
    out = OUT / f"{stem}{label}.txt"
    out.write_text(text, encoding="utf-8")
    
    print(f"{out.name}: {len(pages)} pages, {len(text):,} chars, "
          f"{len(text) // max(len(pages), 1):,} chars/page")
    