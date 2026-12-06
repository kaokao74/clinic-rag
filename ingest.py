from pathlib import Path
import pymupdf
from cleaning import clean_text

PDF_PATH = Path("data/clinic_guide.pdf")
OUTPUT_PATH = Path("extracted.txt")


def extract_pages(pdf_path):
    pages = []
    with pymupdf.open(pdf_path) as doc:
        for number, page in enumerate(doc, start=1):
            pages.append({
                "source": pdf_path.name,
                "page": number,
                "text": clean_text(page.get_text()),
            })
    return pages


if __name__ == "__main__":
    pages = extract_pages(PDF_PATH)
    with OUTPUT_PATH.open("w", encoding="utf-8") as f:
        for p in pages:
            f.write(f"===== {p['source']} | page {p['page']} =====\n{p['text']}\n")
    print(f"Extracted {len(pages)} pages")