"""Chat with the agent. Run with: python main.py"""
from langchain_core.messages import HumanMessage

from agent.config import MAX_STEPS
from agent.graph import build_graph


def show(message):
    if message.type == "tool":
        print(f"[result] {message.text}")
        return
    if message.text:
        print(f"\nAgent: {message.text}")
    for call in message.tool_calls:
        print(f"[tool] {call['name']}({call['args']})")


def run_turn(graph, history, user_text):
    """Send one user message. Return the updated conversation."""
    messages = [*history, HumanMessage(user_text)]
    settings = {"recursion_limit": MAX_STEPS}
    for state in graph.stream({"messages": messages}, settings, stream_mode="values"):
        for message in state["messages"][len(messages):]:
            show(message)
        messages = state["messages"]
    return messages


def main():
    graph = build_graph()
    history = []
    while True:
        try:
            user_text = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if user_text in ("", "quit"):
            break
        try:
            history = run_turn(graph, history, user_text)
        except Exception as error:
            # The failed message is dropped, so the chat can continue.
            print(f"\nStopped. {type(error).__name__}: {error}")


if __name__ == "__main__":
    main()
