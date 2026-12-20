from embed import embedding
import numpy as np
import faiss

def indexing():
    embeddings, chunks = embedding()
    embeddings = np.float32(embeddings)
    faiss.normalize_L2(embeddings)
    index = faiss.IndexFlatIP(embeddings.shape[1])
    index.add(embeddings)
    print(index.ntotal)
    return index, chunks



if __name__ == "__main__":
    indexing()
