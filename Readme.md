# P5: Private RAG System (Privacy-First Document Intelligence)

A production-grade, enterprise-ready **Retrieval-Augmented Generation (RAG)** pipeline designed for secure, privacy-first internal knowledge base queries. This project integrates an open-source local embedding workflow via **Ollama (`nomic-embed-text`)** and orchestrates external high-speed similarity retrieval using **Pinecone Vector Database**, final token formulation is managed via local execution of **LLaMA 3.2**.

## 🚀 Key Architectural Breakthroughs
- **Dynamic Text Decomposition:** Employs advanced `RecursiveCharacterTextSplitter` with specialized paragraph/separator configurations to maximize contextual semantic chunking integrity.
- **Externalized Vector Indices:** Integrates high-speed cloud similarity index tracking with deterministic scale batches (`upsert` via 50 item groupings) ensuring massive document horizontal scalability.
- **Strict Context Boundary:** Implements contextual injection barriers preventing LLM alignment hallucination outside the user-supplied infrastructure bounds.
- **Dynamic Ingestion UI:** Features a dynamic side-loading binary vector processor pipeline constructed using Streamlit UI components.

## 🛠️ Tech Stack
- **Orchestration & LLM Engine:** Ollama (LLaMA 3.2 1B & Nomic Embed Text)
- **Vector Storage:** Pinecone Database Client
- **Text Processing:** LangChain Text Splitters & PyPDF Data Extractors
- **Front-End Architecture:** Streamlit

## 🏃 Setup & Execution
1. Populated your `.env` structure:
   ```env
   PINECONE_API_KEY=your_secured_cloud_api_key