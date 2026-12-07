import os 
from dotenv import load_dotenv
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY is missing in .env")

LLM_MODEL = "openai/gpt-oss-120b" #"llama-3.3-70b-versatile"

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

VECTOR_DB_PATH = "./vectorstore"

COLLECTION_NAME = "employee_documents"

CHUNK_SIZE = 1000

CHUNK_OVERLAP = 200

RETRIEVAL_K = 3