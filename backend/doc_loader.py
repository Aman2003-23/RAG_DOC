from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
import os

class DocumentProcessor:
    def process_document(self, file_path: str):
        """
        Load and split a document (PDF or TXT) into chunks.

        Args:
            file_path (str): Full path to the uploaded file.

        Returns:
            List[Document]: List of split documents/chunks ready for vectorization.
        """

        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")

        # Determine loader based on file extension
        if file_path.lower().endswith(".pdf"):
            loader = PyPDFLoader(file_path)
        elif file_path.lower().endswith(".txt"):
            loader = TextLoader(file_path)
        else:
            raise ValueError("Unsupported file type. Please upload PDF or TXT files.")

        # Load the document
        documents = loader.load()

        # Split the document into chunks
        splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
        return splitter.split_documents(documents)
