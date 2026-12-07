from config import RETRIEVAL_K

from services.vector_store import get_vectorstore

def retrieve_documents(question):
    vectorstore = get_vectorstore()

    relevant_docs = vectorstore.similarity_search(
        query = question,
        k=RETRIEVAL_K
    )

    return relevant_docs