"""Settings for the agent."""
import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).parents[1] / ".env")

API_KEY = os.getenv("LLM_API_KEY", "").strip()
MODEL = os.getenv("LLM_MODEL", "anthropic:claude-opus-5-5").strip()
MAX_TOKENS = 16000  # longest reply the LLM may write
MAX_STEPS = 40      # limit on LLM and tool steps per user message

SYSTEM_PROMPT = """You are an assistant that completes tasks by calling tools.
- If a tool can do the job, use it. Do not work out the answer yourself.
- If an input is missing, ask the user. Never guess.
- If a tool fails, say so. Never make up a result."""
