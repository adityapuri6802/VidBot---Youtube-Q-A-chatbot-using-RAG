import streamlit as st
from rag_system import get_transcript, build_rag_chain

# --- Page configuration ---
st.set_page_config(
    page_title="🎥 YouTube RAG Chatbot",
    page_icon="🤖",
    layout="wide"
)

# --- Sidebar ---
with st.sidebar:
    st.title("YouTube RAG Chatbot")
    st.markdown("""
    **Instructions:**
    1. Paste a YouTube video link.
    2. Click **Process Video** to load the transcript.
    3. Ask questions in the chat below.
    
    _💡 Note: Transcripts may not be available for all videos._
    """)

# --- Main title ---
st.markdown("<h1 style='text-align: center;'>🎬 YouTube Video Q&A Chatbot</h1>", unsafe_allow_html=True)
st.markdown("---")

# --- Initialize session state ---
if "rag_chain" not in st.session_state:
    st.session_state.rag_chain = None
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# --- YouTube URL input ---
youtube_url = st.text_input("📌 Paste YouTube video link here")

if st.button("🚀 Process Video"):
    if youtube_url.strip() == "":
        st.warning("Please enter a valid YouTube URL!")
    else:
        with st.spinner("🔎 Processing video and generating transcript..."):
            transcript = get_transcript(youtube_url)
            if transcript:
                st.session_state.rag_chain = build_rag_chain(transcript)
                st.success("✅ Video processed! You can now ask questions below.")
            else:
                st.error("❌ Could not retrieve transcript for this video.")

st.markdown("---")

# --- Chat interface ---
if st.session_state.rag_chain:
    st.subheader("💬 Ask a question about the video:")
    question = st.text_input("Your question:")

    if st.button("💡 Ask"):
        if question.strip() != "":
            answer = st.session_state.rag_chain.invoke(question)
            st.session_state.chat_history.append(("You", question))
            st.session_state.chat_history.append(("Bot", answer))

    # --- Display chat history ---
    for role, msg in st.session_state.chat_history:
        st.markdown(f"**{role}:** {msg}")


