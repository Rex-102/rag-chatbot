import faiss
from sentence_transformers import SentenceTransformer
from index import indexing
import numpy as np
index, chunks = indexing()
Model = SentenceTransformer("all-MiniLM-L6-v2")


def searching(query, k=5):
    searched = []
    query_embedding = Model.encode_query([query])
    query_embedding = np.float32(query_embedding)
    faiss.normalize_L2(query_embedding)
    scores, positions = index.search(query_embedding, k)
    for score, position in zip(scores[0], positions[0]):
        searched.append(
            {"source": chunks[position]["source"], "score": score, "text": chunks[position]["text"]})
    return searched


if __name__ == "__main__":
    questions = ["What rank does LoRA use?",
                 "How does BERT pretrain?", "nearest neighbor similarity search on GPUs"]
    for question in questions:
        searched = searching(query=question)
        for search in searched:
            print(search["source"], float(
                search["score"]), search["text"][:200])
