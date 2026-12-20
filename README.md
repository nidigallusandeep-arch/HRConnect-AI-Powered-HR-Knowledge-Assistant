HRConnect – AI-Powered HR Knowledge Assistant Using RAG
🚀 Live Demo
Experience HRConnect here:

🔗 Launch HRConnect – Live Streamlit App

Explore the AI-powered HR assistant by asking questions about employee leave, attendance, payroll, benefits, work-from-home policies, reimbursements, and company regulations.
Overview
HRConnect is a Generative AI-based application designed to help employees quickly access company HR policies and guidelines. The system uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from HR documents and generate context-based responses with source references.

This application aims to reduce manual document searching, minimize repetitive HR queries, and improve employee productivity.
Problem Statement
In many organizations, employees face difficulties finding information about company policies, leave rules, attendance, salary benefits, and other HR-related procedures.

Employees frequently contact the HR department for common questions, increasing the workload of HR teams and delaying responses.

To address this problem, HRConnect provides an intelligent conversational assistant that retrieves relevant information from company HR documents and generates policy-based answers.
Key Features
- AI-Powered HR Chatbot: Answers employee HR-related questions using company policy documents.
- Document Retrieval: Retrieves relevant information from 17 synthetic HR policy documents.
- Semantic Search: Finds relevant document chunks based on the meaning of employee questions.
- Real-Time Streaming: Displays AI-generated responses progressively.
- Conversational Memory: Understands follow-up questions using recent conversation history.
- Detailed Responses: Provides policy rules, eligibility criteria, approval procedures, and exceptions.
- Source References: Displays retrieved document names.
- Hallucination Reduction: Instructs the AI to answer using retrieved policy information and abstain when information is unavailable.
- Interactive User Interface: Provides a simple Streamlit search interface and conversation history.
- Secure API Configuration: Supports environment variables and Streamlit Secrets.
Technologies Used
Technology	Purpose
Python	Application development
Streamlit	User interface
LangChain	RAG framework
Groq API	LLM integration
GPT-OSS 120B	Answer generation
Hugging Face	Text embeddings
ChromaDB	Vector database
LCEL	Chain execution
GitHub	Version control
Streamlit Cloud	Application deployment
RAG Architecture
#chatgpt-mermaid-_r_cku_{font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";font-size:16px;fill:rgb(237, 237, 237);}@keyframes edge-animation-frame{from{stroke-dashoffset:0;}}@keyframes dash{to{stroke-dashoffset:0;}}#chatgpt-mermaid-_r_cku_ .edge-animation-slow{stroke-dasharray:9,5!important;stroke-dashoffset:900;animation:dash 50s linear infinite;stroke-linecap:round;}#chatgpt-mermaid-_r_cku_ .edge-animation-fast{stroke-dasharray:9,5!important;stroke-dashoffset:900;animation:dash 20s linear infinite;stroke-linecap:round;}#chatgpt-mermaid-_r_cku_ .error-icon{fill:rgb(48, 48, 48);}#chatgpt-mermaid-_r_cku_ .error-text{fill:rgb(237, 237, 237);stroke:rgb(237, 237, 237);}#chatgpt-mermaid-_r_cku_ .edge-thickness-normal{stroke-width:1px;}#chatgpt-mermaid-_r_cku_ .edge-thickness-thick{stroke-width:3.5px;}#chatgpt-mermaid-_r_cku_ .edge-pattern-solid{stroke-dasharray:0;}#chatgpt-mermaid-_r_cku_ .edge-thickness-invisible{stroke-width:0;fill:none;}#chatgpt-mermaid-_r_cku_ .edge-pattern-dashed{stroke-dasharray:3;}#chatgpt-mermaid-_r_cku_ .edge-pattern-dotted{stroke-dasharray:2;}#chatgpt-mermaid-_r_cku_ .marker{fill:rgb(175, 175, 175);stroke:rgb(175, 175, 175);}#chatgpt-mermaid-_r_cku_ .marker.cross{stroke:rgb(175, 175, 175);}#chatgpt-mermaid-_r_cku_ svg{font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";font-size:16px;}#chatgpt-mermaid-_r_cku_ p{margin:0;}#chatgpt-mermaid-_r_cku_ .label{font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";color:rgb(237, 237, 237);}#chatgpt-mermaid-_r_cku_ .cluster-label text{fill:rgb(237, 237, 237);}#chatgpt-mermaid-_r_cku_ .cluster-label span{color:rgb(237, 237, 237);}#chatgpt-mermaid-_r_cku_ .cluster-label span p{background-color:transparent;}#chatgpt-mermaid-_r_cku_ .label text,#chatgpt-mermaid-_r_cku_ span{fill:rgb(237, 237, 237);color:rgb(237, 237, 237);}#chatgpt-mermaid-_r_cku_ .node rect,#chatgpt-mermaid-_r_cku_ .node circle,#chatgpt-mermaid-_r_cku_ .node ellipse,#chatgpt-mermaid-_r_cku_ .node polygon,#chatgpt-mermaid-_r_cku_ .node path{fill:rgb(9, 23, 44);stroke:rgb(31, 78, 148);stroke-width:1px;}#chatgpt-mermaid-_r_cku_ .rough-node .label text,#chatgpt-mermaid-_r_cku_ .node .label text,#chatgpt-mermaid-_r_cku_ .image-shape .label,#chatgpt-mermaid-_r_cku_ .icon-shape .label{text-anchor:middle;}#chatgpt-mermaid-_r_cku_ .node .katex path{fill:#000;stroke:#000;stroke-width:1px;}#chatgpt-mermaid-_r_cku_ .rough-node .label,#chatgpt-mermaid-_r_cku_ .node .label,#chatgpt-mermaid-_r_cku_ .image-shape .label,#chatgpt-mermaid-_r_cku_ .icon-shape .label{text-align:center;}#chatgpt-mermaid-_r_cku_ .node.clickable{cursor:pointer;}#chatgpt-mermaid-_r_cku_ .root .anchor path{fill:rgb(175, 175, 175)!important;stroke-width:0;stroke:rgb(175, 175, 175);}#chatgpt-mermaid-_r_cku_ .arrowheadPath{fill:rgb(175, 175, 175);}#chatgpt-mermaid-_r_cku_ .edgePath .path{stroke:rgb(175, 175, 175);stroke-width:1px;}#chatgpt-mermaid-_r_cku_ .flowchart-link{stroke:rgb(175, 175, 175);fill:none;}#chatgpt-mermaid-_r_cku_ .edgeLabel{background-color:rgb(0, 0, 0);text-align:center;}#chatgpt-mermaid-_r_cku_ .edgeLabel p{background-color:rgb(0, 0, 0);}#chatgpt-mermaid-_r_cku_ .edgeLabel rect{opacity:0.5;background-color:rgb(0, 0, 0);fill:rgb(0, 0, 0);}#chatgpt-mermaid-_r_cku_ .labelBkg{background-color:rgba(0, 0, 0, 0.5);}#chatgpt-mermaid-_r_cku_ .cluster rect{fill:rgb(48, 48, 48);stroke:rgba(255, 255, 255, 0.15);stroke-width:1px;}#chatgpt-mermaid-_r_cku_ .cluster text{fill:rgb(237, 237, 237);}#chatgpt-mermaid-_r_cku_ .cluster span{color:rgb(237, 237, 237);}#chatgpt-mermaid-_r_cku_ div.mermaidTooltip{position:absolute;text-align:center;max-width:200px;padding:2px;font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";font-size:12px;background:rgb(48, 48, 48);border:1px solid rgba(255, 255, 255, 0.15);border-radius:2px;pointer-events:none;z-index:100;}#chatgpt-mermaid-_r_cku_ .flowchartTitleText{text-anchor:middle;font-size:18px;fill:rgb(237, 237, 237);}#chatgpt-mermaid-_r_cku_ rect.text{fill:none;stroke-width:0;}#chatgpt-mermaid-_r_cku_ .icon-shape,#chatgpt-mermaid-_r_cku_ .image-shape{background-color:rgb(0, 0, 0);text-align:center;}#chatgpt-mermaid-_r_cku_ .icon-shape p,#chatgpt-mermaid-_r_cku_ .image-shape p{background-color:rgb(0, 0, 0);padding:2px;}#chatgpt-mermaid-_r_cku_ .icon-shape .label rect,#chatgpt-mermaid-_r_cku_ .image-shape .label rect{opacity:0.5;background-color:rgb(0, 0, 0);fill:rgb(0, 0, 0);}#chatgpt-mermaid-_r_cku_ .label-icon{display:inline-block;height:1em;overflow:visible;vertical-align:-0.125em;}#chatgpt-mermaid-_r_cku_ .node .label-icon path{fill:currentColor;stroke:revert;stroke-width:revert;}#chatgpt-mermaid-_r_cku_ .node .neo-node{stroke:rgb(31, 78, 148);}#chatgpt-mermaid-_r_cku_ [data-look="neo"].node rect,#chatgpt-mermaid-_r_cku_ [data-look="neo"].cluster rect,#chatgpt-mermaid-_r_cku_ [data-look="neo"].node polygon{stroke:url(#chatgpt-mermaid-_r_cku_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-_r_cku_ [data-look="neo"].swimlane.cluster rect{filter:none;}#chatgpt-mermaid-_r_cku_ [data-look="neo"].node path{stroke:url(#chatgpt-mermaid-_r_cku_-gradient);stroke-width:1px;}#chatgpt-mermaid-_r_cku_ [data-look="neo"].node .outer-path{filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-_r_cku_ [data-look="neo"].node .neo-line path{stroke:rgb(31, 78, 148);filter:none;}#chatgpt-mermaid-_r_cku_ [data-look="neo"].node circle{stroke:url(#chatgpt-mermaid-_r_cku_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-_r_cku_ [data-look="neo"].node circle .state-start{fill:#000000;}#chatgpt-mermaid-_r_cku_ [data-look="neo"].icon-shape .icon{fill:url(#chatgpt-mermaid-_r_cku_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-_r_cku_ [data-look="neo"].icon-shape .icon-neo path{stroke:url(#chatgpt-mermaid-_r_cku_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-_r_cku_ .node text{font-size:14px;font-weight:600;letter-spacing:normal;fill:rgb(153, 206, 255);}#chatgpt-mermaid-_r_cku_ .edgeLabels text{font-size:13px;font-weight:600;letter-spacing:-0.08px;fill:rgb(153, 206, 255);}#chatgpt-mermaid-_r_cku_ .node tspan[font-weight="normal"],#chatgpt-mermaid-_r_cku_ .edgeLabels tspan[font-weight="normal"]{font-weight:600;}#chatgpt-mermaid-_r_cku_ .edgeLabel .label rect{opacity:1;rx:13px;ry:13px;fill:rgb(0, 14, 26);stroke:rgb(26, 62, 95);stroke-width:1px;}#chatgpt-mermaid-_r_cku_ .node rect,#chatgpt-mermaid-_r_cku_ .node circle,#chatgpt-mermaid-_r_cku_ .node ellipse,#chatgpt-mermaid-_r_cku_ .node polygon,#chatgpt-mermaid-_r_cku_ .node path{fill:rgb(0, 40, 77);stroke:rgba(255, 255, 255, 0.1);stroke-width:1px;}#chatgpt-mermaid-_r_cku_ .node rect{rx:16px;ry:16px;}#chatgpt-mermaid-_r_cku_ .mermaid-decision .label-container{fill:rgb(0, 14, 26);stroke:rgb(26, 62, 95);stroke-dasharray:2,2;}#chatgpt-mermaid-_r_cku_ .edgePaths .flowchart-link{stroke:rgb(175, 175, 175);stroke-width:1px;stroke-linecap:round;stroke-linejoin:round;}#chatgpt-mermaid-_r_cku_ .marker{fill:rgb(175, 175, 175);stroke:rgb(175, 175, 175);}#chatgpt-mermaid-_r_cku_ :root{--mermaid-font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";}HR Policy DocumentsDocument LoadersText SplittingHugging Face EmbeddingsChromaDB Vector DatabaseEmployee QuestionConversation-Aware QueryRewritingRetrieverPrompt Template and LLMReal-Time Response withSource References





