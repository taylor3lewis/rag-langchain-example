import os.path

from dotenv import load_dotenv
from langchain_chroma.vectorstores import Chroma
from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_openai import OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

from config import DIRECTORY, CHUNK_BASE, CHUNK_MULTIPLICATION, SEPARATORS, VECTOR_DB_PATH

load_dotenv()

if os.path.exists(VECTOR_DB_PATH):
    print(f"This Database Was Already Created!")
else:
    # load documents
    pdf_loader = PyPDFDirectoryLoader(path=DIRECTORY, glob="*.pdf")
    documents = pdf_loader.load()

    print(f"Loading documents")

    # split in chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_BASE * CHUNK_MULTIPLICATION,
        chunk_overlap=CHUNK_BASE,
        separators=SEPARATORS,
        length_function=len,
        add_start_index=True
    )

    chunks = splitter.split_documents(documents=documents)

    print(f"Data spitted into {len(chunks)} chunks")

    # vectorize texts blocks to DB
    db = Chroma.from_documents(
        chunks,
        OpenAIEmbeddings(),
        persist_directory=VECTOR_DB_PATH
    )

    print("Vector Database Created!")
