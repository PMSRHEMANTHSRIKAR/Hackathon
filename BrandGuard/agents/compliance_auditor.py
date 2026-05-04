"""
Brand Compliance Auditor Agent
===============================
Audits content against brand guidelines and produces a structured violation report
with severity ratings, rule citations, and suggested fixes.
"""

import re
from utils.llm_client import chat_completion_json
from utils.brand_rules import get_rules_as_text, get_prohibited_words_list, BRAND_RULES

SYSTEM_PROMPT = """You are BrandGuard, an expert brand compliance auditor for enterprise marketing content.

Your job is to audit content against brand guidelines and produce a structured violation report.

BRAND GUIDELINES:
{rules}

INSTRUCTIONS:
1. Read the content carefully, sentence by sentence.
2. Check every word, phrase, and claim against the brand guidelines above.
3. For each violation found, provide:
   - The exact text that violates the rule (quote it verbatim)
   - The specific brand rule section it violates (e.g., "§3 — Prohibited Words and Phrases")
   - A severity rating: "critical", "high", "medium", or "low"
   - An explanation of WHY it's a violation
   - A suggested fix with the corrected text
4. Distinguish between:
   - CRITICAL: Legal risk, uncited claims, prohibited CTAs (must fix before publish)
   - HIGH: Explicit brand rule violation — prohibited words, wrong terminology
   - MEDIUM: Tone or style deviation from guidelines
   - LOW: Minor improvement opportunity, paragraph length

Return a JSON object with this exact structure:
{{
  "summary": {{
    "total_violations": <int>,
    "critical": <int>,
    "high": <int>,
    "medium": <int>,
    "low": <int>,
    "compliance_score": <int 0-100, where 100 is fully compliant>
  }},
  "violations": [
    {{
      "id": <int>,
      "original_text": "<exact quoted text>",
      "rule_section": "<section reference>",
      "severity": "<critical|high|medium|low>",
      "violation_type": "<terminology|prohibited_word|claim|tone|format|cta>",
      "explanation": "<why this violates the rule>",
      "suggested_fix": "<corrected text>",
      "business_impact": "<brief note on why this matters>"
    }}
  ]
}}

Be thorough. Check EVERY prohibited word. Check EVERY terminology rule. Check claim citations. Check CTA compliance. Do not miss violations to be polite — your job is to catch everything a human reviewer would miss."""


def _pre_scan_prohibited_words(content: str) -> list[dict]:
    """Quick regex-based pre-scan for prohibited words before LLM analysis."""
    findings = []
    prohibited = get_prohibited_words_list()
    
    # Terms that must be matched case-sensitively (e.g., "axion" but not "Axion")
    case_sensitive_terms = {"axion", "AXION"}
    
    for item in prohibited:
        word = item["word"]
        if word in case_sensitive_terms:
            # Case-sensitive: match the exact prohibited form only
            pattern = r'\b' + re.escape(word) + r'\b'
            matches = list(re.finditer(pattern, content))
        else:
            # Case-insensitive for everything else
            pattern = r'\b' + re.escape(word.lower()) + r'\b'
            matches = list(re.finditer(pattern, content.lower()))
        
        if matches:
            for match in matches:
                start = max(0, match.start() - 30)
                end = min(len(content), match.end() + 30)
                context = content[start:end]
                findings.append({
                    "word": item["word"],
                    "context_snippet": context,
                    "replacements": item["replacements"],
                    "section": item["section"],
                })
    return findings


def audit_content(content: str) -> dict:
    """
    Audit content against brand guidelines.
    
    Returns a structured violation report with severity ratings and suggested fixes.
    """
    # Step 1: Pre-scan for obvious violations (fast, deterministic)
    pre_scan = _pre_scan_prohibited_words(content)
    
    pre_scan_context = ""
    if pre_scan:
        pre_scan_context = "\n\nPRE-SCAN FINDINGS (verify these and include any that are genuine violations):\n"
        for finding in pre_scan:
            pre_scan_context += (
                f"- Found '{finding['word']}' in: '...{finding['context_snippet']}...'\n"
                f"  Rule: {finding['section']}, Replacements: {', '.join(finding['replacements'])}\n"
            )
    
    # Step 2: Full LLM audit
    rules_text = get_rules_as_text()
    system = SYSTEM_PROMPT.format(rules=rules_text)
    user_prompt = f"Audit the following content for brand guideline compliance:\n\n---\n{content}\n---{pre_scan_context}"
    
    result = chat_completion_json(system, user_prompt)
    
    # Attach pre-scan data for transparency
    result["pre_scan_matches"] = len(pre_scan)
    
    return result
