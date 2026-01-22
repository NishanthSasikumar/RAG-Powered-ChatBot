import chromadb
from chromadb.config import Settings
from Embedding import get_embeddings

client = chromadb.Client(
    Settings(
        direc="chroma_db"
    )
)

collection = client.get_or_create_collection(
    name="clg_adm"
)

def store_vectors():
    chunks, embeddings = get_embeddings()
    ids = [f"chunk_{i}" for i in range(len(chunks))]

    collection.add(
        docs=chunks,
        embed=embeddings,
        ids=ids
    )

def debug_query(query):
    res = collection.query(
        qry_txt=[query],
        n_res=3
    )
    print("\nQuery Results:")
    print(res)

if __name__ == "__main__":
    store_vectors()
    query = input("Ask your question: ")
    debug_query(query) 