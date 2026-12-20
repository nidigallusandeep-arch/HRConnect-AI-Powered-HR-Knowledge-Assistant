# HRConnect – AI-Powered HR Knowledge Assistant Using RAG 🚀

An AI-powered conversational HR assistant that helps employees quickly find answers to company HR policies using **Retrieval-Augmented Generation (RAG)**.

## 🚀 Live Demo

🔗 **[Launch HRConnect – Live Streamlit App](https://hrconnect-ai-powered-hr-knowledge-assistant.streamlit.app/)**

Ask questions about employee leave, attendance, payroll, benefits, work-from-home policies, reimbursements, and company regulations.

## 📌 Project Overview

HRConnect is a Generative AI-based application developed using Python, LangChain, and Large Language Models (LLMs).

The application uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from HR policy documents and generate context-aware answers with source references.

The main objective is to reduce repetitive HR queries, minimize manual document searching, and improve employee productivity.

## 🎯 Problem Statement

In many organizations, employees struggle to find information about company policies, leave rules, attendance, salary benefits, and other HR procedures.

Employees frequently contact HR teams for common questions, increasing their workload and delaying responses.

HRConnect addresses this problem by providing an intelligent conversational assistant that retrieves relevant information from HR documents and generates policy-based answers.

## ✨ Key Features

- **AI-Powered HR Chatbot:** Answers employee HR-related questions.
- **Document Retrieval:** Retrieves information from 17 synthetic HR policy documents.
- **Semantic Search:** Finds relevant document chunks based on question meaning.
- **Real-Time Streaming:** Displays AI-generated responses progressively.
- **Conversational Memory:** Supports follow-up questions using recent conversation history.
- **Detailed Responses:** Provides policy rules, eligibility criteria, approval procedures, and exceptions.
- **Source References:** Displays the names of retrieved documents.
- **Hallucination Reduction:** Uses retrieved policy information and abstains when relevant information is unavailable.
- **Interactive UI:** Simple and user-friendly Streamlit interface.
- **Secure API Configuration:** Supports environment variables and Streamlit Secrets.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | User interface |
| LangChain | RAG pipeline development |
| Groq API | LLM integration |
| GPT-OSS 120B | Answer generation |
| Hugging Face | Text embeddings |
| ChromaDB | Vector database |
| LCEL | Chain execution |
| Git & GitHub | Version control |
| Streamlit Cloud | Application deployment |

## 🧠 RAG Architecture

The application follows a Retrieval-Augmented Generation workflow.

```text
HR Policy Documents
        ↓
Document Loading
        ↓
Text Splitting
        ↓
Hugging Face Embeddings
        ↓
ChromaDB Vector Database
        ↓
Employee Question
        ↓
Conversation-Aware Query Rewriting
        ↓
Retriever
        ↓
Prompt Template + LLM
        ↓
Real-Time Response
        +
Source References
```

### How It Works

1. **Document Loading:** Loads the 17 HR policy documents.
2. **Text Splitting:** Divides documents into smaller chunks.
3. **Embeddings:** Converts text chunks into numerical vector representations using Hugging Face.
4. **Vector Storage:** Stores embeddings in ChromaDB.
5. **User Query:** Accepts HR-related questions from employees.
6. **Query Rewriting:** Uses conversation history to understand follow-up questions.
7. **Retrieval:** Retrieves relevant document chunks using semantic search.
8. **Answer Generation:** Sends retrieved context to the LLM through a prompt template.
9. **Response Generation:** Generates a context-based answer with source references.

## 📚 HR Policy Documents

The application uses 17 synthetic HR policy documents covering:

1. Employee Handbook
2. Leave Policy
3. Parental and Caregiving Policy
4. Attendance and Shift Policy
5. Payroll and Compensation
6. Employee Benefits and Insurance
7. Work From Home Policy
8. Travel and Reimbursement
9. Recruitment and Onboarding
10. Performance and Promotion
11. Learning and Development
12. IT Security and Assets
13. Code of Conduct
14. Employee Grievances
15. Resignation and Exit Policy
16. Internal Mobility and Transfers
17. HR Privacy and Access Control

## 💬 Example Questions

- How many paid leaves can an employee take per year?
- What is the company work-from-home policy?
- What are the official working hours?
- How can I claim travel reimbursement?
- What is the employee notice period?
- What are the employee health insurance benefits?
- What are the eligibility criteria for promotion?
- Can I carry forward unused casual leave?

## 📂 Project Structure

```text
HRConnect/
│
├── app.py
├── rag_pipeline.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
│
└── hr_policy_documents/
    └── 17 HR Policy Documents
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/nidigallusandeep-arch/HRConnect-AI-Powered-HR-Knowledge-Assistant.git
```

### 2. Navigate to the Project Directory

```bash
cd HRConnect-AI-Powered-HR-Knowledge-Assistant
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Groq API Key

Create a `.env` file in the project directory.

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-120b
```

### 5. Run the Application

```bash
streamlit run app.py
```

## 🎯 Benefits

- Reduces repetitive HR queries.
- Saves employees' time.
- Improves access to company policies.
- Provides context-aware answers.
- Supports employee self-service.
- Reduces the likelihood of LLM hallucinations.
- Demonstrates a practical enterprise application of Generative AI and RAG.

## ⚠️ Limitations

- Responses depend on the quality and completeness of HR documents.
- AI-generated answers may occasionally be inaccurate.
- Uses fictional HR policy documents for demonstration.
- Does not access personal employee records or approve HR requests.
- Requires an internet connection and a valid Groq API key.

## 🔮 Future Enhancements

- Hybrid Search using Semantic Search and BM25.
- Advanced Document Reranking.
- RAG Evaluation using RAGAS.
- Employee Authentication and Role-Based Access Control.
- Dynamic HR Document Uploads.
- Multilingual Support.
- Integration with authorized enterprise HR management systems.
- Admin Dashboard and Employee Query Analytics.

## 👨‍💻 Author

**Sandeep**

Generative AI | Machine Learning | Data Science

- GitHub: [nidigallusandeep-arch](https://github.com/nidigallusandeep-arch)
- LinkedIn: [Sandeep Nidigallu](https://www.linkedin.com/in/sandeepnidagallu/)

---

⭐ If you find this project useful, consider giving it a star!
