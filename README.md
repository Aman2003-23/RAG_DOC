# RAG_DOC

# RAG Document Q&A

A simple, clean web application for **Retrieval-Augmented Generation (RAG)** on documents. Users can upload PDFs and ask questions about the content. The system uses a FastAPI backend integrated with a language model for document-based Q&A, with a React frontend for a smooth user experience.

---

## Project Structure
rag-doc-qa/
├── backend/ # FastAPI backend,langchain,Hugging Face (EMBEDDING MODEL -"sentence-transformers/all-MiniLM-L6-v2" , llm-model - " google/flan-t5-base"
├── frontend/ # React frontend with Tailwind CSS
├── .vscode/ # VSCode settings (optional)
└── README.md # Project documentation

**Note:** The frontend and backend run separately on different ports.  

---

## Branch Information

The codebase is maintained in the **`master`** branch.

---

## Features

- Upload PDF documents for processing
- Ask questions about uploaded documents
- View complete answers along with sources
- Simple, clean, and responsive UI
- Separation of frontend and backend for easy deployment

---
-<img width="1907" height="1007" alt="Screenshot 2025-11-06 130253" src="https://github.com/user-attachments/assets/19f6fc45-40c0-4856-b65f-3b96f309d210" />

## Technologies Used

**Backend:**

- Python 3.11
- FastAPI
- LangChain
-HuggingFace Hub
- PyPDFLoader / TextLoader
- RecursiveCharacterTextSplitter
- Chroma / Vector DB
- LangChain Community tools

**Frontend:**

- React 18
- Tailwind CSS
- Fetch API for backend communication

---




