from langchain_community.document_loaders  import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from config import CHUNK_SIZE, CHUNK_OVERLAP

def load_and_split_pdf(file_path, original_filename):
    loader = PyPDFLoader(file_path)
    documents = loader.load()

    for document in documents:
        document.metadata['document_name'] = original_filename

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size = CHUNK_SIZE,
        chunk_overlap = CHUNK_OVERLAP
    )

    chunks = text_splitter.split_documents(documents)

    print("Total chunks:", len(chunks))

    return chunks