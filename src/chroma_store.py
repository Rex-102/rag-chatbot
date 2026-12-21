import chromadb
from embed import embedding
from sentence_transformers import SentenceTransformer

chroma_client = chromadb.Client()
embeddings, chunks = embedding()
embeddings = embeddings.tolist()
Model = SentenceTransformer("all-MiniLM-L6-v2")


def chroma():
    collection = chroma_client.create_collection(
        name="my_collection", metadata={"hnsw:space": "cosine"})
    collection.add(ids=[str(chunk["chunk_id"]) for chunk in chunks],
                   embeddings=embeddings,
                   documents=[chunk["text"] for chunk in chunks],
                   metadatas=[{"source": chunk["source"]} for chunk in chunks]
                   )
    return collection


def query(collection, question):
    question = [question]
    query_embed = Model.encode_query(question)
    query_embed = query_embed.tolist()
    results = collection.query(query_embeddings=query_embed, n_results=5)
    return results


if __name__ == "__main__":
    collection = chroma()
    print(collection.count())
    question = "What rank does LoRA use?"
    results = query(collection, question)
    documents = results["documents"][0]
    metadatas = results["metadatas"][0]
    distances = results["distances"][0]
    for document, metadata, distance in zip(documents, metadatas, distances):
        similarity = 1 - distance
        print(document[:200], metadata["source"], similarity)
