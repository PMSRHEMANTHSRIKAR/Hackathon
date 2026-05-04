"""
Brand Rules Parser
==================
Parses brand guidelines into structured, machine-readable rules that agents can reason against.
"""

BRAND_RULES = {
    "voice_and_tone": {
        "section": "§1 — Voice and Tone",
        "description": "Confident but not arrogant, direct but not blunt, human but not casual.",
        "guidance": "Talk like a senior colleague explaining something important to a peer.",
        "examples_good": [
            "Revenue teams catch at-risk accounts before churn happens."
        ],
        "examples_bad": [
            "Our revolutionary platform disrupts the status quo.",
            "We empower stakeholders to leverage synergistic outcomes.",
        ],
    },
    "product_terminology": {
        "section": "§2 — Approved Product Terminology",
        "rules": [
            {
                "term": "Product name",
                "approved": "Axion",
                "prohibited": ["axion", "AXION"],
                "note": "Always capitalize as 'Axion'",
            },
            {
                "term": "Product descriptor",
                "approved": "AI-assisted",
                "prohibited": ["AI-powered", "machine learning-powered"],
                "note": "Never use 'AI-powered' or 'machine learning-powered'",
            },
            {
                "term": "Core capability",
                "approved": "revenue intelligence",
                "prohibited": ["revenue operations platform", "RevOps tool"],
                "note": "Always 'revenue intelligence'",
            },
            {
                "term": "Integration language",
                "approved": ["connects to", "works with"],
                "prohibited": ["integrates seamlessly with"],
                "note": "'seamlessly' is marketing filler",
            },
        ],
    },
    "prohibited_words": {
        "section": "§3 — Prohibited Words and Phrases",
        "rules": [
            {"prohibited": "leverage", "context": "as a verb", "replacements": ["use", "apply", "harness"]},
            {"prohibited": "synergy", "context": "any form", "replacements": ["collaboration", "combined effect"]},
            {"prohibited": "synergistic", "context": "any form", "replacements": ["collaborative", "combined"]},
            {"prohibited": "revolutionary", "context": "superlative", "replacements": ["avoid or cite independent research"]},
            {"prohibited": "disrupts", "context": "superlative", "replacements": ["avoid or cite independent research"]},
            {"prohibited": "game-changing", "context": "superlative", "replacements": ["avoid or cite independent research"]},
            {"prohibited": "industry-leading", "context": "requires cited source", "replacements": ["cite a third-party source or remove"]},
            {"prohibited": "best-in-class", "context": "requires cited source", "replacements": ["cite a third-party source or remove"]},
            {"prohibited": "#1", "context": "requires cited source", "replacements": ["cite a third-party source or remove"]},
            {"prohibited": "seamlessly", "context": "marketing filler", "replacements": ["simply", "remove the qualifier"]},
            {"prohibited": "robust", "context": "vague", "replacements": ["reliable", "durable", "be specific"]},
            {"prohibited": "solution", "context": "standalone noun", "replacements": ["qualify: 'software solution', 'planning solution'"]},
            {"prohibited": "empower", "context": "verb", "replacements": ["help", "enable", "allow"]},
        ],
    },
    "claim_standards": {
        "section": "§4 — Claim Standards",
        "rules": [
            "Quantitative claims require a source citation in long-form content.",
            "Short-form (social, email subject lines) may omit citation if claim appears with citation elsewhere in the same campaign.",
            "Superlative claims require an independent, cited source published within 18 months.",
            "Customer quotes must be approved by the customer in writing before use.",
        ],
    },
    "channel_specs": {
        "section": "§5 — Channel-Specific Length and Format",
        "channels": {
            "linkedin_post": {"max_words": 150, "paragraph_style": "1-2 sentences per paragraph, white space between", "cta": ["See it in action", "Book a demo"]},
            "marketing_email": {"max_words": 300, "paragraph_style": "2-3 sentences per paragraph", "cta": ["Schedule a demo", "Get started"]},
            "landing_page_headline": {"max_words": 10, "paragraph_style": "Single sentence", "cta": None},
            "landing_page_body": {"max_words": 200, "paragraph_style": "2-3 sentences per paragraph", "cta": ["Book a demo today"]},
            "press_release": {"max_words": 600, "paragraph_style": "Standard AP style", "cta": None, "note": "No CTA in body"},
            "event_abstract": {"max_words": 100, "paragraph_style": "Single paragraph", "cta": None},
        },
    },
    "audience_tone": {
        "section": "§6 — Audience Tone Calibration",
        "audiences": {
            "executive": "Lead with business outcome, not product feature; minimize technical detail; frame AI as judgment support, not automation.",
            "practitioner": "Lead with workflow improvement; can include feature specifics; frame AI as time-saving.",
            "technical": "Can use technical terminology; lead with architecture and integration; frame AI as data processing layer.",
        },
    },
    "cta_standards": {
        "section": "§7 — CTA Standards",
        "approved": ["Book a demo", "See it in action", "Schedule a call"],
        "prohibited": [
            {"cta": "Click here", "reason": "Too vague"},
            {"cta": "Learn more", "reason": "Too vague"},
            {"cta": "Get your free trial", "reason": "Axion does not offer free trials — legal risk"},
        ],
        "requirement": "Every piece of content with a CTA must link to a tracked URL.",
    },
}


