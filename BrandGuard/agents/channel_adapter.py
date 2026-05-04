"""
Channel Adaptation Engine
==========================
Takes source content + target channel + target audience, produces an adapted version
with a traceable change log citing every modification back to a brand rule or channel convention.
"""

from utils.llm_client import chat_completion_json
from utils.brand_rules import get_rules_as_text, BRAND_RULES
from config import CHANNELS, AUDIENCES

SYSTEM_PROMPT = """You are BrandGuard's Channel Adaptation Engine. You adapt source marketing content for specific channels and audiences while enforcing brand guidelines.

BRAND GUIDELINES:
{rules}

TARGET CHANNEL: {channel_name}
- Max length: {max_length} words
- Paragraph style: {paragraph_style}
- CTA format: {cta_format}

TARGET AUDIENCE: {audience_name}
- Guidance: {audience_guidance}

INSTRUCTIONS:
1. Read the source content carefully.
2. Adapt it for the target channel and audience, following ALL brand guidelines.
3. Fix any brand violations in the source content as you adapt.
4. Produce the adapted content AND a detailed change log.

The change log is critical — it must trace every modification to a specific brand rule or channel convention.
Without the change log, the adapted content is just another draft to review. With it, it's an approvable artifact.

Return a JSON object with this exact structure:
{{
  "adapted_content": "<the fully adapted content ready for the target channel>",
  "word_count": <int>,
  "channel": "<channel name>",
  "audience": "<audience name>",
  "change_log": [
    {{
      "change_id": <int>,
      "change_type": "<terminology|tone|structure|length|cta|claim|removal|addition>",
      "original_text": "<what was in the source, or 'N/A' for additions>",
      "adapted_text": "<what appears in the adapted version>",
      "rationale": "<specific rule or convention that drove this change>",
      "rule_reference": "<section reference, e.g., '§2 — Approved Product Terminology'>"
    }}
  ],
  "compliance_notes": "<brief summary of how the adapted content meets brand standards>",
  "trade_offs": "<any trade-offs made, e.g., information removed for length constraints>"
}}

Every structural change, terminology fix, tone adjustment, and content removal MUST appear in the change log with a rule reference. Be exhaustive."""


def adapt_content(
    source_content: str,
    channel_key: str,
    audience_key: str,
) -> dict:
    """
    Adapt source content for a specific channel and audience.

    Returns adapted content with a traceable change log.
    """
    channel = CHANNELS[channel_key]
    audience = AUDIENCES[audience_key]
    rules_text = get_rules_as_text()
    
    system = SYSTEM_PROMPT.format(
        rules=rules_text,
        channel_name=channel["label"],
        max_length=channel["max_length"],
        paragraph_style=channel["paragraph_style"],
        cta_format=channel["cta_format"],
        audience_name=audience["label"],
        audience_guidance=audience["guidance"],
    )
    
    user_prompt = f"Adapt the following source content for {channel['label']} targeting {audience['label']}:\n\n---\n{source_content}\n---"
    
    return chat_completion_json(system, user_prompt)


def adapt_content_multi_variant(
    source_content: str,
    channel_key: str,
    audience_key: str,
) -> dict:
    """
    Produce two variants: one optimized for engagement (shorter) and one for completeness (longer).
    """
    channel = CHANNELS[channel_key]
    audience = AUDIENCES[audience_key]
    rules_text = get_rules_as_text()
    
    system = f"""You are BrandGuard's Channel Adaptation Engine. You produce TWO variants of adapted content.

BRAND GUIDELINES:
{rules_text}

TARGET CHANNEL: {channel['label']}
- Max length: {channel['max_length']} words
- Paragraph style: {channel['paragraph_style']}
- CTA format: {channel['cta_format']}

TARGET AUDIENCE: {audience['label']}
- Guidance: {audience['guidance']}

Produce TWO variants:
1. ENGAGEMENT variant: Shorter, punchier, optimized for attention and clicks. Stays within channel word limit.
2. COMPLETENESS variant: Uses more of the word limit to include all proof points and detail.

Both must be fully brand-compliant.

Return JSON:
{{{{
  "variant_engagement": {{{{
    "content": "<shorter variant>",
    "word_count": <int>,
    "strategy": "<why this variant works for engagement>"
  }}}},
  "variant_completeness": {{{{
    "content": "<longer variant>",
    "word_count": <int>,
    "strategy": "<why this variant works for completeness>"
  }}}},
  "shared_change_log": [
    {{{{
      "change_id": <int>,
      "change_type": "<type>",
      "original_text": "<source>",
      "adapted_text": "<adapted>",
      "rationale": "<rule/convention>",
      "rule_reference": "<section>"
    }}}}
  ],
  "comparison_notes": "<key differences between the two variants and when to use each>"
}}}}"""
    
    user_prompt = f"Adapt the following source content into two variants for {channel['label']} targeting {audience['label']}:\n\n---\n{source_content}\n---"
    
    return chat_completion_json(system, user_prompt)
