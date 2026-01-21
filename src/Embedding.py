# Embedding.py
from Chunking import get_chunks
from sentence_transformers import SentenceTransformer

chunks = get_chunks()
# Step 1: Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Step 2: Create embeddings for all chunks
embeddings = model.encode(chunks)
print("Total chunks:", len(chunks))
print("Embedding vector size:", len(embeddings[0]))
print("\nSample chunk:")
print(chunks[0])

print("\nSample embedding (first 10 values):")
print(embeddings[0][:10])
