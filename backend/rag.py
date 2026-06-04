import os

from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

from groq import Groq
# ==============================
# GROQ API
# ==============================
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# ==============================
# Embeddings
# ==============================
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vector_db = None

# ==============================
# Process PDF
# ==============================
def process_file(file_path):

    global vector_db

    loader = PyPDFLoader(file_path)

    documents = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    docs = splitter.split_documents(documents)

    vector_db = FAISS.from_documents(
        docs,
        embeddings
    )

# ==============================
# Ask Question
# ==============================
def ask_question(question):

    global vector_db

    if vector_db is None:
        return "Please upload a PDF first."

    docs = vector_db.similarity_search(
        question,
        k=3
    )

    context = "\n".join(
        [doc.page_content for doc in docs]
    )

    prompt = f"""
You are a helpful AI doctor assistant.

Answer ONLY from the given medical document.

Document:
{context}

Question:
{question}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content