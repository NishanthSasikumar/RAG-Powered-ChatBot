RAG-Powered College Admission Chatbot

Overview
This project is a RAG (Retrieval-Augmented Generation) based chatbot built for a college website to handle admission-related queries.  
Instead of generating answers randomly, the chatbot responds only using official admission documents, ensuring accuracy and reliability.

The main goal of this project is not just to build a chatbot, but to understand how RAG works internally — including document handling, embeddings, vector search, and grounded response generation.

Problem Statement
College admission offices receive the same questions repeatedly:
-> What documents are required?
-> Who is eligible?
-> What are the important dates?
-> How does the admission process work?

Most college websites list this information, but users struggle to find it quickly.  
This chatbot solves that problem by allowing users to ask questions in natural language and get instant, document-based answers.

Solution Approach
The chatbot follows a Retrieval-Augmented Generation (RAG) approach:

1.college documents are collected and stored
2.Documents are split into smaller chunks
3.Each chunk is converted into embeddings (numerical vectors)
4.User questions are also converted into embeddings
5.The system retrieves the most relevant document chunks
6.The LLM generates an answer strictly based on retrieved content

This ensures:
    -> No hallucination
    -> No fake answers
    -> Fully grounded responses

