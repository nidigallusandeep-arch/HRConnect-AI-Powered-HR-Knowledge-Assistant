<<<<<<< HEAD
# HRConnect – AI-Powered HR Knowledge Assistant

A Streamlit demo RAG chatbot over 17 fictional HR policy documents.
Uses LangChain, Hugging Face (CPU), ChromaDB and Groq.

## Run locally (Mac, Python 3.11 or 3.12 recommended)
1. Extract the ZIP and open Terminal in this project folder.
2. Create a virtual environment: `python3 -m venv .venv`
3. Activate it: `source .venv/bin/activate`
4. Install dependencies: `python -m pip install -r requirements.txt`
5. Copy the example: `cp .env.example .env` and enter your Groq API key in .env.
6. Run: `streamlit run app.py`

The first run downloads the embedding model. Internet access and a working Groq API key are required.

## Streamlit Community Cloud
Push app.py, rag_pipeline.py, requirements.txt, README.md, .gitignore and the hr_policy_documents folder to GitHub. Do not push .env or any actual secret.
Select app.py as the entrypoint. In app secrets, enter:
```toml
GROQ_API_KEY = "your_groq_api_key"
GROQ_MODEL = "openai/gpt-oss-120b"
```
Choose a supported Groq model for your account if the default is unavailable.

## Limitations
Visual chat history is stored per browser session, but each question is retrieved independently. This is basic similarity RAG, not hybrid search or conversational context rewriting. Listed sources are retrieved documents, not independently verified citations. No authentication, real HR transactions or production access controls are implemented. Use only fictional demo data in this public prototype. Python syntax and ZIP contents were checked; the complete live app was not executed with the external model or API key.
=======
# HRConnect-AI-Powered-HR-Knowledge-Assistant
AI-powered employee HR policy assistant using Retrieval-Augmented Generation.
>>>>>>> 44c582f5fa944e0a93f23f5139e2c5c9df44b713
