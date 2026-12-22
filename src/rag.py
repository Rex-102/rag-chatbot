from search import searching
from ollama import chat


def ragbot(question):
    searched = searching(question, k=5)
    precontext = []
    for i, search in enumerate(searched, start=1):
        precontext.append(f"[{i}] ({search["source"]}) {search["text"]}")
    context = "\n\n".join(precontext)
    prompt = f"Instructions : Answer using only the context below. Cite sources like [1] and if the context does not contain any answer reply with 'No Documents found'. \n Context : {context} \n Question : {question}"
    response = chat(model="llama3.2:3b", messages=[{"role": "user",
                                                    "content": prompt, },
                                                   ])
    result = response['message']['content']
    return result, set(search["source"] for search in searched)


if __name__ == "__main__":
    questions = ["What rank does LoRA use?", "How does BERT pretrain?",
                 "What is FAISS index?", "Who won the 2018 World Cup?"]
    for question in questions:
        result, source = ragbot(question)
        print(result, source)
