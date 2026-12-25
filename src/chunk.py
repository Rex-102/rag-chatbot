from load import cleanup
import spacy


def chunking():
    docs = cleanup()
    nlp = spacy.load("en_core_web_sm")
    chunks = []
    chunk_size = 900
    chunk_id = 0
    for doc in docs:
        current = []
        text = doc["text"]
        parsed = nlp(text)
        source = doc["source"]
        for sent in parsed.sents:
            current_sentence = sent.text.strip()
            if not current_sentence:
                continue
            if current and len(" ".join(current + [current_sentence])) > chunk_size:
                chunk = " ".join(current)
                chunks.append(
                    {"source": source, "chunk_id": chunk_id, "text": chunk})
                current = [current[-1]]
                current.append(current_sentence)
                chunk_id += 1
            else:
                current.append(current_sentence)
        if current:
            chunk = " ".join(current)
            chunks.append(
                {"source": source, "chunk_id": chunk_id, "text": chunk})
            chunk_id += 1

    return chunks


if __name__ == "__main__":
    chunks = chunking()
    print(len(chunks))
    print(chunks[100], chunks[150], chunks[10])
