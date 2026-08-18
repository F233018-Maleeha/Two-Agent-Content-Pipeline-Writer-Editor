"""
Shared configuration for the two-agent pipeline.

Both agents read their model name and API credentials from env vars.
- Writer Agent uses Google Gemini via the `google-genai` SDK.
- Editor Agent uses Groq via the `groq` SDK.
"""

import os
from dotenv import load_dotenv
from google import genai
from groq import Groq

load_dotenv()

# API Keys
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Model Selection (Free-tier eligible models)
WRITER_MODEL = os.getenv("WRITER_MODEL", "gemini-3.5-flash")
EDITOR_MODEL = os.getenv("EDITOR_MODEL", "openai/gpt-oss-20b")

# Initialize SDK clients
gemini_client = genai.Client(api_key=GEMINI_API_KEY) if GEMINI_API_KEY else None
groq_client = Groq(api_key=GROQ_API_KEY) if GROQ_API_KEY else None


def call_agent(
    system_prompt: str, user_prompt: str, model: str, max_tokens: int = 1500
) -> str:
    """Single-turn call dynamically routed to Gemini or Groq based on model name."""
    
    # Route to Groq models (e.g., llama, mixtral, gemma on Groq)
    if (
    "llama" in model.lower()
    or "mixtral" in model.lower()
    or "groq" in model.lower()
    or "gpt-oss" in model.lower()
):
        if not GROQ_API_KEY:
            raise RuntimeError(
                "GROQ_API_KEY not set. Copy .env.example to .env and add your key."
            )
        response = groq_client.chat.completions.create(
            model=model,
            max_tokens=max_tokens,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        )
        return response.choices[0].message.content

    # Route to Gemini models by default
    else:
        if not GEMINI_API_KEY:
            raise RuntimeError(
                "GEMINI_API_KEY not set. Copy .env.example to .env and add your key."
            )
        full_prompt = f"{system_prompt}\n\nUser Input:\n{user_prompt}"
        response = gemini_client.models.generate_content(
            model=model,
            contents=full_prompt,
        )
        return response.text