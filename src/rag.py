from search import searching
from ollama import chat


def ragbot(question):
    searched = searching(question, k=5)
    precontext = []
    for i, search in enumerate(searched, start=1):
        precontext.append(f"[{i}] ({search["source"]}) {search["text"]}")
    context = "\n\n".join(precontext)
    prompt = f"Instructions (STRICTLY FOLLOW THESE): 1. Answer only in 3 sentences using only the context below. 2.Cite sources like [1] 3.Never NEVER use knowledge from outside the context, if the context doesn't answer the question, reply with exactly: Not found in the documents 4.Use the context below strictly and do not reproduce tables or numbers unless they appear in a sentence. \n Context : {context} \n Question : {question}"
    response = chat(model="llama3.2:3b",
                    messages=[{"role": "user", "content": prompt, }],
                    options={"temperature": 0})
    result = response['message']['content']
    source = set(search["source"] for search in searched)
    result = result.strip()
    if result.startswith("Not found in the documents"):
        source = set("")
    return result, source


if __name__ == "__main__":
    questions = ["What rank does LoRA use?", "How does BERT pretrain?",
                 "What is FAISS index?", "Who won the 2018 World Cup?",
                 "What is the capital of italy", "What is the molecular mass of hydrogen",
                 "What is a SMBH and how is it formed?", "Who was the president of USA during WW2"]
    for question in questions:
        result, source = ragbot(question)
        print(result, source)
