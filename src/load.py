from pypdf import PdfReader
import pathlib
import re
import unicodedata


def cleanup():
    item = []
    path = "data"
    files = pathlib.Path(path).glob("*.pdf")
    for file in files:
        reader = PdfReader(file)
        content = []
        for pages in reader .pages:
            page = pages.extract_text()
            content.append(page)
        text = "\n".join(content)
        text = re.sub(r"\s+", " ", text).strip()
        text = unicodedata.normalize("NFKC", text)
        item.append({"source": file.name, "text": text})
    return item


if __name__ == "__main__":
    docs = cleanup()
    for doc in docs:
        print(doc["source"], doc["text"][:500])
