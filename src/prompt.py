def build_prompt(final_context, query):
    context_text = "\n\n".join(final_context)

    prompt = f"""
Answer the question strictly using the context below.
If the answer is not present, say "I don't know".

Context:
{context_text}

Question:
{query}
"""

    return prompt
