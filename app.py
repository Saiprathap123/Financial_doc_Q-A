import streamlit as st
import pandas as pd
from rag import RAGPipeline

# Initialize the RAG pipeline in session state
if 'rag_pipeline' not in st.session_state:
    st.session_state.rag_pipeline = RAGPipeline()
if 'processed' not in st.session_state:
    st.session_state.processed = False

def main():
    st.set_page_config(page_title="Financial Document Q&A Assistant", layout="wide")

    # --- Sidebar for File Upload ---
    with st.sidebar:
        st.title("📂 Upload Financial Documents")
        uploaded_file = st.file_uploader(
            "Upload a PDF or Excel file",
            type=["pdf", "xlsx"],
            accept_multiple_files=False,
            help="Supported formats: PDF (.pdf) and Excel (.xlsx)"
        )

        if uploaded_file and not st.session_state.processed:
            st.success("File uploaded successfully! Click 'Process Document' to continue.")
        
        if st.button("Process Document", disabled=(uploaded_file is None)):
            with st.spinner("Processing your document..."):
                st.session_state.rag_pipeline.process_document(st, uploaded_file)
                st.session_state.processed = True
                
    # --- Main Interface ---
    st.title("📈 Financial Document Q&A Assistant")
    st.write("Welcome! Upload a financial document and ask questions about its content.")

    if st.session_state.processed:
        st.header("Extracted Financial Information")
        # Use an expander to keep the UI clean
        with st.expander("Show Document Preview"):
            if st.session_state.rag_pipeline.processed_data_chunks:
                # Display all processed chunks in a single text area
                full_document_text = "\n\n---\n\n".join(st.session_state.rag_pipeline.processed_data_chunks)
                st.text_area("Full Document Preview", full_document_text, height=500, disabled=True)
            else:
                st.info("No text extracted from the document.")
        
    # --- Chat Interface ---
    st.header("Chat with the AI Assistant")

    if "messages" not in st.session_state:
        st.session_state.messages = []
        st.session_state.messages.append({"role": "assistant", "content": "Hello! Please upload a document to begin. I can help with questions about revenue, expenses, and profits."})

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    if user_prompt := st.chat_input("Ask a question about the financial document...", disabled=(not st.session_state.processed)):
        st.session_state.messages.append({"role": "user", "content": user_prompt})
        with st.chat_message("user"):
            st.write(user_prompt)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = st.session_state.rag_pipeline.query_document(user_prompt)
                st.write(response)
        
        st.session_state.messages.append({"role": "assistant", "content": response})

if __name__ == "__main__":
    main()