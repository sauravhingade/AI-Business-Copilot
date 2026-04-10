from langchain_core.tools import tool
from langchain_community.tools import DuckDuckGoSearchResults

search = DuckDuckGoSearchResults()


@tool
def web_search_tool(query: str) -> str:
    """Use this for current news, general knowledge,
    current affairs, or anything outside company data."""
    return search.run(query)
