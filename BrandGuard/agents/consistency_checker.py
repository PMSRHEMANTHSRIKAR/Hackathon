"""
Brand Voice Consistency Checker
================================
Analyzes multiple content assets for terminology, tone, and CTA consistency.
Surfaces inconsistencies with frequency analysis and canonical recommendations.
"""

from utils.llm_client import chat_completion_json
from utils.brand_rules import get_rules_as_text, BRAND_RULES


SYSTEM_PROMPT = """You are BrandGuard's Consistency Checker. You analyze multiple content assets to surface terminology, tone, and CTA inconsistencies across a content portfolio.

BRAND GUIDELINES:
{rules}

You will receive multiple content assets (labeled Asset 1, Asset 2, etc.). Analyze them collectively for:

1. TERMINOLOGY INCONSISTENCIES: Same concept referred to differently across assets
   - e.g., "AI-assisted" in Asset 1 but "AI-powered" in Asset 3
   - Include frequency counts and identify which term is the brand standard

2. CTA INCONSISTENCIES: Different calls-to-action across assets
   - e.g., "Book a demo" in Asset 1 but "Schedule a call" in Asset 2
   - Flag any CTAs that aren't in the approved list

3. TONE DRIFT: Assets that shift between formal and casual registers
   - Identify specific sentences or phrases that feel tonally different
   - Reference the brand voice standard

4. CLAIM INCONSISTENCIES: Different statistics or claims across assets
   - e.g., "23% improvement" in one asset but "25% improvement" in another

Return JSON:
{{
  "summary": {{
    "total_assets_analyzed": <int>,
    "total_inconsistencies": <int>,
    "terminology_issues": <int>,
    "cta_issues": <int>,
    "tone_issues": <int>,
    "claim_issues": <int>,
    "consistency_score": <int 0-100, where 100 is perfectly consistent>
  }},
  "terminology_analysis": [
    {{
      "concept": "<what the term refers to>",
      "variants_found": [
        {{"term": "<variant>", "frequency": <int>, "found_in": ["Asset 1", "Asset 3"]}}
      ],
      "brand_standard": "<the approved term per guidelines>",
      "rule_reference": "<section reference>",
      "recommendation": "<which term to standardize on and why>"
    }}
  ],
  "cta_analysis": [
    {{
      "cta_text": "<the CTA found>",
      "found_in": ["Asset 1"],
      "is_approved": <bool>,
      "recommendation": "<fix or keep>"
    }}
  ],
  "tone_analysis": [
    {{
      "asset": "<Asset N>",
      "issue": "<description of tone drift>",
      "example_text": "<quoted text>",
      "expected_tone": "<brand standard tone>",
      "severity": "<high|medium|low>"
    }}
  ],
  "claim_analysis": [
    {{
      "claim_topic": "<what the claim is about>",
      "variants": [
        {{"claim_text": "<exact claim>", "found_in": "<Asset N>", "has_citation": <bool>}}
      ],
      "recommendation": "<standardize to which version>"
    }}
  ],
  "action_items": [
    {{
      "priority": <int 1-N>,
      "action": "<specific action to take>",
      "affected_assets": ["Asset 1", "Asset 3"],
      "rule_reference": "<section>"
    }}
  ]
}}

Be specific. Quote exact text. Provide actionable recommendations. Rank action items by impact."""


def check_consistency(assets: list[dict]) -> dict:
    """
    Check consistency across multiple content assets.
    
    Args:
        assets: List of dicts with 'name' and 'content' keys.
    
    Returns:
        Structured consistency report.
    """
    rules_text = get_rules_as_text()
    system = SYSTEM_PROMPT.format(rules=rules_text)
    
    # Build the user prompt with labeled assets
    asset_text = ""
    for i, asset in enumerate(assets, 1):
        label = asset.get("name", f"Asset {i}")
        asset_text += f"\n--- Asset {i}: {label} ---\n{asset['content']}\n"
    
    user_prompt = f"Analyze the following {len(assets)} content assets for brand voice consistency:\n{asset_text}"
    
    return chat_completion_json(system, user_prompt)
