import faiss
from sentence_transformers import SentenceTransformer
from index import indexing
def searching():
    index, chunks = indexing()
    Model = SentenceTransformer("all-MiniLM-L6-V2")
    query = "What rank does LoRA use?"
    query_embedding = Model.encode(query)
    print(query_embedding.shape, index.shape)


if __name__ == "__main__":
    searching()