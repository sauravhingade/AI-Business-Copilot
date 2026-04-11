from langchain_core.tools import tool
from backend.rag.query import ask_rag

ALL_POLICY_KEYWORDS = [
    "all policies",
    "all policy",
    "every policy",
    "list policies",
    "what policies",
    "which policies",
    "tell policies",
    "show policies",
    "summary of policies",
    "what are the policies",
    "tell me policies",
]


@tool
def rag_tool(query: str) -> str:
    """Use this tool for ANY question about:
    - all company policies
    - refund policy
    - warranty policy
    - shipping policy
    - return rules
    - list all policies
    - summary of policies
    - what are the policies
    - tell me policies
    """

    # ✅ If user asks for ALL policies — search each separately
    if any(keyword in query.lower() for keyword in ALL_POLICY_KEYWORDS):
        refund = ask_rag("refund policy")["answer"]
        warranty = ask_rag("warranty policy")["answer"]
        shipping = ask_rag("shipping policy")["answer"]

        return f"""Here are all company policies:

REFUND POLICY:
{refund}

WARRANTY POLICY:
{warranty}

SHIPPING POLICY:
{shipping}"""

    # ✅ Normal single search for specific questions
    return ask_rag(query)["answer"]
