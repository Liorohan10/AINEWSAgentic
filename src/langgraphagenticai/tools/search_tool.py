from typing import Optional, Union

from langchain_core.tools import tool
from langgraph.prebuilt import ToolNode
from tavily import TavilyClient


def _parse_bool(value: Union[bool, str, None]) -> bool:
    if isinstance(value, bool):
        return value
    if isinstance(value, str):
        return value.strip().lower() in {"true", "1", "yes", "y"}
    return False


@tool("tavily_search")
def tavily_search(
    query: str,
    topic: str = "news",
    search_depth: str = "advanced",
    include_images: Union[bool, str, None] = False,
    max_results: int = 2,
):
    """Search Tavily for news with optional image results."""
    client = TavilyClient()
    return client.search(
        query=query,
        topic=topic,
        search_depth=search_depth,
        include_images=_parse_bool(include_images),
        max_results=max_results,
    )

def get_tools():
    """
    Return the list of tools to be used in the chatbot
    """
    tools=[tavily_search]
    return tools

def create_tool_node(tools):
    """
    creates and returns a tool node for the graph
    """
    return ToolNode(tools=tools)

