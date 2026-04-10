import json
import os
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.tools import tool
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
COMPLAINTS_PATH = os.path.join(BASE_DIR, "data/logs/complaints.json")

#  Outside tool — initialized once
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

prompt = PromptTemplate(
    template="""You are a business analyst AI.
Analyze the complaint logs and answer the question clearly.

Logs:
{context}

Question: {question}
Formatting Rules:
- Plain text only
- No markdown, no bold (**), no headers (###)
- use bullets points when neccesary
- Keep answer short and clear
answer:
""",
    input_variables=["context", "question"],
)


@tool
def logs_tool(question: str) -> str:
    """Use this tool for:
    - customer complaints
    - issues faced by users
    - delivery problems
    - product issues
    - analyzing complaint logs
    """
    with open(COMPLAINTS_PATH, "r") as f:
        logs = json.load(f)

    context = "\n".join([str(log) for log in logs])

    chain = prompt | llm | StrOutputParser()
    return chain.invoke({"context": context, "question": question})
