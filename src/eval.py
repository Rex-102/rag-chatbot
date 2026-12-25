from rag import ragbot
from search import searching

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

answerable_passes = 0
answerable_fails = 0
off_topic_passes = 0
off_topic_fails = 0
top_1 = 0
top_1_fails = 0
refusal = "Not found in the documents"

for item in questions:
    result, sources = ragbot(item["question"])
    result = result.strip()
    if item["kind"] == "off-topic" and result.startswith(refusal):
        print(f"{item["question"]} passed")
        off_topic_passes += 1
    elif item["kind"] == "answerable":
        results = searching(item["question"], k=5)
        source = [s for s in [r["source"] for r in results]]
        if item["expected"] == source[0]:
            top_1 += 1
            print(f"{item["question"]}'s source matches top result")
        else:
            top_1_fails += 1
            print(f"{item["question"]}'s source does not match top result")
        if not result.startswith(refusal):
            if item["expected"] in source:
                print(f"{item["question"]} passed as source match")
                answerable_passes += 1
            else:
                print(f"{item["question"]} failed due to source criteria")
                answerable_fails += 1
        elif result.startswith(refusal):
            print(
                f"{item["question"]} failed due to answerable kind but refused by model")
            answerable_fails += 1
    else:
        print(f"{item["question"]} failed due to off-topic answered")
        off_topic_fails += 1
total_answerable = answerable_fails + answerable_passes
total_off_topic = off_topic_fails + off_topic_passes
total_top_1 = top_1_fails + top_1
print(f"Answerable passes : {answerable_passes}/{total_answerable}, answerable Fails : {answerable_fails}/{total_answerable} of total answerable: {total_answerable}\n Top source match is {top_1} and fails is {top_1_fails} \nOff topic passes : {off_topic_passes}, off topic fails : {off_topic_fails} of total off topic : {total_off_topic}")
