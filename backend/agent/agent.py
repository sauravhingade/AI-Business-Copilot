from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from backend.tools.rag_tool import rag_tool
from backend.tools.sql_tool import sql_tool
from backend.tools.logs_tool import logs_tool
from backend.tools.analytics_tool import analytics_tool
from langgraph.checkpoint.memory import MemorySaver
from datetime import datetime
from dotenv import load_dotenv
from backend.tools.general_tool import web_search_tool

load_dotenv()

memory = MemorySaver()

# LLM initialized once outside
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

tools = [rag_tool, sql_tool, logs_tool, analytics_tool, web_search_tool]


today = datetime.now().strftime("%d %B %Y")

system_prompt = f"""You are an AI business assistant.
Today's date is {today}.

Tool usage rules:
- sql_tool        → orders, delivery status, customer data, sales
- logs_tool       → complaints, issues, problems reported by customers
- rag_tool        → ALL policy questions, refund, warranty, shipping, returns
- analytics_tool  → business insights, sales analysis, performance questions
- web_search_tool → current news, current affairs, recent events

Answer rules:
- For general math, reasoning, coding, general knowledge → answer directly, NO tool needed
- For date questions → answer directly using today's date above
- For greetings like hi, hello, how are you → answer directly, NO tool needed
- For business related questions → ALWAYS use a tool
- If tool returns no data → say "No information found"

Formatting rules:
- For data or orders         → clean table format
- For policies or rules      → numbered list, one point per line
- For analysis               → numbered list with clear reasons
- NEVER use ### headings
- NEVER use ** bold **
- NEVER use * stars as bullets
- Use only plain numbered lists like 1. 2. 3.
- Keep answers short and clear
"""
agent = create_agent(
    model=llm, tools=tools, system_prompt=system_prompt, checkpointer=memory
)


def get_agent():
    return agent  # just returns existing agent, no recreation
