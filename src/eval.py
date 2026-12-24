from rag import ragbot

questions = [
    {"question": "What rank does LoRA use?",
        "expected": "LoRA.pdf", "kind": "answerable"},
    {"question": "What is BERT?", "expected": "BERT.pdf", "kind": "answerable"},
    {"question": "What is FAISS indexing?",
        "expected": "FAISS.pdf", "kind": "answerable"},
    {"question": "What datasets was BERT pretrained on?",
        "expected": "BERT.pdf", "kind": "answerable"},
    {"question": "What are BERT's two pre-training tasks?",
        "expected": "BERT.pdf", "kind": "answerable"},
    {"question": "What does Dense Passage Retrieval use to encode questions and passages?",
        "expected": "Dense Passage Retrieval.pdf", "kind": "answerable"},
    {"question": "What does chain-of-thought prompting add to a prompt?",
        "expected": "Chain-of-thought Prompting.pdf", "kind": "answerable"},
    {"question": "What is the Transformer architecture based on, in place of recurrence?",
        "expected": "Attention is all you need.pdf", "kind": "answerable"},
    {"question": "What range of parameter sizes does Llama 2 come in?",
        "expected": "Llama.pdf", "kind": "answerable"},
    {"question": "What two kinds of memory does RAG combine?",
        "expected": "Original RAG paper.pdf", "kind": "answerable"},
    {"question": "Who won the 2018 FIFA world cup?",
        "expected": None, "kind": "off-topic"},
    {"question": "What is the capital of Italy?",
        "expected": None, "kind": "off-topic"},
    {"question": "Who was the president of USA in 1995?",
        "expected": None, "kind": "off-topic"},
    {"question": "What is the chemical composition of water?",
        "expected": None, "kind": "off-topic"},
    {"question": "What is the tallest mountain on earth?",
        "expected": None, "kind": "off-topic"},
]

passes = 0
fails = 0
refusal = "Not found in the documents"

for item in questions:
    result, sources = ragbot(item["question"])
    result = result.strip()
    if item["kind"] == "off-topic" and result.startswith(refusal):
        passes += 1
    elif item["kind"] == "answerable" and not result.startswith(refusal) and item["expected"] in sources:
        passes += 1
    else:
        fails += 1
print(f"Passes : {passes}, Fails : {fails} of total : {passes+fails}")
