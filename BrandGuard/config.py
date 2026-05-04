"""
BrandGuard Configuration
========================
Azure OpenAI and application settings.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env (or .env.example as fallback) from project root
_project_root = Path(__file__).resolve().parent
if (_project_root / ".env").exists():
    load_dotenv(_project_root / ".env")
else:
    load_dotenv(_project_root / ".env.example")

# Azure OpenAI Settings
AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT", "")
AZURE_OPENAI_API_KEY = os.getenv("AZURE_OPENAI_API_KEY", "")
AZURE_OPENAI_DEPLOYMENT = os.getenv("AZURE_OPENAI_DEPLOYMENT", "gpt-4o")
AZURE_OPENAI_API_VERSION = os.getenv("AZURE_OPENAI_API_VERSION", "2024-12-01-preview")

# Embedding model (for consistency checker)
AZURE_OPENAI_EMBEDDING_DEPLOYMENT = os.getenv("AZURE_OPENAI_EMBEDDING_DEPLOYMENT", "text-embedding-3-small")

# Severity levels for violations
SEVERITY_LEVELS = {
    "critical": {"label": "🔴 Critical", "description": "Must fix before publish — legal, compliance, or brand identity risk"},
    "high": {"label": "🟠 High", "description": "Should fix — violates explicit brand rule"},
    "medium": {"label": "🟡 Medium", "description": "Recommended fix — tone or style deviation"},
    "low": {"label": "🔵 Low", "description": "Consider revising — minor improvement opportunity"},
}

# Channel configurations
CHANNELS = {
    "linkedin_post": {
        "label": "LinkedIn Post",
        "max_length": 150,
        "paragraph_style": "1-2 sentences per paragraph, white space between",
        "cta_format": '"See it in action" or "Book a demo"',
    },
    "marketing_email": {
        "label": "Marketing Email",
        "max_length": 300,
        "paragraph_style": "2-3 sentences per paragraph",
        "cta_format": '"Schedule a demo" or "Get started"',
    },
    "landing_page_headline": {
        "label": "Landing Page Headline",
        "max_length": 10,
        "paragraph_style": "Single sentence",
        "cta_format": "—",
    },
    "landing_page_body": {
        "label": "Landing Page Body",
        "max_length": 200,
        "paragraph_style": "2-3 sentences per paragraph",
        "cta_format": '"Book a demo today"',
    },
    "press_release": {
        "label": "Press Release",
        "max_length": 600,
        "paragraph_style": "Standard AP style",
        "cta_format": "No CTA in body",
    },
    "event_abstract": {
        "label": "Event Abstract",
        "max_length": 100,
        "paragraph_style": "Single paragraph",
        "cta_format": "—",
    },
}

# Audience configurations
AUDIENCES = {
    "executive": {
        "label": "Executive (VP+)",
        "guidance": "Lead with business outcome, not product feature; minimize technical detail; frame AI as judgment support, not automation",
    },
    "practitioner": {
        "label": "Practitioner (Manager/Director)",
        "guidance": "Lead with workflow improvement; can include feature specifics; frame AI as time-saving",
    },
    "technical": {
        "label": "Technical (Ops/Engineering)",
        "guidance": "Can use technical terminology; lead with architecture and integration; frame AI as data processing layer",
    },
}
