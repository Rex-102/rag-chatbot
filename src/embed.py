from chunk import chunking
from sentence_transformers import SentenceTransformer
import numpy as np
from pathlib import Path
path = Path("embeddings.npy")


def embedding():
    chunks = chunking()

    def embedmodel(chunks):
        Model = SentenceTransformer("all-MiniLM-L6-v2")
        text = [chunk["text"] for chunk in chunks]
        textembedding = Model.encode(text, show_progress_bar=True)
        np.save(path, textembedding)
        return textembedding, chunks
    textembedding = None
    if path.exists():
        textembedding = np.load(path)
        if len(textembedding) != len(chunks):
            textembedding, _ = embedmodel(chunks)
    else:
        textembedding, _ = embedmodel(chunks)
    return textembedding, chunks


if __name__ == "__main__":
    embeddings, chunks = embedding()
    print(embeddings.shape)
