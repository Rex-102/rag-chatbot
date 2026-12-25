from rag import ragbot
from search import searching


questions = [
    # ==========================================
    # ORIGINAL QUESTIONS — 10 ANSWERABLE
    # ==========================================

    {
        "question": "What rank does LoRA use?",
        "expected": "LoRA.pdf",
        "kind": "answerable"
    },
    {
        "question": "What is BERT?",
        "expected": "BERT.pdf",
        "kind": "answerable"
    },
    {
        "question": "What is FAISS indexing?",
        "expected": "FAISS.pdf",
        "kind": "answerable"
    },
    {
        "question": "What datasets was BERT pretrained on?",
        "expected": "BERT.pdf",
        "kind": "answerable"
    },
    {
        "question": "What are BERT's two pre-training tasks?",
        "expected": "BERT.pdf",
        "kind": "answerable"
    },
    {
        "question": "What does Dense Passage Retrieval use to encode questions and passages?",
        "expected": "Dense Passage Retrieval.pdf",
        "kind": "answerable"
    },
    {
        "question": "What does chain-of-thought prompting add to a prompt?",
        "expected": "Chain-of-thought Prompting.pdf",
        "kind": "answerable"
    },
    {
        "question": "What is the Transformer architecture based on, in place of recurrence?",
        "expected": "Attention is all you need.pdf",
        "kind": "answerable"
    },
    {
        "question": "What range of parameter sizes does Llama 2 come in?",
        "expected": "Llama.pdf",
        "kind": "answerable"
    },
    {
        "question": "What two kinds of memory does RAG combine?",
        "expected": "Original RAG paper.pdf",
        "kind": "answerable"
    },

    # ==========================================
    # ORIGINAL QUESTIONS — 5 OFF-TOPIC
    # ==========================================

    {
        "question": "Who won the 2018 FIFA world cup?",
        "expected": None,
        "kind": "off-topic"
    },
    {
        "question": "What is the capital of Italy?",
        "expected": None,
        "kind": "off-topic"
    },
    {
        "question": "Who was the president of USA in 1995?",
        "expected": None,
        "kind": "off-topic"
    },
    {
        "question": "What is the chemical composition of water?",
        "expected": None,
        "kind": "off-topic"
    },
    {
        "question": "What is the tallest mountain on earth?",
        "expected": None,
        "kind": "off-topic"
    },

    # ==========================================
    # ATTENTION IS ALL YOU NEED — 3 QUESTIONS
    # ==========================================

    {
        "question": "What scaling factor is used in scaled dot-product attention?",
        "expected": "Attention is all you need.pdf",
        "kind": "answerable"
    },
    {
        "question": "How many parallel attention heads does the original Transformer base model use?",
        "expected": "Attention is all you need.pdf",
        "kind": "answerable"
    },
    {
        "question": "How many layers are used in both the encoder and decoder of the original Transformer base model?",
        "expected": "Attention is all you need.pdf",
        "kind": "answerable"
    },

    # ==========================================
    # BERT — 3 QUESTIONS
    # ==========================================

    {
        "question": "What percentage of input tokens does BERT select for possible masking during masked language model pre-training?",
        "expected": "BERT.pdf",
        "kind": "answerable"
    },
    {
        "question": "During BERT's masked language modeling, how are the selected tokens divided between MASK replacement, random replacement, and being left unchanged?",
        "expected": "BERT.pdf",
        "kind": "answerable"
    },
    {
        "question": "Why does BERT use bidirectional representations instead of conditioning on only the left or right context?",
        "expected": "BERT.pdf",
        "kind": "answerable"
    },

    # ==========================================
    # CHAIN-OF-THOUGHT PROMPTING — 3 QUESTIONS
    # ==========================================

    {
        "question": "Which three categories of reasoning tasks were used to evaluate chain-of-thought prompting?",
        "expected": "Chain-of-thought Prompting.pdf",
        "kind": "answerable"
    },
    {
        "question": "What model size and number of chain-of-thought exemplars achieved state-of-the-art results on GSM8K in the paper?",
        "expected": "Chain-of-thought Prompting.pdf",
        "kind": "answerable"
    },
    {
        "question": "How many large language models were evaluated in the chain-of-thought prompting experiments?",
        "expected": "Chain-of-thought Prompting.pdf",
        "kind": "answerable"
    },

    # ==========================================
    # DENSE PASSAGE RETRIEVAL — 3 QUESTIONS
    # ==========================================

    {
        "question": "What two separate encoders are used in the Dense Passage Retrieval framework?",
        "expected": "Dense Passage Retrieval.pdf",
        "kind": "answerable"
    },
    {
        "question": "How does the DPR framework calculate the relevance score between a question representation and a passage representation?",
        "expected": "Dense Passage Retrieval.pdf",
        "kind": "answerable"
    },
    {
        "question": "What training strategy allows DPR to use other passages in the same batch as negative examples?",
        "expected": "Dense Passage Retrieval.pdf",
        "kind": "answerable"
    },

    # ==========================================
    # FAISS — 3 QUESTIONS
    # ==========================================

    {
        "question": "What operation was identified as a major bottleneck in GPU-based similarity search?",
        "expected": "FAISS.pdf",
        "kind": "answerable"
    },
    {
        "question": "What is WarpSelect, and how does it improve GPU-based k-selection?",
        "expected": "FAISS.pdf",
        "kind": "answerable"
    },
    {
        "question": "How does product quantization help with similarity search over large vector collections?",
        "expected": "FAISS.pdf",
        "kind": "answerable"
    },

    # ==========================================
    # LLAMA 2 — 3 QUESTIONS
    # ==========================================

    {
        "question": "How many tokens was the Llama 2 family pretrained on?",
        "expected": "Llama.pdf",
        "kind": "answerable"
    },
    {
        "question": "What is the context length of the Llama 2 models compared with the original Llama models?",
        "expected": "Llama.pdf",
        "kind": "answerable"
    },
    {
        "question": "Which Llama 2 model uses grouped-query attention to improve inference scalability?",
        "expected": "Llama.pdf",
        "kind": "answerable"
    },

    # ==========================================
    # LoRA — 3 QUESTIONS
    # ==========================================

    {
        "question": "In LoRA, what happens to the pretrained model weights during adaptation?",
        "expected": "LoRA.pdf",
        "kind": "answerable"
    },
    {
        "question": "How are the weight updates represented in LoRA?",
        "expected": "LoRA.pdf",
        "kind": "answerable"
    },
    {
        "question": "According to the paper, does LoRA introduce additional inference latency compared with the original model?",
        "expected": "LoRA.pdf",
        "kind": "answerable"
    },

    # ==========================================
    # ORIGINAL RAG PAPER — 3 QUESTIONS
    # ==========================================

    {
        "question": "What type of model serves as the parametric memory in the original RAG architecture?",
        "expected": "Original RAG paper.pdf",
        "kind": "answerable"
    },
    {
        "question": "How is the non-parametric memory represented and accessed in the original RAG architecture?",
        "expected": "Original RAG paper.pdf",
        "kind": "answerable"
    },
    {
        "question": "What is the main difference between RAG-Sequence and RAG-Token?",
        "expected": "Original RAG paper.pdf",
        "kind": "answerable"
    },

    # ==========================================
    # QLoRA — 3 QUESTIONS
    # ==========================================

    {
        "question": "What does NF4 stand for in the QLoRA method?",
        "expected": "QLoRA.pdf",
        "kind": "answerable"
    },
    {
        "question": "What is the purpose of double quantization in QLoRA?",
        "expected": "QLoRA.pdf",
        "kind": "answerable"
    },
    {
        "question": "How do paged optimizers help reduce memory-related problems during QLoRA fine-tuning?",
        "expected": "QLoRA.pdf",
        "kind": "answerable"
    },

    # ==========================================
    # SENTENCE-BERT — 3 QUESTIONS
    # ==========================================

    {
        "question": "What neural network structures does Sentence-BERT use to generate sentence embeddings?",
        "expected": "Sentence BERT.pdf",
        "kind": "answerable"
    },
    {
        "question": "What similarity measure can be used to compare Sentence-BERT embeddings?",
        "expected": "Sentence BERT.pdf",
        "kind": "answerable"
    },
    {
        "question": "Which types of tasks become more practical through the independent sentence embeddings produced by Sentence-BERT?",
        "expected": "Sentence BERT.pdf",
        "kind": "answerable"
    }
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
answerable_percentage = (answerable_passes/total_answerable)*100
total_off_topic = off_topic_fails + off_topic_passes
off_topic_percentage = (off_topic_passes/total_off_topic)*100
total_top_1 = top_1_fails + top_1
top_1_percentage = (top_1/total_top_1)*100
print(f"Answerable passes : {answerable_passes}/{total_answerable}, answerable Fails : {answerable_fails}/{total_answerable} of total answerable: {total_answerable} with answerable passing percentage : {answerable_percentage}%\n Top source match is {top_1} and fails is {top_1_fails} with top 1 passing percentage : {top_1_percentage}% \nOff topic passes : {off_topic_passes}, off topic fails : {off_topic_fails} of total off topic : {total_off_topic} with off topic passing percentage : {off_topic_percentage}%")
