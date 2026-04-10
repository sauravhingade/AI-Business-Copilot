from langchain_core.tools import tool
from backend.rag.query import ask_rag


@tool
def rag_tool(query: str) -> str:
    """Use this tool for ANY question about:
    - company policies
    - refund policy
    - warranty policy
    - shipping policy
    - return rules
    - any policy related question
    - tell me policies
    - summary of policies
    - what are the policies
    """
    response = ask_rag(query)
    return response["answer"]
