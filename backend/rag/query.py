from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_chroma import Chroma
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import (
    RunnableParallel,
    RunnablePassthrough,
    RunnableLambda,
)
from langchain_core.output_parsers import StrOutputParser


import os

load_dotenv()
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))

prompt = PromptTemplate(
    template="""You are a professional AI customer support assistant.

Use ONLY the provided context to answer the question.
Do NOT make up information.

If the answer is not found, respond with:
"I don't have that information in the documents."

Give a clear, structured, and concise answer.

Context:
{context}

Question:
{question}

Answer:
""",
    input_variables=["context", "question"],
)


llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)


def get_retriever():

    embedding = OpenAIEmbeddings()

    db = Chroma(
        persist_directory=os.path.join(BASE_DIR, "vector_db"),
        embedding_function=embedding,
    )

    # retriever = db.as_retriever(
    #     search_type="mmr",
    #     search_kwargs={
    #         "k": 3,
    #         "fetch_k": 10,
    #         "lambda_mult": 0.7,
    #     },
    # )
    retriever = db.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 5},
    )

    return retriever


retriever = get_retriever()


def format_docs(docs):
    return "\n\n".join([doc.page_content for doc in docs])


def ask_rag(question: str):

    chain = (
        RunnableParallel(docs=retriever, question=RunnablePassthrough())
        | RunnableLambda(
            lambda x: {
                "context": format_docs(x["docs"]),
                "question": x["question"],
                "docs": x["docs"],
            }
        )
        | RunnableLambda(
            lambda x: {
                "answer": (prompt | llm | StrOutputParser()).invoke(
                    {"context": x["context"], "question": x["question"]}
                ),
                "sources": x["docs"],
            }
        )
    )

    return chain.invoke(question)
