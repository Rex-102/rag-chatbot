from chunk import chunking
from sentence_transformers import SentenceTransformer


def embedding():
    chunks = chunking()
    Model = SentenceTransformer("all-MiniLM-L6-v2")
    text = [chunk["text"] for chunk in chunks]
    textembedding = Model.encode(text, show_progress_bar=True)
    return textembedding, chunks


if __name__ == "__main__":
    embeddings, chunks = embedding()
    print(embeddings.shape)
