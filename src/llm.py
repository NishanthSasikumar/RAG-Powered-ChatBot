from transformers import pipeline

llm = pipeline(
    "text2text-generation",
    model="google/flan-t5-small",
    device=-1
)

def generate_answer(prompt):
    res = llm(
        prompt,
        max_new_tokens=128,
        truncation=True,
        repetition_penalty=1.8,
        no_repeat_ngram_size=3
    )
    return res[0]["generated_text"]

