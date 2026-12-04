"""Finds and collects the tools in agent/tools/."""
import importlib
from pathlib import Path

from langchain_core.tools import tool

TOOLS_FOLDER = Path(__file__).parent / "tools"
_tools = {}


def register_tool(func):
    """Decorator that makes a function available to the agent."""
    new_tool = tool(func, parse_docstring=True)
    if new_tool.name in _tools:
        raise ValueError(f"Two tools are named {new_tool.name}")
    _tools[new_tool.name] = new_tool
    return new_tool


def load_tools():
    """Import every agent/tools/<folder>/tool.py and return all the tools."""
    for file in sorted(TOOLS_FOLDER.glob("*/tool.py")):
        importlib.import_module(f"agent.tools.{file.parent.name}.tool")
    return list(_tools.values())
