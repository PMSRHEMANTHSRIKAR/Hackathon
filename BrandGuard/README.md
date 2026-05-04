# 🛡️ BrandGuard — AI-Powered Content Operations Platform

> **Hackathon Entry — Problem Statement 3: Content Operations**  
> AI / AI Agents in Marketing Operations Track

---

## What It Does

BrandGuard is a **multi-agent content operations platform** that helps marketing teams enforce brand standards at enterprise scale. It combines three specialized AI agents:

| Agent | What It Does | Key Output |
|-------|-------------|------------|
| 🔍 **Compliance Auditor** | Audits content against brand guidelines | Severity-ranked violation report with rule citations |
| 🔄 **Channel Adapter** | Adapts content for any channel + audience | Adapted content with traceable change log |
| 📊 **Consistency Checker** | Compares N assets for terminology/tone drift | Cross-asset consistency report with action items |

## Why It Wins

1. **Not a writing tool** — it's a compliance and consistency engine. The human writes; BrandGuard audits.
2. **Traceable** — every output includes citations back to specific brand rule sections (§1–§7).
3. **Dual-layer analysis** — regex pre-scan catches prohibited words deterministically; LLM handles semantic analysis.
4. **Practical demo** — the sample content intentionally violates 8+ brand rules, and BrandGuard catches them all.
5. **Scalable** — checks 30+ content assets for consistency in seconds, something no human reviewer can do.

## Architecture

```
┌─────────────────────────────────────────────────────┐
│                 BrandGuard Platform                   │
├──────────────┬─────────────────┬─────────────────────┤
│  🔍 Agent 1   │  🔄 Agent 2      │  📊 Agent 3          │
│  Compliance   │  Channel         │  Consistency         │
│  Auditor      │  Adapter         │  Checker             │
├──────────────┴─────────────────┴─────────────────────┤
│           Brand Rules Engine (Structured)             │
│  13 prohibited words • 6 channels • 3 audiences       │
├──────────────────────────────────────────────────────┤
│           Azure OpenAI (GPT-4/5 + Embeddings)         │
│           JSON Schema mode for structured outputs     │
└──────────────────────────────────────────────────────┘
```

## Quick Start

### 1. Install Dependencies

```bash
cd BrandGuard
pip install -r requirements.txt
```

### 2. Set Environment Variables

```bash
export AZURE_OPENAI_ENDPOINT="https://your-resource.openai.azure.com/"
export AZURE_OPENAI_API_KEY="your-api-key"
export AZURE_OPENAI_DEPLOYMENT="gpt-4o"
```

Or enter credentials directly in the app sidebar.

### 3. Run the App

```bash
streamlit run app.py
```

The app opens at `http://localhost:8501`.

## Using BrandGuard

### Tab 1: Compliance Auditor
1. Paste content (sample is pre-loaded with intentional violations)
2. Click **Run Compliance Audit**
3. Review the violation report: severity scores, rule citations, suggested fixes
4. Filter by severity level (Critical → Low)
5. Export the full JSON report

### Tab 2: Channel Adapter
1. Select target channel (LinkedIn, Email, Landing Page, Press Release, Event Abstract)
2. Select target audience (Executive, Practitioner, Technical)
3. Paste source content
4. Click **Adapt Content**
5. Review adapted version with complete change log
6. Optional: enable **dual variants** for engagement vs. completeness comparison

### Tab 3: Consistency Checker
1. Load sample assets (5 intentionally inconsistent pieces) or add your own
2. Click **Run Consistency Check**
3. Review: terminology drift, CTA mismatches, tone issues, claim discrepancies
4. Follow prioritized action items

## Sample Data

The project includes intentionally flawed content for demo purposes:

- **Source content** (Product One-Pager) — contains 8+ violations: "AI-powered" (should be "AI-assisted"), "leverages" (prohibited), "industry-leading" (uncited superlative), "seamlessly" (prohibited filler), etc.
- **5 content assets** for consistency checking — written with intentional terminology drift, CTA mismatches, and tone variation across LinkedIn, email, landing page, event abstract, and SDR outreach.

## Project Structure

```
BrandGuard/
├── app.py                          # Streamlit UI (main entry point)
├── config.py                       # Azure OpenAI & app configuration
├── requirements.txt                # Python dependencies
├── README.md                       # This file
├── agents/
│   ├── compliance_auditor.py       # Agent 1: Brand compliance auditor
│   ├── channel_adapter.py          # Agent 2: Channel adaptation engine
│   └── consistency_checker.py      # Agent 3: Brand voice consistency checker
├── data/
│   └── sample_content.py           # Sample content assets for demo
└── utils/
    ├── brand_rules.py              # Structured brand rules parser
    └── llm_client.py               # Azure OpenAI API wrapper
```

## Tech Stack

- **Azure OpenAI GPT-4/5** — LLM reasoning with JSON Schema mode
- **Azure OpenAI Embeddings** — Semantic similarity for consistency checking
- **Streamlit** — Interactive web UI
- **Python 3.10+** — Core logic

## The Human Stays in Control

BrandGuard audits and adapts. It does not publish. The content team reviews every suggestion, accepts or rejects changes, and approves before anything goes live. The AI does the systematic, rule-cited work that humans can't do at scale — the human makes the final call.
