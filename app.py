import os
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
from rag_pipeline import create_rag_pipeline, stream_answer


# Page Configuration
st.set_page_config(
    page_title="HRConnect",
    page_icon="👥",
    layout="wide"
)


# Load Environment Variables
load_dotenv(Path(__file__).resolve().parent / ".env")


# API Configuration
def get_config(name, default=""):

    value = os.getenv(name)

    if value:
        return value

    try:
        return st.secrets.get(name, default)

    except (FileNotFoundError, KeyError):
        return default


api_key = get_config("GROQ_API_KEY")

model_name = get_config(
    "GROQ_MODEL",
    "openai/gpt-oss-120b"
)


# Safe Error Handling
def error_details(error):

    status_code = getattr(error, "status_code", None)

    return (
        f"Error Type: {type(error).__name__}\n\n"
        f"Status Code: "
        f"{status_code if isinstance(status_code, int) else 'Unavailable'}"
    )


# Custom CSS
st.markdown("""
<style>

.block-container {
    max-width: 1100px;
    padding-top: 2.5rem;
    padding-bottom: 2rem;
}

[data-testid="stTextInput"] input {
    border-radius: 12px;
    min-height: 50px;
    font-size: 16px;
}

[data-testid="stForm"] {
    border: none;
    padding: 0;
}

[data-testid="stFormSubmitButton"] button {
    border-radius: 12px;
    min-height: 50px;
    font-weight: 600;
}

[data-testid="stButton"] button {
    border-radius: 12px;
    font-weight: 600;
}

[data-testid="stChatMessage"] {
    border-radius: 15px;
    margin-bottom: 10px;
}

</style>
""", unsafe_allow_html=True)


# Application Heading
st.title("👥 HRConnect")

st.markdown("### AI-Powered HR Knowledge Assistant")

st.caption(
    "Search company policies, employee benefits, "
    "leave, payroll, attendance and HR information."
)

st.caption(
    "Demo company policies only. "
    "Do not enter confidential employee information."
)


# Validate API Key
if not api_key:

    st.error(
        "GROQ_API_KEY not found. "
        "Please configure your .env file or Streamlit Secrets."
    )

    st.stop()


# Initialize Session State
if "messages" not in st.session_state:

    st.session_state.messages = []


if "search_version" not in st.session_state:

    st.session_state.search_version = 0


# Load RAG Pipeline
@st.cache_resource(show_spinner=False)
def load_retriever():

    return create_rag_pipeline()


# Sidebar
with st.sidebar:

    st.title("👥 HRConnect")

    st.markdown("### HR Policy Categories")

    st.markdown("""
    - Leave Management
    - Attendance and Working Hours
    - Payroll and Salary
    - Employee Benefits
    - Work From Home
    - Travel Reimbursement
    - Performance Management
    - Learning and Development
    - Resignation and Exit
    """)

    st.divider()

    st.markdown("### System Information")

    st.success("API Key Configured")

    st.caption(f"LLM Model: {model_name}")

    st.caption("Vector Database: ChromaDB")

    st.caption("Embeddings: Hugging Face")

    st.divider()


    # Clear Conversation
    if st.button(
        "🗑️ Clear Conversation",
        use_container_width=True
    ):

        st.session_state.messages = []

        st.session_state.search_version += 1

        st.rerun()


# Initialize Knowledge Base
try:

    with st.spinner("Loading HR knowledge base..."):

        retriever = load_retriever()

except Exception as e:

    st.error("Unable to load HR policy documents.")

    st.error(error_details(e))

    st.stop()


# Modern Search Bar Without Dropdown
with st.form(

    key=f"hr_search_{st.session_state.search_version}",

    clear_on_submit=True

):

    search_col, send_col = st.columns(

        [5, 1],

        vertical_alignment="bottom"

    )


    with search_col:

        question = st.text_input(

            "Search HR Policies",

            placeholder="Ask anything about HR policies...",

            label_visibility="collapsed",

            max_chars=2000

        )


    with send_col:

        search_button = st.form_submit_button(

            "🔍 Search",

            type="primary",

            use_container_width=True

        )


st.divider()


# Display Retrieved Sources
def display_sources(sources):

    if sources:

        with st.expander("📚 Retrieved Documents"):

            for index, source in enumerate(
                sources,
                start=1
            ):

                st.text(f"{index}. {source}")


# Display Previous Chat History
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        display_sources(
            message.get("sources", [])
        )


# Process User Question
if search_button:

    if not question or not question.strip():

        st.warning("Please enter an HR policy question.")

    else:

        question = question.strip()


        # Conversational Memory
        history = [

            message

            for message in st.session_state.messages

            if message.get("completed", False)

        ]


        # Store Employee Question
        st.session_state.messages.append({

            "role": "user",

            "content": question,

            "completed": True

        })


        # Display Employee Question
        with st.chat_message("user"):

            st.markdown(question)


        # Generate AI Response
        with st.chat_message("assistant"):

            try:

                with st.spinner(
                    "Searching relevant HR policy documents..."
                ):

                    stream, sources = stream_answer(

                        question,

                        retriever,

                        api_key,

                        model_name,

                        history

                    )


                # Real-Time Streaming Response
                answer = st.write_stream(stream)


                if (
                    not isinstance(answer, str)
                    or not answer.strip()
                ):

                    raise ValueError("Empty model response")


                # Display Retrieved Sources
                display_sources(sources)

                completed = True


            except Exception as e:

                answer = error_details(e)

                sources = []

                completed = False

                st.error("Unable to complete the answer.")

                st.error(answer)

                st.session_state.messages[-1]["completed"] = False


                status_code = getattr(

                    e,

                    "status_code",

                    None

                )


                if status_code == 401:

                    st.warning(
                        "Invalid Groq API key. "
                        "Please verify your API configuration."
                    )


                elif status_code == 429:

                    st.warning(
                        "API rate limit reached. "
                        "Please try again later."
                    )


                elif status_code == 404:

                    st.warning(
                        "The selected LLM model is unavailable."
                    )


                elif status_code == 400:

                    st.warning(
                        "Invalid API request or model configuration."
                    )


        # Store Assistant Response
        st.session_state.messages.append({

            "role": "assistant",

            "content": answer,

            "sources": sources,

            "completed": completed

        })


# Footer
st.divider()

st.caption(
    "HRConnect | Powered by Python, LangChain, "
    "Hugging Face, ChromaDB, Groq and Streamlit"
)