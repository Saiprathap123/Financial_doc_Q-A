# Financial Document Q&A Assistant

## 🎯 Problem Statement
This is a web application that processes financial documents (PDF and Excel) and enables a natural language question-answering system using a local small language model (SLM). The application extracts both text and tabular data to answer user questions about financial metrics like revenue, expenses, and profits.

## 📋 Requirements & Features
* **Document Processing**: Accepts PDF and Excel files, extracting both narrative text and structured tabular data.
* **Question-Answering System**: Implements a **Retrieval-Augmented Generation (RAG)** pipeline to provide context from the uploaded documents to the LLM.
* **Technical Stack**: Built with **Streamlit** for the intuitive user interface and **Ollama** for running a local small language model (SLM), ensuring the entire application runs locally.
* **User Interface**: Provides a clean web interface for document upload and an interactive chat for asking questions.

## 🚀 How to Run the Application

### Prerequisites
* **Ollama**: Ensure you have Ollama installed and running on your machine.
* **Model**: Pull the `gemma:2b` model by running `ollama pull gemma:2b` in your terminal.
* **Python**: Python 3.9+ installed.

### Steps
1.  **Clone the Repository**:
    ```bash
    git clone [https://github.com/Saiprathap123/Financial_doc_Q-A](https://github.com/Saiprathap123/Financial_doc_Q-A)
    cd financial-document-qa
    ```
2.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
3.  **Run the Streamlit App**:
    ```bash
    streamlit run app.py
    ```

4.  **Access the Application**:
    Open your web browser and navigate to:
    ```
    http://localhost:8501
    ```

## 📄 How to Use
1.  **Upload a Document**: Use the file uploader in the sidebar to upload a financial PDF or Excel file.
2.  **Process the Document**: Click the "Process Document" button. The application will extract the text and tables and prepare them for the AI.
3.  **Start Chatting**: Use the chat interface to ask questions about the document's content, such as "What was the total revenue?", "List the key expenses for the year?", or "What is the net profit?".

   <img width="1916" height="958" alt="image" src="https://github.com/user-attachments/assets/b3947003-ed29-4d8a-8118-38a7c70c2099" />
   <img width="1919" height="980" alt="Screenshot 2025-09-16 202706" src="https://github.com/user-attachments/assets/62491b35-8625-47f4-a085-e8d81e40abc6" />
   <img width="1919" height="993" alt="Screenshot 2025-09-16 191120" src="https://github.com/user-attachments/assets/ac531c9b-4223-4024-9bbb-b60d7c48c3ca" />
   <img width="1919" height="918" alt="Screenshot 2025-09-16 164332" src="https://github.com/user-attachments/assets/645e4959-adfc-48f2-8422-6cb224948a29" />


   



## 💡 Extended Version: Handling Large Documents with FAISS

For this assignment, the RAG pipeline processes all document content and provides it to the LLM. While this is effective for small- to medium-sized documents, it becomes inefficient for very large files like **10-K filings**, which can be hundreds of pages long. A 10-K filing is a comprehensive, annual report required by the U.S. Securities and Exchange Commission (SEC) that provides a detailed overview of a company's financial performance, including everything from business operations to risk factors and audited financial statements. 

For such large-scale analysis, an **extended version** of this application would implement a **FAISS vector store**.

**How the Extension Works:**

* **Embedding**: Instead of passing the entire document to the LLM, each chunk of text is converted into a numerical vector (or embedding) that captures its meaning.
* **Indexing**: These embeddings are stored in a FAISS index, which is a highly optimized, local database for performing efficient similarity searches.
* **Efficient Retrieval**: When a user asks a question, the query is also converted into a vector. FAISS then quickly finds the most relevant document chunks by searching for the vectors most similar to the query vector.
* **Targeted Context**: Only these highly relevant chunks are passed to the LLM, enabling the model to provide accurate and quick answers even with massive documents, without being constrained by context window limitations or the computational time of processing the entire file.

This modular design allows the application to scale to more complex, real-world financial analysis tasks.

## 📂 Project Structure
├── app.py           # Streamlit UI and application logic
├── rag.py           # RAG pipeline implementation and data processing
├── requirements.txt # Python dependencies
└── README.md        # This file

