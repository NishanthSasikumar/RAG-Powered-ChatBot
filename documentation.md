Project Overview
This project is a RAG (Retrieval-Augmented Generation) Powered Website Chatbot built as part of a hackathon.
The goal is to create a chatbot that can answer user questions based on custom website/content data, instead of relying only on a generic LLM.

The system uses:

    Text data → chunking
    Chunk embeddings
    Vector storage using ChromaDB
    Retrieval of relevant chunks
    Prompt grounding + LLM-based answer generation

Project Structure Setup
Created a clean folder structure:
    Ensured all scripts run from a consistent root directory to avoid path issues.

Text Data Loading:
    Stored raw text data (example: admission-related information) inside the Data folder.Implemented file reading logic with
proper encoding handling.Fixed FileNotFoundError issues by correcting relative paths.

Text Chunking:
Implemented a chunking mechanism:
        Large text → split into smaller overlapping chunks.Improves semantic retrieval accuracyVerified chunk output by printing
sample chunks during execution.

Embedding Generation
Created Embedding.py:

    Takes chunks as input Generates vector embeddings using an embedding model.Ensured chunck count is equal to the embedding 
count

ChromaDB Setup
    Installed and configured ChromaDB Created a collection.

Vector Storage Implementation

Implemented vector_store.py.stored douments to text chunks and chunks to vectorsand stored the vector.


Confirmed vectors persist inside chroma_db/ directory.

Understanding Vector DB
Learned that:

    Vector DBs do not show tables like SQL
    Data is stored in binary/optimized formats
    Verification is done via querying, not visual inspection.

Vector Query Testing
    After storing all text chunks as vectors in ChromaDB, vector query testing was performed to verify that the retrieval process
was working as expected. A sample user question was converted into an embedding and used to query the vector database

Prompt Construction

    Once the relevant chunks were retrieved from the vector database, the next step was prompt construction for the language
model.Instead of sending only the user’s question to the LLM, the retrieved chunks were added as contextual information in the prompt.This grounded the model’s response in the actual data rather than allowing it to generate answers purely from general knowledge.