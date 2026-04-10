from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
from config import POLICIES_PATH, VECTOR_DB_PATH
from dotenv import load_dotenv

load_dotenv()


# load
loader = DirectoryLoader(path=str(POLICIES_PATH), glob="*.pdf", loader_cls=PyPDFLoader)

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
    persist_directory=str(VECTOR_DB_PATH),
)

# vectorDB.persist()
print("vector db created successfully")
