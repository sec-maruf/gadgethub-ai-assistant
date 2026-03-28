# app.py
"""
GadgetHub AI Support - Capstone Project v4
Main Streamlit Application

Features:
- Modular backend architecture
- RAG with expanded product catalog
- Real-time sentiment analysis + auto ticket creation
- Persistent Redis storage for orders and tickets
- Chat memory via Redis
"""

import streamlit as st
from uuid import uuid4
from gtts import gTTS
from io import BytesIO

# Backend imports
from backend.config import GROQ_API_KEY, REDIS_URL
from backend.rag import get_retriever
from backend.llm import get_chain_with_history
from backend.sentiment import analyze_sentiment
from backend.orders import get_orders
from backend.tickets import create_ticket, get_tickets
from utils.helpers import extract_order_id

st.set_page_config(
    page_title="GadgetHub AI Assistant",
    page_icon="📱",
    layout="centered"
)

st.title("📱 GadgetHub AI Assistant")
st.caption("Your personal AI support • Instant answers • 24/7 help")

# ====================== SESSION MANAGEMENT ======================
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid4())

session_id = st.text_input("Your Customer ID", value=st.session_state.session_id)

# ====================== SIDEBAR ======================
with st.sidebar:
    st.header("📦 My Orders")
    orders = get_orders(session_id)
    for oid, info in orders.items():
        st.write(f"**#{oid}** — {info['status']} (ETA: {info['eta']})")
    
    st.divider()
    st.subheader("🎟️ My Tickets")
    tickets = get_tickets(session_id)
    
    if tickets:
        for tid, ticket in tickets.items():
            st.write(f"**{tid}** — {ticket.get('status', 'Unknown')}")
            st.caption(ticket.get('summary', 'No summary'))
    else:
        st.info("No active tickets")

# ====================== CHAT INTERFACE ======================
if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if user_input := st.chat_input("Ask anything..."):
    # Save user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    sentiment = analyze_sentiment(user_input)
    
    with st.chat_message("assistant"):
        if sentiment == "negative":
            # Auto-create support ticket on negative sentiment
            ticket_id = create_ticket(session_id, user_input)
            reply = f"😠 Ticket #{ticket_id} created! Human agent will contact you soon."
            st.error(reply)
            st.rerun()  # Refresh UI to show new ticket in sidebar
        else:
            try:
                # RAG + Order tracking flow
                retriever = get_retriever()
                context_docs = retriever.invoke(user_input)
                context = "\n\n".join([doc.page_content for doc in context_docs])
                
                order_id = extract_order_id(user_input)
                if order_id:
                    order_info = get_orders(session_id).get(order_id.replace("#", ""), {})
                    reply = f"✅ Order {order_id}: {order_info.get('status', 'Not found')}"
                else:
                    chain = get_chain_with_history(session_id)
                    response = chain.invoke(
                        {"input": user_input, "context": context},
                        config={"configurable": {"session_id": session_id}}
                    )
                    reply = response.content
            except Exception as e:
                reply = "Sorry, I'm having trouble connecting right now. Please try again."
                st.error("⚠️ System temporarily unavailable.")
            
            st.markdown(reply)
    
    # Save assistant response
    st.session_state.messages.append({"role": "assistant", "content": reply})

# Footer
st.caption("© GadgetHub • AI Assistant • Always here to help with your gadgets")