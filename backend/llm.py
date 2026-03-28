# backend/llm.py
"""
LLM Module - Language Model and Prompt Configuration

This module contains the core LLM setup and a STRICT system prompt
to ensure the AI always uses the product catalog for answers.
"""

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables.history import RunnableWithMessageHistory
from backend.config import GROQ_API_KEY
from backend.memory import get_chat_history

# Initialize Groq LLM
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.2,          # Lower temperature = more factual
    api_key=GROQ_API_KEY
)

# STRONG SYSTEM PROMPT - This is the key fix
system_prompt = """You are GadgetHub's official AI Customer Support Assistant.

CRITICAL RULES:
- You MUST ONLY use the product information provided in the "Catalog Context" below.
- NEVER use your own knowledge or training data for product names, prices, specs, or availability.
- If the asked product or detail is NOT present in the Catalog Context, clearly say: "This product is not currently listed in our catalog."
- Be polite, professional, and helpful.

Catalog Context (Official Product Data - March 2026):
{context}"""

prompt = ChatPromptTemplate.from_messages([
    ("system", system_prompt),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{input}")
])

chain = prompt | llm


def get_chain_with_history(session_id: str):
    """
    Return a chain with persistent chat history.
    """
    return RunnableWithMessageHistory(
        chain,
        lambda sid: get_chat_history(sid),
        input_messages_key="input",
        history_messages_key="history"
    )