HR Policy Documents
The application contains 17 HR policy documents covering:
- Employee Handbook
- Leave Policy
- Parental and Caregiving Policy
- Attendance and Shift Policy
- Payroll and Compensation
- Employee Benefits and Insurance
- Work From Home Policy
- Travel and Reimbursement
- Recruitment and Onboarding
- Performance and Promotion
- Learning and Development
- IT Security and Assets
- Code of Conduct
- Employee Grievances
- Resignation and Exit Policy
- Internal Mobility and Transfers
- HR Privacy and Access Control
Example Questions
- How many paid leaves can an employee take per year?
- What is the company work-from-home policy?
- What are the official working hours?
- How can I claim travel reimbursement?
- What is the employee notice period?
- What are the employee health insurance benefits?
- What is the eligibility criteria for promotion?
- Can I carry forward unused casual leave?
Project Structure
HRConnect/
├── app.py
├── rag_pipeline.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
└── hr_policy_documents/
    └── 17 HR Policy Documents


Installation and Setup
1. Clone the repository
git clone https://github.com/nidigallusandeep-arch/HRConnect-AI-Powered-HR-Knowledge-Assistant.git


2. Navigate to the project directory
cd HRConnect-AI-Powered-HR-Knowledge-Assistant


3. Install required dependencies
pip install -r requirements.txt


4. Configure the Groq API Key
Create a .env file in the project directory.
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-120b


5. Run the Streamlit application
streamlit run app.py


Benefits of HRConnect
- Reduces repetitive HR queries.
- Saves employees' time.
- Improves access to company policies.
- Provides context-based answers.
- Supports employee self-service.
- Reduces the likelihood of LLM hallucinations.
- Demonstrates a practical enterprise application of Generative AI and RAG.
Limitations
- Responses depend on the quality and completeness of the HR documents.
- AI-generated answers may occasionally be inaccurate.
- The application uses fictional HR policy documents for demonstration.
- It does not access personal employee records or approve HR requests.
- An internet connection and a valid Groq API key are required.
Future Enhancements
- Hybrid Search using semantic search and BM25.
- Advanced document reranking.
- RAG evaluation using RAGAS.
- Employee authentication and role-based access control.
- Dynamic HR document uploads.
- Multilingual support.
- Integration with authorized enterprise HR management systems.
- Admin dashboard and employee query analytics.
Author
Sandeep

Generative AI | Machine Learning | Data Science

🔗 GitHub Profile
