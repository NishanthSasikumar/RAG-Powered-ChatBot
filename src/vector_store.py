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

def debug_retrieval(query, k=5):
    res = collection.query(
        query_texts=[query],
        n_results=k
    )

    docs = res["documents"][0]
    dis = res["distances"][0]

    print("\nQUERY:", query)
    for i, (d, doc) in enumerate(zip(dis, docs)):
        print(f"Rank {i+1} | Distance: {d:.4f} | Preview: {doc[:60]}")

    return dis



if __name__ == "__main__":
    store_vectors()
    while(True):
        qry = input("Ask your question: ")
        if qry.lower() == "exit":
            break
        res = debug_query(qry,k=6)
        if not is_answerable(res):
            print("\nAnswer:\n")
            print(debug_retrieval(qry))
            print("Sorry, the information is not available in the provided data.")
        else:
            print(debug_retrieval(qry))
            context_chunks = res["documents"][0]
            final_context = rerank_chunks(qry,context_chunks,3)
            prompt = build_prompt(final_context, qry)
            print(prompt)
            answer = generate_answer(prompt)
            print("\nAnswer:\n")
            print(answer)
