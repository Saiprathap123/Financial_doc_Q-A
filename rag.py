import pandas as pd
import pdfplumber
import io
import ollama
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

class RAGPipeline:
    def __init__(self):

        self.processed_data_chunks = []
        # We will use the Ollama client directly
        self.ollama_model = "gemma:2b"
        self.client = ollama.Client()

        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            length_function=len
        )
        self.prompt_template = PromptTemplate(
            template="""You are a helpful financial document analysis assistant.
            Use the following context to answer the user's question.
            If the answer is not in the context, say that you cannot provide the information from the document.
            Context: {context}
            Question: {question}
            Answer:""",
            input_variables=["context", "question"]
        )

    def process_document(self, st, uploaded_file):
        """
        Main function to process an uploaded document and store its data.
        """
        file_name = uploaded_file.name
        st.info(f"Processing {file_name}...")
        
        # Reset chunks for new file to avoid mixing data
        self.processed_data_chunks = []

        file_extension = file_name.split('.')[-1].lower()
        full_text = ""
        
        if file_extension == 'xlsx':
            df = self._process_excel(st, uploaded_file)
            if df is not None:
                full_text = df.to_string()
        elif file_extension == 'pdf':
            full_text = "\n".join(self._process_pdf_and_text(st, uploaded_file))
        else:
            st.error("Unsupported file type.")
            return None

        if full_text:
            self.processed_data_chunks = self.text_splitter.split_text(full_text)
            st.success(f"Document '{file_name}' processed and chunked successfully!")
        else:
            st.error("Could not extract text from the document.")

    def _process_excel(self, st, uploaded_file):
        """
        Reads an Excel file and returns a pandas DataFrame.
        """
        try:
            df = pd.read_excel(uploaded_file, engine='openpyxl')
            return df
        except Exception as e:
            st.error(f"Error processing Excel file: {e}")
            return None

    def _process_pdf_and_text(self, st, uploaded_file):
        """
        Extracts all text and tables from a PDF using pdfplumber.
        """
        extracted_chunks = []
        try:
            with pdfplumber.open(io.BytesIO(uploaded_file.getvalue())) as pdf:
                for page in pdf.pages:
                    page_content = page.extract_text() or ""
                    
                    page_tables = page.extract_tables()
                    if page_tables:
                        for table in page_tables:
                            if table:
                                try:
                                    df = pd.DataFrame(table[1:], columns=table[0])
                                    table_markdown = df.to_markdown(index=False)
                                    page_content += "\n\n--- Table Start ---\n\n" + table_markdown + "\n\n--- Table End ---\n\n"
                                except:
                                    pass
                    
                    if page_content:
                        extracted_chunks.append(page_content)
                        
            return extracted_chunks
            
        except Exception as e:
            st.error(f"Error processing PDF file: {e}")
            return None

    def query_document(self, query):
        """
        Uses a simple RAG pipeline to answer the user's query by passing all chunks as context.
        """
        if not self.processed_data_chunks:
            return "Please process a document first."
        
        full_context = "\n\n".join(self.processed_data_chunks)
        
        prompt = self.prompt_template.format(context=full_context, question=query)
        
        try:
            response = self.client.generate(model=self.ollama_model, prompt=prompt)
            return response['response']
        except Exception as e:
            return f"An error occurred while communicating with the LLM: {e}. Please ensure Ollama is running and the model '{self.ollama_model}' is pulled."