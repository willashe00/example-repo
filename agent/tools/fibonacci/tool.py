"""The wrapper the agent calls."""
from typing import Annotated

from pydantic import Field

from agent.registry import register_tool
from agent.tools.fibonacci.sequence import fibonacci_up_to


@register_tool
def fibonacci(limit: Annotated[int, Field(ge=0)]) -> list[int]:
    """List every Fibonacci number up to and including a limit.

    Args:
        limit: The largest value allowed in the list. Must be 0 or more.
    """
    return fibonacci_up_to(limit)
