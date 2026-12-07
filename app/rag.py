"""RAG pipeline: load guidelines, embed, and retrieve."""
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_openai import OpenAIEmbeddings

DOCS = [
    "ADA guideline: HbA1c target below 7% for most adults with diabetes.",
    "Statin therapy is recommended when LDL is 190 mg/dL or higher.",
    "Prior authorization is required for MRI under most commercial plans.",
]

vectorstore = FAISS.from_documents([Document(page_content=d) for d in DOCS], OpenAIEmbeddings())
retriever = vectorstore.as_retriever(search_kwargs={"k": 2})
