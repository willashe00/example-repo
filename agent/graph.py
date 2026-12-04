"""Builds the LangGraph agent.

    START -> llm -> (tool needed?) -- no --> END
              ^          |
              |         yes
              +- tools <-+
"""
from langchain_core.messages import SystemMessage
from langgraph.graph import START, MessagesState, StateGraph
from langgraph.prebuilt import ToolNode, tools_condition

from agent.config import SYSTEM_PROMPT
from agent.llm import make_llm
from agent.registry import load_tools

# Reasons a reply can be cut off or declined. Names vary by provider.
BAD_STOPS = {"max_tokens", "refusal", "length", "content_filter"}


def describe_error(error: Exception) -> str:
    """Turn a tool crash into a message the LLM can read."""
    return f"Tool failed. {type(error).__name__}: {error}"


def build_graph():
    tools = load_tools()
    llm = make_llm().bind_tools(tools)

    def call_llm(state):
        reply = llm.invoke([SystemMessage(SYSTEM_PROMPT), *state["messages"]])
        info = reply.response_metadata
        stop = info.get("stop_reason") or info.get("finish_reason")
        if stop in BAD_STOPS:
            raise RuntimeError(f"The LLM stopped early: {stop}")
        return {"messages": [reply]}

    graph = StateGraph(MessagesState)
    graph.add_node("llm", call_llm)
    graph.add_node("tools", ToolNode(tools, handle_tool_errors=describe_error))
    graph.add_edge(START, "llm")
    graph.add_conditional_edges("llm", tools_condition)  # go to tools or END
    graph.add_edge("tools", "llm")
    return graph.compile()
