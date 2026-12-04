"""Connects to the LLM."""
from langchain.chat_models import init_chat_model

from agent.config import API_KEY, MAX_TOKENS, MODEL


def make_llm():
    if not API_KEY:
        raise SystemExit("No API key found. Add it to the .env file after LLM_API_KEY=")
    return init_chat_model(MODEL, api_key=API_KEY, max_tokens=MAX_TOKENS)
