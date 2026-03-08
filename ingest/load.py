from pathlib import Path
from pypdf import PdfReader
import pdb

DATA_DIR = Path("data/docs")


def load_pdfs():
    documents = []
    for pdf_path in DATA_DIR.glob("*.pdf"):
        reader = PdfReader(pdf_path)

        for page_number, page in enumerate(reader.pages):
            text = page.extract_text()

            if not text:
                continue  # skip empty pages

            documents.append({
                "text": text.strip(),
                "source": pdf_path.name,
                "page": page_number + 1
            })

    return documents


if __name__ == "__main__":
    docs = load_pdfs()
    print(f"Loaded {len(docs)} pages")
    print(docs[0])  # preview first page
