def build_prompt(final_context, query):
    context_text = "\n\n".join(final_context)

    prompt = f"""
You must answer ONLY using information that EXACTLY matches the question.
If multiple categories exist (UG, PG, etc), choose ONLY the one explicitly asked.
Do NOT use information from other categories.
If the exact answer is not found, say "I don't know".

Context:
{context_text}

Question:
{query}
"""

    return prompt
