import pymupdf
from bidi.algorithm import get_display

with pymupdf.open("data/clinic_guide.pdf") as doc:
    page = doc[2]
    tables = page.find_tables().tables

    with open("tables.txt", "w", encoding="utf-8") as f:
        for table in tables:
            for row in table.extract():
                fixed = [get_display(cell, base_dir="R") for cell in row[::-1]]
                f.write(f"{fixed}\n")

print(f"Found {len(tables)} table(s)")