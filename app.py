import streamlit as st
import ollama
from pinecone import Pinecone
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pypdf import PdfReader
import os
from dotenv import load_dotenv

# Page config
st.set_page_config(page_title="Private RAG System", page_icon="📚", layout="wide")

# Load environment variables
load_dotenv()
PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
INDEX_NAME = "buildingrag"
EMBED_MODEL = "nomic-embed-text"

# Initialize Pinecone
if PINECONE_API_KEY:
    pc = Pinecone(api_key=PINECONE_API_KEY)
    index = pc.Index(INDEX_NAME)
else:
    st.error("❌ PINECONE_API_KEY not found in .env file!")

# Initialize session state for chat history
if "rag_messages" not in st.session_state:
    st.session_state.rag_messages = []

st.title("📚 Private RAG System")
st.caption("Secure Local Document Q&A using LLaMA 3.2, Nomic Embeddings & Pinecone Vector Store")
st.markdown("---")

# Sidebar for Document Ingestion
st.sidebar.title("📦 Document Ingestion Layer")
uploaded_file = st.sidebar.file_uploader("Upload a PDF document to Vector DB", type=["pdf"])

if uploaded_file is not None:
    if st.sidebar.button("🚀 Process & Ingest Document", use_container_width=True):
        with st.sidebar.status("Processing PDF...", expanded=True) as status:
            # 1. Extract Text
            status.update(label="Extracting text from PDF...")
            pdf = PdfReader(uploaded_file)
            text = ""
            for page in pdf.pages:
                text_content = page.extract_text()
                if text_content:
                    text += text_content + "\n"
            
            # 2. Chunk Text
            status.update(label="Splitting text into optimal chunks...")
            splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=200)
            chunks = splitter.split_text(text)
            
            # 3. Generate & Upload Embeddings
            status.update(label=f"Generating embeddings & uploading {len(chunks)} chunks to Pinecone...")
            vectors = []
            for i, chunk in enumerate(chunks):
                response = ollama.embed(model=EMBED_MODEL, input=chunk)
                vectors.append({
                    "id": f"chunk_{i}",
                    "values": response['embeddings'][0],
                    "metadata": {"text": chunk}
                })
            
            # Upsert in batches
            batch_size = 50
            for i in range(0, len(vectors), batch_size):
                index.upsert(vectors=vectors[i:i+batch_size])
            
            status.update(label="✅ Ingestion Complete! Data Vectorized.", state="complete")
            st.sidebar.success("Document successfully stored in Pinecone!")

# Main Chat Interface
for message in st.session_state.rag_messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if user_query := st.chat_input("Ask a question based on your uploaded enterprise documents..."):
    with st.chat_message("user"):
        st.markdown(user_query)
    st.session_state.rag_messages.append({"role": "user", "content": user_query})

    with st.chat_message("assistant"):
        with st.spinner("Retrieving relevant context & formulating answer..."):
            try:
                # 1. Embed query
                q_embedding = ollama.embed(model=EMBED_MODEL, input=user_query)
                
                # 2. Query Pinecone Vector Store
                results = index.query(
                    vector=q_embedding['embeddings'][0],
                    top_k=3,
                    include_metadata=True
                )
                
                # 3. Formulate Context & Prompt
                context = "\n".join([m['metadata']['text'] for m in results['matches']])
                prompt = f"Context:\n{context}\n\nQuestion: {user_query}\n\nAnswer in clear professional English:"
                
                # 4. LLM Generation
                response = ollama.chat(
                    model="llama3.2:1b",
                    messages=[{"role": "user", "content": prompt}]
                )
                
                answer = response['message']['content']
                st.markdown(answer)
                st.session_state.rag_messages.append({"role": "assistant", "content": answer})
                
            except Exception as e:
                st.error(f"Error during RAG workflow logic: {str(e)}")

# Clear Chat Option
if st.sidebar.button("🗑️ Clear Conversation", use_container_width=True):
    st.session_state.rag_messages = []
    st.rerun()