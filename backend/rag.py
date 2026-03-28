# backend/rag.py
"""
RAG Module - Retrieval Augmented Generation

Loads the product catalog PDF and creates a vector store for semantic search.
Uses FAISS for fast local retrieval and caching for performance.
"""

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
import streamlit as st


@st.cache_resource(show_spinner="Loading expanded product catalog...")
def get_retriever():
    """
    Load and process the GadgetHub product catalog PDF into a retriever.
    
    Uses caching so the PDF is loaded only once per Streamlit session.
    Returns a retriever that can be used for semantic search in RAG.
    """
    try:
        loader = PyPDFLoader("data/gadgethub_catalog.pdf")
        docs = loader.load()
        
        # Split document into manageable chunks for better retrieval
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=800,
            chunk_overlap=100
        )
        splits = splitter.split_documents(docs)
        
        # Use sentence-transformers for high-quality embeddings
        embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )
        
        vectorstore = FAISS.from_documents(splits, embeddings)
        return vectorstore.as_retriever(search_kwargs={"k": 4})
        
    except FileNotFoundError:
        st.error("❌ gadgethub_catalog.pdf not found in data/ folder.")
        st.stop()