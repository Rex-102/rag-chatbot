from load import cleanup


def chunking():
    docs = cleanup()
    chunks = []
    chunk_size = 500
    overlap = 50
    chunk_id = 0
    for doc in docs:
        text = doc["text"]
        source = doc["source"]
        for start in range(0, len(text), chunk_size-overlap):
            chunk = text[start:start+chunk_size]
            chunks.append(
                {"source": source, "chunk_id": chunk_id, "text": chunk})
            chunk_id += 1
    return chunks


if __name__ == "__main__":
    chunks = chunking()
    print(len(chunks))
    print(chunks[100])
