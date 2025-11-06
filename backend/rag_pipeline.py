# rag_pipeline.py
from pydantic import BaseModel
from typing import List
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_classic.chains import RetrievalQA
from langchain_community.llms import HuggingFacePipeline
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM, pipeline


# ---------- Request Model ----------
class QueryRequest(BaseModel):
    query: str


# ---------- RAG Engine ----------
class RAGEngine:
    def __init__(
        self,
        hf_emb_model: str = "sentence-transformers/all-MiniLM-L6-v2",
        hf_llm_model: str = "google/flan-t5-base",  # CPU-friendly
    ):
        # Embeddings
        self.embeddings = HuggingFaceEmbeddings(model_name=hf_emb_model)

        # Load CPU-based model (Flan-T5)
        print(f"Loading model '{hf_llm_model}' on CPU...")
        tokenizer = AutoTokenizer.from_pretrained(hf_llm_model)
        model = AutoModelForSeq2SeqLM.from_pretrained(hf_llm_model)

        gen_pipe = pipeline(
            "text2text-generation",
            model=model,
            tokenizer=tokenizer,
            max_new_tokens=256,
            temperature=0.0,
            do_sample=False,
            device=-1,  # Force CPU
        )

        self.llm = HuggingFacePipeline(pipeline=gen_pipe)
        self.vectorstore = None

    def create_vectorstore(self, documents: List):
        if not documents:
            raise ValueError("No documents provided to create vectorstore.")

        self.vectorstore = Chroma.from_documents(
            documents=documents,
            embedding=self.embeddings,
            persist_directory="./chroma_db",
        )

        return {"message": "Vectorstore created", "num_documents": len(documents)}

    def query(self, question: str):
        if not self.vectorstore:
            raise ValueError("Vectorstore not initialized. Please upload documents first.")

        qa_chain = RetrievalQA.from_chain_type(
            llm=self.llm,
            chain_type="stuff",
            retriever=self.vectorstore.as_retriever(search_kwargs={"k": 3}),
            return_source_documents=True,
        )

        try:
            result = qa_chain.invoke({"query": question})
            answer = result.get("result")
            sources = [doc.page_content for doc in result.get("source_documents", [])]
        except Exception:
            result_text = qa_chain.run(question)
            answer = result_text
            sources = []

        return {"answer": answer, "sources": sources}
