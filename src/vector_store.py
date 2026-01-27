import chromadb
from chromadb.config import Settings
from Embedding import get_embeddings
from prompt import build_prompt
from llm import generate_answer
from re_ranking import rerank_chunks
    
client = chromadb.Client(
    Settings(
        persist_directory="chroma_db"
    )
)
    
collection = client.get_or_create_collection(
    name="clg_adm"
)

def store_vectors():
    chunks, embeddings = get_embeddings()
    ids = [f"chunk_{i}" for i in range(len(chunks))]

    collection.add(
    documents=chunks,
    embeddings=embeddings,
    ids=ids)

def debug_query(query,k):
    res = collection.query(
    query_texts=[query],
    n_results=k
    )
    return res

ANSWERABILITY_THRESHOLD = 0.87
def is_answerable(retrieval_result):
    dis = retrieval_result["distances"][0]
    if not dis:
        return False
    best_distance = min(dis)
    return best_distance < ANSWERABILITY_THRESHOLD

def answer_question(query):
    res = debug_query(query,k=6)
    if not is_answerable(res):
        return "Sorry, the information is not available in the provided data."
    context_chunks = res["documents"][0]
    final_context = rerank_chunks(query, context_chunks, 3)
    prompt = build_prompt(final_context, query)
    answer = generate_answer(prompt)
    return answer
