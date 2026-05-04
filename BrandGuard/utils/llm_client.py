"""
LLM Client Utility
===================
Wrapper for Azure OpenAI API calls with structured JSON output support.
"""

import json
import os
from openai import AzureOpenAI
from config import (
    AZURE_OPENAI_ENDPOINT,
    AZURE_OPENAI_API_KEY,
    AZURE_OPENAI_DEPLOYMENT,
    AZURE_OPENAI_API_VERSION,
    AZURE_OPENAI_EMBEDDING_DEPLOYMENT,
)


def get_client() -> AzureOpenAI:
    return AzureOpenAI(
        azure_endpoint=AZURE_OPENAI_ENDPOINT,
        api_key=AZURE_OPENAI_API_KEY,
        api_version=AZURE_OPENAI_API_VERSION,
    )


def chat_completion(
    system_prompt: str,
    user_prompt: str,
    response_format: dict | None = None,
    temperature: float = 0.2,
) -> str:
    client = get_client()
    kwargs = {
        "model": AZURE_OPENAI_DEPLOYMENT,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        "temperature": temperature,
        "max_completion_tokens": 4096,
    }
    if response_format:
        kwargs["response_format"] = response_format

    response = client.chat.completions.create(**kwargs)
    return response.choices[0].message.content


def chat_completion_json(
    system_prompt: str,
    user_prompt: str,
    temperature: float = 0.2,
) -> dict:
    raw = chat_completion(
        system_prompt,
        user_prompt,
        response_format={"type": "json_object"},
        temperature=temperature,
    )
    return json.loads(raw)


def get_embeddings(texts: list[str]) -> list[list[float]]:
    client = get_client()
    response = client.embeddings.create(
        model=AZURE_OPENAI_EMBEDDING_DEPLOYMENT,
        input=texts,
    )
    return [item.embedding for item in response.data]
