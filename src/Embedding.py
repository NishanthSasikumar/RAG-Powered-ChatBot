from sentence_transformers import SentenceTransformer
from Chunking import get_chunks
model = SentenceTransformer("all-MiniLM-L6-v2")
def get_embeddings():
    chk = get_chunks()
    embed = model.encode(chunks)
    return chk, embed
if __name__ == "__main__":
    chunks, embeddings = get_embeddings()
