# 📱 GadgetHub AI Assistant
 
**Your Personal AI Customer Support Chatbot**
 
A smart, context-aware, and production-ready AI assistant that helps GadgetHub customers with product information, order tracking, returns, and technical support — instantly and intelligently.
 
![Live Demo](https://img.shields.io/badge/Live_Demo-Click_Here-brightgreen?style=flat&logo=streamlit)
 
**Live Application:** [https://gadgetapp-ai-assistant-qbxauf6ywaeq6kqfv3z2a3.streamlit.app/](https://gadgetapp-ai-assistant-qbxauf6ywaeq6kqfv3z2a3.streamlit.app/)
 
---
 
## ✨ Key Features
 
- **Accurate Product Information** – Powered by RAG (Retrieval-Augmented Generation) from the official catalog
- **Order Tracking** – Real-time status of orders (#ORD-456, etc.)
- **Long-term Memory** – Remembers full conversation history using Redis
- **Smart Sentiment Detection** – Automatically detects frustration and creates support tickets
- **Support Ticket System** – Instant ticket generation with escalation to human agents
- **Text-to-Speech** – Listen to AI responses with one click
- **Clean & Modern UI** – Professional sidebar showing "My Orders" and "My Tickets"
 
---
 
## 🛠️ Tech Stack
 
| Layer          | Technology                          |
|----------------|-------------------------------------|
| Frontend       | Streamlit                           |
| Backend        | Python (Modular Architecture)       |
| LLM            | Groq + Llama-3.3-70B                |
| RAG            | FAISS + Hugging Face Embeddings     |
| Vector Store   | FAISS                               |
| Persistence    | Redis (Chat, Orders & Tickets)      |
| Deployment     | Streamlit Community Cloud           |
 
---
 
## 🚀 Quick Setup (Local Development)
 
### 1. Clone the Repository
```bash
git clone https://github.com/sec-maruf/gadgethub-ai-assistant.git
cd gadgethub-ai-assistant
```
 
### 2. Create Virtual Environment
```bash
python -m venv aiChatbot
 
# Windows
aiChatbot\Scripts\activate
 
# macOS / Linux
source aiChatbot/bin/activate
```
 
### 3. Install Dependencies
```bash
pip install -r requirements.txt
```
 
### 4. Configure Environment Variables
Create a `.env` file in the root directory:
```env
GROQ_API_KEY=your_groq_api_key_here
REDIS_URL=your_redis_url_here
```
 
### 5. Add Product Catalog
Place `gadgethub_catalog.pdf` inside the `data/` folder.
 
### 6. Run the Application
```bash
streamlit run app.py
```
 
---
 
## 📖 How to Use
 
1. Open the app at [http://localhost:8501](http://localhost:8501)
2. Enter your Customer ID (or use the generated one)
3. Start chatting naturally:
   - Ask about products
   - Track your orders
   - Express frustration (the AI will auto-create a ticket)
4. Check the left sidebar for **My Orders** and **My Tickets**
 
---
 
## 📂 Project Structure
 
```
gadgethub-ai-assistant/
├── app.py                    # Main Streamlit application
├── backend/
│   ├── config.py
│   ├── llm.py
│   ├── rag.py
│   ├── sentiment.py
│   ├── orders.py
│   ├── tickets.py
│   └── memory.py
├── data/
│   └── gadgethub_catalog.pdf
├── requirements.txt
├── .env.example
└── .gitignore
```
 
---
 
## 🌐 Live Deployment
 
**Live URL:** [https://gadgetapp-ai-assistant-qbxauf6ywaeq6kqfv3z2a3.streamlit.app/](https://gadgetapp-ai-assistant-qbxauf6ywaeq6kqfv3z2a3.streamlit.app/)
 
---
 
## 📝 About This Project
 
This AI chatbot was developed as part of the **AI Capstone Project**. It demonstrates real-world application of modern AI technologies including RAG, persistent memory, sentiment analysis, and modular system design.
 
---
 
Made with ❤️ for better customer experiences
 
© 2026 GadgetHub AI Assistant