def get_rules_as_text() -> str:
    """Convert structured brand rules into a formatted text block for LLM prompts."""
    lines = []
    
    # Voice & Tone
    vt = BRAND_RULES["voice_and_tone"]
    lines.append(f"## {vt['section']}")
    lines.append(f"Description: {vt['description']}")
    lines.append(f"Guidance: {vt['guidance']}")
    lines.append("Good examples: " + "; ".join(vt["examples_good"]))
    lines.append("Bad examples: " + "; ".join(vt["examples_bad"]))
    lines.append("")
    
    # Product Terminology
    pt = BRAND_RULES["product_terminology"]
    lines.append(f"## {pt['section']}")
    for rule in pt["rules"]:
        approved = rule["approved"] if isinstance(rule["approved"], str) else " / ".join(rule["approved"])
        prohibited = ", ".join(rule["prohibited"]) if isinstance(rule["prohibited"], list) else rule["prohibited"]
        lines.append(f"- {rule['term']}: Use '{approved}' — NOT '{prohibited}'. {rule['note']}")
    lines.append("")
    
    # Prohibited Words
    pw = BRAND_RULES["prohibited_words"]
    lines.append(f"## {pw['section']}")
    for rule in pw["rules"]:
        replacements = ", ".join(rule["replacements"])
        lines.append(f"- '{rule['prohibited']}' ({rule['context']}) → Replace with: {replacements}")
    lines.append("")
    
    # Claim Standards
    cs = BRAND_RULES["claim_standards"]
    lines.append(f"## {cs['section']}")
    for rule in cs["rules"]:
        lines.append(f"- {rule}")
    lines.append("")
    
    # Channel Specs
    ch = BRAND_RULES["channel_specs"]
    lines.append(f"## {ch['section']}")
    for channel_key, spec in ch["channels"].items():
        cta_str = ", ".join(spec["cta"]) if spec.get("cta") else "No CTA"
        note = f" ({spec['note']})" if spec.get("note") else ""
        lines.append(f"- {channel_key}: max {spec['max_words']} words, {spec['paragraph_style']}, CTA: {cta_str}{note}")
    lines.append("")
    
    # Audience Tone
    at = BRAND_RULES["audience_tone"]
    lines.append(f"## {at['section']}")
    for aud, guidance in at["audiences"].items():
        lines.append(f"- {aud}: {guidance}")
    lines.append("")
    
    # CTA Standards
    cta = BRAND_RULES["cta_standards"]
    lines.append(f"## {cta['section']}")
    lines.append("Approved CTAs: " + ", ".join(cta["approved"]))
    lines.append("Prohibited CTAs:")
    for item in cta["prohibited"]:
        lines.append(f"  - '{item['cta']}' — {item['reason']}")
    lines.append(f"Requirement: {cta['requirement']}")
    
    return "\n".join(lines)


def get_prohibited_words_list() -> list[dict]:
    """Return a flat list of all prohibited words/phrases for quick scanning."""
    items = []
    for rule in BRAND_RULES["prohibited_words"]["rules"]:
        items.append({
            "word": rule["prohibited"],
            "context": rule["context"],
            "replacements": rule["replacements"],
            "section": BRAND_RULES["prohibited_words"]["section"],
        })
    for rule in BRAND_RULES["product_terminology"]["rules"]:
        prohibited = rule["prohibited"] if isinstance(rule["prohibited"], list) else [rule["prohibited"]]
        approved = rule["approved"] if isinstance(rule["approved"], str) else " / ".join(rule["approved"])
        for p in prohibited:
            items.append({
                "word": p,
                "context": rule["term"],
                "replacements": [approved],
                "section": BRAND_RULES["product_terminology"]["section"],
            })
    return items
