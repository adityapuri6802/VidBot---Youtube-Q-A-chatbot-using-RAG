# 🎬 VidBot – YouTube Q&A Chatbot

**VidBot** is a YouTube Q&A chatbot that leverages **Retrieval-Augmented Generation (RAG)** to answer questions about any video. It extracts the transcript, indexes it with embeddings in a vector store, and generates context-aware answers using an LLM.

---
## 📝 How VidBot Works

1. **User Input:** Paste a YouTube URL.  
2. **Transcript Extraction:** Fetch English captions using `YouTubeTranscriptApi`.  
3. **Text Chunking:** Split transcript into manageable chunks with `RecursiveCharacterTextSplitter`.  
4. **Vectorization & Indexing:** Embed chunks with `OpenAIEmbeddings` and store in `FAISS`.  
5. **Retrieval:** Retrieve relevant chunks using similarity search for each user query.  
6. **LLM Response Generation:** Format retrieved context and user question using `LangChain` prompt templates; generate answer with `ChatOpenAI`.  
7. **Display Answer:** Show answers in the Streamlit chat interface. 

---

## 📸 Screenshots
**RAG Pipeline:**  
<img width="1440" height="1098" alt="RAG Pipeline" src="https://github.com/user-attachments/assets/0b13e0a5-9658-4a64-9467-335ede751662" />


**Streamlit UI:**  
<img width="2940" height="1912" alt="image" src="https://github.com/user-attachments/assets/affd3673-02e8-499f-bcd8-97a038f2fa99" />

<img width="2940" height="1912" alt="image" src="https://github.com/user-attachments/assets/36e58042-f976-44d3-a3cc-4971cc169a4e" />

