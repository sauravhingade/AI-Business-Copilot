from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
import os
from dotenv import load_dotenv

load_dotenv()


BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))

# load
loader = DirectoryLoader(
    path=os.path.join(BASE_DIR, "data/policies"), glob="*.pdf", loader_cls=PyPDFLoader
)

documents = loader.load()
print(f"Loaded {len(documents)} documents")

splitter = RecursiveCharacterTextSplitter(chunk_size=1500, chunk_overlap=300)

# splitting
chunks = splitter.split_documents(documents=documents)
print(f"Created {len(chunks)} chunks")

embedding = OpenAIEmbeddings()

# storing in vector db
vectorDB = Chroma.from_documents(
    documents=chunks,
    embedding=embedding,
    persist_directory=os.path.join(BASE_DIR, "vector_db"),
)

# vectorDB.persist()
print("vector db created successfully")
