Document AI – Retrieval-Augmented Generation (RAG) Application

An AI-powered document question-answering application that allows users to upload PDF documents and ask natural-language questions. 
The application uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from uploaded documents and generate context-aware answers using Large Language Models (LLMs).

Features

PDF Upload           : Upload PDF documents through a React interface.
Document Processing  : Extract text from PDFs using PyPDF.
Text Chunking        : Split extracted text into smaller chunks using LangChain.
Text Embeddings      : Generate vector embeddings using Hugging Face Sentence Transformers.
Vector Storage       : Store and retrieve document embeddings using ChromaDB.
Semantic Search      : Retrieve relevant document chunks based on user questions.
LLM Integration      : Generate contextual answers using Groq-hosted LLMs.
Source References    : Display source document names and page numbers.
REST API             : Backend APIs developed using FastAPI.
Interactive Chat     : Ask questions about uploaded documents through a React frontend.

Technology Stack

Category                                              Technologies

Frontend                                              React, JavaScript, HTML, CSS
Backend                                               Python, FastAPI
LLM Framework                                         LangChain
LLM Provider                                          Groq
Language Model                                        openai/gpt-oss-120b
Embedding Model                                       sentence-transformers/all-MiniLM-L6-v2
Vector Database                                       ChromaDB
PDF Processing                                        PyPDF
API Documentation                                     Swagger UI

