from langchain_chroma import Chroma
from config import VECTOR_DB_PATH, COLLECTION_NAME
from services.embedding import get_embedding_model

def get_vectorstore():
    emeddings = get_embedding_model()

    vectorstore = Chroma(
        collection_name = COLLECTION_NAME,
        embedding_function=emeddings,
        persist_directory=VECTOR_DB_PATH
    )

    return vectorstore

def store_documents(chunks):
    vector_store = get_vectorstore()
    vector_store.add_documents(chunks)

    return len(chunks)
