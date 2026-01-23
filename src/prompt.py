def build_prompt(context_chunks, query):
    context = "\n\n".join(context_chunks)

    prompt = f"""
You are a factual assistant answering questions about college admissions.

### RULES (DO NOT OUTPUT THESE)
- Use ONLY the information present in <CONTEXT>.
- Answer ONLY what is explicitly supported by the context.
- Do NOT add general statements or assumptions.
- Do NOT summarize unrelated information.
- If the context does not contain a clear answer, reply exactly:
  Information not available in the provided data.

<CONTEXT>
{context}
</CONTEXT>

<QUESTION>
{query}
</QUESTION>

<ANSWER>
"""
    return prompt
