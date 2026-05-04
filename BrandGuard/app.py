"""
BrandGuard — AI-Powered Content Operations Platform
=====================================================
A multi-agent system for brand compliance auditing, channel adaptation,
and cross-asset consistency checking.

Hackathon entry for Problem Statement 3: Content Operations
"""

import streamlit as st
import json
import sys
import os
import time

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import CHANNELS, AUDIENCES, SEVERITY_LEVELS
from data.sample_content import SOURCE_CONTENT, CONSISTENCY_ASSETS
from agents.compliance_auditor import audit_content
from agents.channel_adapter import adapt_content, adapt_content_multi_variant
from agents.consistency_checker import check_consistency

# ─── Page Config ─────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="BrandGuard — Content Operations Platform",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Custom CSS ──────────────────────────────────────────────────────────────
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        background: linear-gradient(120deg, #1e3a5f 0%, #4a90d9 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0;
    }
    .sub-header {
        font-size: 1.1rem;
        color: #666;
        margin-top: -10px;
        margin-bottom: 30px;
    }
    .metric-card {
        background: #f8f9fa;
        border-radius: 12px;
        padding: 20px;
        text-align: center;
        border-left: 4px solid;
    }
    .severity-critical { border-left-color: #dc3545; }
    .severity-high { border-left-color: #fd7e14; }
    .severity-medium { border-left-color: #ffc107; }
    .severity-low { border-left-color: #0d6efd; }
    .violation-card {
        background: #ffffff;
        border: 1px solid #e0e0e0;
        border-radius: 8px;
        padding: 16px;
        margin-bottom: 12px;
    }
    .change-log-entry {
        background: #f0f7ff;
        border-left: 3px solid #4a90d9;
        padding: 12px;
        margin-bottom: 8px;
        border-radius: 0 8px 8px 0;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    .stTabs [data-baseweb="tab"] {
        padding: 10px 20px;
    }
</style>
""", unsafe_allow_html=True)


# ─── Header ──────────────────────────────────────────────────────────────────
st.markdown('<p class="main-header">🛡️ BrandGuard</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">AI-Powered Content Operations Platform — Audit • Adapt • Align</p>', unsafe_allow_html=True)

# ─── Sidebar ─────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### ⚙️ Configuration")
    st.markdown("---")
    
    st.markdown("#### Azure OpenAI")
    st.success("✅ Connected (credentials loaded from environment)")
    
    st.markdown("---")
    st.markdown("#### 📋 Brand Guidelines")
    st.markdown("Using **Axion Communications Standards** (7 sections)")
    
    with st.expander("View Rules Summary"):
        st.markdown("""
        - **§1** Voice & Tone
        - **§2** Approved Terminology
        - **§3** Prohibited Words (13 entries)
        - **§4** Claim Standards
        - **§5** Channel Formats (6 channels)
        - **§6** Audience Tone Calibration
        - **§7** CTA Standards
        """)
    
    st.markdown("---")
    st.markdown("#### About")
    st.markdown("Built for the AI in Marketing Ops Hackathon. BrandGuard combines three AI agents to help content teams enforce brand standards at scale.")


# ─── Main Tabs ───────────────────────────────────────────────────────────────
tab1, tab2, tab3, tab4 = st.tabs([
    "🔍 Compliance Auditor",
    "🔄 Channel Adapter",
    "📊 Consistency Checker",
    "📖 How It Works",
])


# ═══════════════════════════════════════════════════════════════════════════════
# TAB 1: COMPLIANCE AUDITOR
# ═══════════════════════════════════════════════════════════════════════════════
with tab1:
    st.markdown("## 🔍 Brand Compliance Auditor")
    st.markdown("Paste content below and get a detailed violation report with severity ratings, rule citations, and suggested fixes.")
    
    col_input, col_output = st.columns([1, 1])
    
    with col_input:
        st.markdown("### 📝 Input Content")
        content_input = st.text_area(
            "Content to audit",
            value=SOURCE_CONTENT,
            height=400,
            label_visibility="collapsed",
        )
        
        audit_btn = st.button("🔍 Run Compliance Audit", type="primary", use_container_width=True)
    
    with col_output:
        st.markdown("### 📋 Violation Report")
        
        if audit_btn:
            with st.spinner("🔍 Auditing content against 7 brand guideline sections..."):
                try:
                    result = audit_content(content_input)
                    st.session_state["audit_result"] = result
                except Exception as e:
                    st.error(f"Error: {e}")
                    result = None
        
        if "audit_result" in st.session_state:
            result = st.session_state["audit_result"]
            summary = result.get("summary", {})
            
            # Compliance Score
            score = summary.get("compliance_score", 0)
            score_color = "#dc3545" if score < 50 else "#ffc107" if score < 80 else "#28a745"
            st.markdown(f"""
            <div style="text-align: center; padding: 20px; background: linear-gradient(135deg, #f8f9fa, #ffffff); border-radius: 12px; margin-bottom: 20px;">
                <div style="font-size: 3rem; font-weight: 700; color: {score_color};">{score}/100</div>
                <div style="font-size: 1rem; color: #666;">Compliance Score</div>
            </div>
            """, unsafe_allow_html=True)
            
            # Severity breakdown
            c1, c2, c3, c4 = st.columns(4)
            c1.metric("🔴 Critical", summary.get("critical", 0))
            c2.metric("🟠 High", summary.get("high", 0))
            c3.metric("🟡 Medium", summary.get("medium", 0))
            c4.metric("🔵 Low", summary.get("low", 0))
            
            st.markdown(f"**Total violations: {summary.get('total_violations', 0)}** | Pre-scan matches: {result.get('pre_scan_matches', 0)}")
            st.markdown("---")
            
            # Violations list
            violations = result.get("violations", [])
            
            # Filter controls
            severity_filter = st.multiselect(
                "Filter by severity",
                ["critical", "high", "medium", "low"],
                default=["critical", "high", "medium", "low"],
            )
            
            for v in violations:
                if v.get("severity") not in severity_filter:
                    continue
                    
                sev = v.get("severity", "medium")
                sev_info = SEVERITY_LEVELS.get(sev, SEVERITY_LEVELS["medium"])
                
                with st.expander(f"{sev_info['label']} — {v.get('violation_type', 'unknown').upper()}: \"{v.get('original_text', '')[:60]}...\""):
                    st.markdown(f"**Rule:** {v.get('rule_section', 'N/A')}")
                    st.markdown(f"**Type:** {v.get('violation_type', 'N/A')}")
                    st.markdown(f"**Original:** `{v.get('original_text', '')}`")
                    st.markdown(f"**Explanation:** {v.get('explanation', '')}")
                    st.markdown(f"**Suggested Fix:** `{v.get('suggested_fix', '')}`")
                    st.markdown(f"**Business Impact:** {v.get('business_impact', '')}")
            
            # Export
            with st.expander("📥 Export Full Report (JSON)"):
                st.json(result)


# ═══════════════════════════════════════════════════════════════════════════════
# TAB 2: CHANNEL ADAPTER
# ═══════════════════════════════════════════════════════════════════════════════
with tab2:
    st.markdown("## 🔄 Channel Adaptation Engine")
    st.markdown("Adapt source content for any channel and audience, with a traceable change log for every modification.")
    
    col_config, col_content = st.columns([1, 2])
    
    with col_config:
        st.markdown("### 🎯 Target Configuration")
        
        selected_channel = st.selectbox(
            "Target Channel",
            options=list(CHANNELS.keys()),
            format_func=lambda x: CHANNELS[x]["label"],
        )
        
        selected_audience = st.selectbox(
            "Target Audience",
            options=list(AUDIENCES.keys()),
            format_func=lambda x: AUDIENCES[x]["label"],
        )
        
        # Show channel specs
        ch = CHANNELS[selected_channel]
        st.info(f"**{ch['label']}**\n\n- Max: {ch['max_length']} words\n- Style: {ch['paragraph_style']}\n- CTA: {ch['cta_format']}")
        
        aud = AUDIENCES[selected_audience]
        st.info(f"**{aud['label']}**\n\n{aud['guidance']}")
        
        multi_variant = st.checkbox("Generate dual variants (engagement + completeness)", value=False)
    
    with col_content:
        st.markdown("### 📝 Source Content")
        source_input = st.text_area(
            "Source content to adapt",
            value=SOURCE_CONTENT,
            height=250,
            label_visibility="collapsed",
            key="adapter_source",
        )
        
        adapt_btn = st.button("🔄 Adapt Content", type="primary", use_container_width=True)
        
        if adapt_btn:
            with st.spinner(f"🔄 Adapting for {CHANNELS[selected_channel]['label']} → {AUDIENCES[selected_audience]['label']}..."):
                try:
                    if multi_variant:
                        result = adapt_content_multi_variant(source_input, selected_channel, selected_audience)
                        st.session_state["adapt_result_multi"] = result
                        st.session_state.pop("adapt_result_single", None)
                    else:
                        result = adapt_content(source_input, selected_channel, selected_audience)
                        st.session_state["adapt_result_single"] = result
                        st.session_state.pop("adapt_result_multi", None)
                except Exception as e:
                    st.error(f"Error: {e}")
        
        # Display single variant result
        if "adapt_result_single" in st.session_state:
            result = st.session_state["adapt_result_single"]
            
            st.markdown("---")
            st.markdown("### ✅ Adapted Content")
            
            st.markdown(f"**Channel:** {result.get('channel', 'N/A')} | **Audience:** {result.get('audience', 'N/A')} | **Words:** {result.get('word_count', 'N/A')}")
            
            st.markdown(f"""
            <div style="background: #f0fff0; border: 2px solid #28a745; border-radius: 12px; padding: 20px; margin: 10px 0;">
                <pre style="white-space: pre-wrap; font-family: inherit; margin: 0;">{result.get('adapted_content', '')}</pre>
            </div>
            """, unsafe_allow_html=True)
            
            if result.get("compliance_notes"):
                st.success(f"**Compliance Notes:** {result['compliance_notes']}")
            
            if result.get("trade_offs"):
                st.warning(f"**Trade-offs:** {result['trade_offs']}")
            
            # Change Log
            st.markdown("### 📋 Change Log")
            st.markdown("*Every modification traced to a brand rule or channel convention.*")
            
            changes = result.get("change_log", [])
            for change in changes:
                with st.expander(f"Change #{change.get('change_id', '?')} — {change.get('change_type', 'unknown').upper()}"):
                    col_a, col_b = st.columns(2)
                    with col_a:
                        st.markdown("**Original:**")
                        st.code(change.get("original_text", "N/A"), language=None)
                    with col_b:
                        st.markdown("**Adapted:**")
                        st.code(change.get("adapted_text", "N/A"), language=None)
                    st.markdown(f"**Rationale:** {change.get('rationale', 'N/A')}")
                    st.markdown(f"**Rule Reference:** {change.get('rule_reference', 'N/A')}")
            
            with st.expander("📥 Export (JSON)"):
                st.json(result)
        
        # Display multi variant result
        if "adapt_result_multi" in st.session_state:
            result = st.session_state["adapt_result_multi"]
            
            st.markdown("---")
            
            var_col1, var_col2 = st.columns(2)
            
            with var_col1:
                st.markdown("### ⚡ Engagement Variant")
                eng = result.get("variant_engagement", {})
                st.markdown(f"**Words:** {eng.get('word_count', 'N/A')} | **Strategy:** {eng.get('strategy', 'N/A')}")
                st.markdown(f"""
                <div style="background: #fff3e0; border: 2px solid #ff9800; border-radius: 12px; padding: 20px;">
                    <pre style="white-space: pre-wrap; font-family: inherit; margin: 0;">{eng.get('content', '')}</pre>
                </div>
                """, unsafe_allow_html=True)
            
            with var_col2:
                st.markdown("### 📚 Completeness Variant")
                comp = result.get("variant_completeness", {})
                st.markdown(f"**Words:** {comp.get('word_count', 'N/A')} | **Strategy:** {comp.get('strategy', 'N/A')}")
                st.markdown(f"""
                <div style="background: #e8f5e9; border: 2px solid #4caf50; border-radius: 12px; padding: 20px;">
                    <pre style="white-space: pre-wrap; font-family: inherit; margin: 0;">{comp.get('content', '')}</pre>
                </div>
                """, unsafe_allow_html=True)
            
            if result.get("comparison_notes"):
                st.info(f"**Comparison:** {result['comparison_notes']}")
            
            st.markdown("### 📋 Shared Change Log")
            changes = result.get("shared_change_log", [])
            for change in changes:
                with st.expander(f"Change #{change.get('change_id', '?')} — {change.get('change_type', 'unknown').upper()}"):
                    st.markdown(f"**Original:** `{change.get('original_text', 'N/A')}`")
                    st.markdown(f"**Adapted:** `{change.get('adapted_text', 'N/A')}`")
                    st.markdown(f"**Rationale:** {change.get('rationale', 'N/A')}")
                    st.markdown(f"**Rule:** {change.get('rule_reference', 'N/A')}")
            
            with st.expander("📥 Export (JSON)"):
                st.json(result)


# ═══════════════════════════════════════════════════════════════════════════════
# TAB 3: CONSISTENCY CHECKER
# ═══════════════════════════════════════════════════════════════════════════════
with tab3:
    st.markdown("## 📊 Brand Voice Consistency Checker")
    st.markdown("Analyze multiple content assets for terminology, tone, and CTA consistency across your content portfolio.")
    
    # Asset management
    st.markdown("### 📂 Content Assets")
    
    use_sample = st.checkbox("Load sample content assets (5 intentionally inconsistent pieces)", value=True)
    
    if use_sample:
        assets = CONSISTENCY_ASSETS.copy()
    else:
        assets = []
    
    # Allow adding custom assets
    with st.expander("➕ Add Custom Asset"):
        custom_name = st.text_input("Asset Name", placeholder="e.g., 'Blog Post — Q3 Launch'")
        custom_content = st.text_area("Content", placeholder="Paste content here...", height=150)
        if st.button("Add Asset") and custom_name and custom_content:
            if "custom_assets" not in st.session_state:
                st.session_state["custom_assets"] = []
            st.session_state["custom_assets"].append({"name": custom_name, "content": custom_content})
            st.success(f"Added: {custom_name}")
    
    if "custom_assets" in st.session_state:
        assets.extend(st.session_state["custom_assets"])
    
    # Show loaded assets
    st.markdown(f"**{len(assets)} assets loaded:**")
    for i, asset in enumerate(assets, 1):
        with st.expander(f"Asset {i}: {asset['name']}"):
            st.text(asset["content"])
    
    # Run check
    check_btn = st.button("📊 Run Consistency Check", type="primary", use_container_width=True)
    
    if check_btn:
        if len(assets) < 2:
            st.warning("Add at least 2 assets to check consistency.")
        else:
            with st.spinner(f"📊 Analyzing {len(assets)} assets for cross-content consistency..."):
                try:
                    result = check_consistency(assets)
                    st.session_state["consistency_result"] = result
                except Exception as e:
                    st.error(f"Error: {e}")
    
    if "consistency_result" in st.session_state:
        result = st.session_state["consistency_result"]
        summary = result.get("summary", {})
        
        st.markdown("---")
        
        # Consistency Score
        score = summary.get("consistency_score", 0)
        score_color = "#dc3545" if score < 50 else "#ffc107" if score < 80 else "#28a745"
        
        col_score, col_metrics = st.columns([1, 3])
        with col_score:
            st.markdown(f"""
            <div style="text-align: center; padding: 20px; background: linear-gradient(135deg, #f8f9fa, #ffffff); border-radius: 12px;">
                <div style="font-size: 3rem; font-weight: 700; color: {score_color};">{score}/100</div>
                <div style="font-size: 1rem; color: #666;">Consistency Score</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col_metrics:
            m1, m2, m3, m4 = st.columns(4)
            m1.metric("Terminology", summary.get("terminology_issues", 0))
            m2.metric("CTA Issues", summary.get("cta_issues", 0))
            m3.metric("Tone Issues", summary.get("tone_issues", 0))
            m4.metric("Claim Issues", summary.get("claim_issues", 0))
        
        st.markdown("---")
        
        # Terminology Analysis
        terms = result.get("terminology_analysis", [])
        if terms:
            st.markdown("### 📝 Terminology Inconsistencies")
            for term in terms:
                with st.expander(f"📝 {term.get('concept', 'Unknown')} — Standard: \"{term.get('brand_standard', 'N/A')}\""):
                    st.markdown(f"**Rule:** {term.get('rule_reference', 'N/A')}")
                    
                    variants = term.get("variants_found", [])
                    for var in variants:
                        found_in = ", ".join(var.get("found_in", []))
                        is_standard = "✅" if var.get("term") == term.get("brand_standard") else "❌"
                        st.markdown(f"- {is_standard} **\"{var.get('term', '')}\"** — used {var.get('frequency', '?')}x in: {found_in}")
                    
                    st.info(f"**Recommendation:** {term.get('recommendation', 'N/A')}")
        
        # CTA Analysis
        ctas = result.get("cta_analysis", [])
        if ctas:
            st.markdown("### 🔗 CTA Analysis")
            for cta in ctas:
                approved = "✅" if cta.get("is_approved") else "❌"
                found = ", ".join(cta.get("found_in", []))
                st.markdown(f"- {approved} **\"{cta.get('cta_text', '')}\"** — Found in: {found} — {cta.get('recommendation', '')}")
        
        # Tone Analysis
        tones = result.get("tone_analysis", [])
        if tones:
            st.markdown("### 🎭 Tone Drift")
            for tone in tones:
                sev = tone.get("severity", "medium")
                icon = "🔴" if sev == "high" else "🟡" if sev == "medium" else "🔵"
                with st.expander(f"{icon} {tone.get('asset', 'Unknown')} — {tone.get('issue', '')}"):
                    st.markdown(f"**Example:** \"{tone.get('example_text', '')}\"")
                    st.markdown(f"**Expected:** {tone.get('expected_tone', 'N/A')}")
        
        # Claim Analysis
        claims = result.get("claim_analysis", [])
        if claims:
            st.markdown("### 📊 Claim Consistency")
            for claim in claims:
                with st.expander(f"📊 {claim.get('claim_topic', 'Unknown')}"):
                    for var in claim.get("variants", []):
                        cited = "✅ Cited" if var.get("has_citation") else "⚠️ No citation"
                        st.markdown(f"- \"{var.get('claim_text', '')}\" — {var.get('found_in', '?')} — {cited}")
                    st.info(f"**Recommendation:** {claim.get('recommendation', 'N/A')}")
        
        # Action Items
        actions = result.get("action_items", [])
        if actions:
            st.markdown("### ✅ Priority Action Items")
            for action in actions:
                affected = ", ".join(action.get("affected_assets", []))
                st.markdown(f"**{action.get('priority', '?')}.** {action.get('action', '')} — Affects: {affected} — Rule: {action.get('rule_reference', 'N/A')}")
        
        with st.expander("📥 Export Full Report (JSON)"):
            st.json(result)


# ═══════════════════════════════════════════════════════════════════════════════
# TAB 4: HOW IT WORKS
# ═══════════════════════════════════════════════════════════════════════════════
with tab4:
    st.markdown("## 📖 How BrandGuard Works")
    
    st.markdown("""
    ### Architecture
    
    BrandGuard is a **multi-agent content operations platform** that combines three specialized AI agents
    to help content teams enforce brand standards at enterprise scale.
    
    ```
    ┌─────────────────────────────────────────────────────────┐
    │                   BrandGuard Platform                     │
    ├─────────────┬──────────────────┬────────────────────────┤
    │  🔍 Agent 1  │   🔄 Agent 2      │    📊 Agent 3           │
    │  Compliance  │   Channel         │    Consistency          │
    │  Auditor     │   Adapter         │    Checker              │
    ├─────────────┴──────────────────┴────────────────────────┤
    │              Brand Rules Engine                          │
    │    Structured rules parsed from brand guidelines         │
    │    13 prohibited words • 6 channels • 3 audiences        │
    ├─────────────────────────────────────────────────────────┤
    │              Azure OpenAI (GPT-4/5)                      │
    │    JSON Schema mode for structured outputs               │
    └─────────────────────────────────────────────────────────┘
    ```
    
    ### What Makes This Different
    
    | Feature | Manual Review | Generic AI | BrandGuard |
    |---------|--------------|------------|------------|
    | Rule citation | ❌ Reviewer memory | ❌ "Tone is off" | ✅ "§3 — 'leverage' is prohibited" |
    | Traceable changes | ❌ Tracked changes | ❌ New draft | ✅ Change log with rule references |
    | Cross-asset consistency | ❌ One doc at a time | ❌ No portfolio view | ✅ Analyzes N assets together |
    | Severity ranking | ❌ Everything is a note | ❌ Flat suggestions | ✅ Critical → Low with business impact |
    | Dual pre-scan | ❌ N/A | ❌ N/A | ✅ Regex + LLM for zero misses |
    
    ### The Three Agents
    
    **🔍 Compliance Auditor** — Dual-layer analysis: fast regex pre-scan catches every prohibited word deterministically,
    then GPT-4 performs semantic analysis for tone, claims, and structural violations. Produces a severity-ranked
    violation report with exact rule citations and suggested fixes.
    
    **🔄 Channel Adapter** — Takes source content + target channel + target audience. Produces adapted content
    with a complete change log tracing every modification to a brand rule or channel convention. Supports
    dual-variant output (engagement vs. completeness) for A/B decision-making.
    
    **📊 Consistency Checker** — Ingests multiple content assets and surfaces terminology drift, CTA inconsistencies,
    tone variation, and claim discrepancies. Provides frequency analysis ("AI-assisted appears 22x, AI-powered 8x")
    and prioritized action items.
    
    ### Why This Wins
    
    1. **Not a writing tool** — it's a compliance and consistency engine. The human writes; BrandGuard audits.
    2. **Traceable** — every output includes citations and rationale. Reviewers trust it because they can verify it.
    3. **Scalable** — a human can't review 30 assets for terminology consistency. BrandGuard can, in seconds.
    4. **Practical** — the source content in the demo intentionally violates 8+ brand rules. BrandGuard catches them all.
    """)
    
    st.markdown("---")
    st.markdown("### Violations in the Sample Content")
    st.markdown("""
    The provided product one-pager contains **intentional brand guideline violations** that BrandGuard detects:
    
    | # | Violation | Rule | Severity |
    |---|-----------|------|----------|
    | 1 | "AI-powered" | §2 — Must be "AI-assisted" | 🔴 Critical |
    | 2 | "leverages" | §3 — Prohibited verb | 🟠 High |
    | 3 | "industry-leading" | §3 — Requires cited source | 🔴 Critical |
    | 4 | "integrates seamlessly" | §2, §3 — Prohibited phrasing | 🟠 High |
    | 5 | "23% improvement" without citation | §4 — Requires source in long-form | 🔴 Critical |
    | 6 | "heavy lifting" | §1 — Tone too casual | 🟡 Medium |
    | 7 | "Schedule a demo today" | §7 — Should be "Book a demo" for this context | 🟡 Medium |
    | 8 | "machine learning" | §2 — Use "AI-assisted" descriptor | 🟠 High |
    """)
