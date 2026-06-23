"""
evo-CDer WebUI — Workspace-panel web app for carbon dots research.

Layout (inspired by EvoScientist WebUI):
  ┌──────────────────────────────────────────────────────────┐
  │  ASCII art header  │  Agent status dots  │  Version      │
  ├──────────────┬───────────────────────┬───────────────────┤
  │  Chat Panel  │  Workspace Panel      │  Agent Panel      │
  │  Messages... │  [Files|Term|Wkflow]  │  Status + Stats   │
  │  Input box   │  Science tracker      │  CD knowledge     │
  └──────────────┴───────────────────────┴───────────────────┘

Usage:
    evocder --ui webui
    streamlit run app/streamlit_app.py
"""

from __future__ import annotations

import time
from datetime import datetime

import streamlit as st

# ══════════════════════════════════════════════════════════════
# Page Config — MUST be first Streamlit call
# ══════════════════════════════════════════════════════════════

st.set_page_config(
    page_title="evo-CDer",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        "Get Help": "https://github.com/SpencerRaw/evo-cder/issues",
        "Report a bug": "https://github.com/SpencerRaw/evo-cder/issues/new",
        "About": "evo-CDer: Self-Evolving AI Scientist for Carbon Dots Research",
    },
)

# ══════════════════════════════════════════════════════════════
# Custom CSS — Dark theme, workspace styling
# ══════════════════════════════════════════════════════════════

st.markdown(
    """
<style>
    .stApp { background-color: #0d1117; }
    .header-bar {
        display: flex; align-items: center; justify-content: space-between;
        padding: 12px 20px;
        background: linear-gradient(135deg, #161b22, #1a2332);
        border-bottom: 1px solid #30363d;
        margin-bottom: 0;
    }
    .header-logo {
        font-family: 'SF Mono', 'Fira Code', monospace;
        font-size: 13px; line-height: 1.3; color: #4FC3F7; white-space: pre;
    }
    .status-dot { width: 8px; height: 8px; border-radius: 50%; display: inline-block; margin-right: 6px; }
    .status-dot.active { background: #4caf50; box-shadow: 0 0 6px #4caf50; }
    .status-dot.idle { background: #ff9800; }
    .status-dot.offline { background: #f44336; }

    .chat-container {
        height: 50vh; overflow-y: auto; padding: 12px;
        background: #0d1117; border: 1px solid #21262d; border-radius: 8px;
        margin-bottom: 8px;
    }
    .chat-msg { margin-bottom: 12px; padding: 10px 14px; border-radius: 8px; font-size: 14px; line-height: 1.5; }
    .chat-msg.user { background: #1a2332; border: 1px solid #1f6feb; margin-left: 20px; }
    .chat-msg.assistant { background: #0d1117; border: 1px solid #30363d; margin-right: 20px; }
    .chat-msg .role { font-size: 11px; font-weight: 600; text-transform: uppercase; letter-spacing: 0.5px; margin-bottom: 4px; }
    .chat-msg.user .role { color: #58a6ff; }
    .chat-msg.assistant .role { color: #7ee787; }

    .agent-card {
        background: #161b22; border: 1px solid #30363d; border-radius: 8px;
        padding: 12px; margin-bottom: 8px; font-size: 12px;
    }
    .agent-card.running { border-color: #4caf50; box-shadow: 0 0 8px rgba(76, 175, 80, 0.15); }
    .agent-card .agent-name { font-weight: 600; font-size: 13px; margin-bottom: 4px; }

    .terminal-output {
        background: #0d1117; color: #c9d1d9;
        font-family: 'SF Mono', 'Fira Code', monospace;
        font-size: 12px; padding: 12px; border-radius: 6px;
        border: 1px solid #30363d; height: 25vh; overflow-y: auto; white-space: pre-wrap;
    }
    .terminal-output .prompt { color: #7ee787; }
    .terminal-output .output { color: #c9d1d9; }
    .terminal-output .error { color: #f85149; }

    .file-tree {
        font-family: 'SF Mono', 'Fira Code', monospace; font-size: 12px;
        padding: 8px; background: #0d1117; border: 1px solid #30363d;
        border-radius: 6px; height: 25vh; overflow-y: auto;
    }
    .file-tree .folder { color: #58a6ff; }
    .file-tree .py { color: #7ee787; }
    .file-tree .md { color: #d2a8ff; }
    .file-tree .yaml { color: #f0883e; }

    .wf-step { display: flex; align-items: center; padding: 6px 10px; margin: 4px 0; border-radius: 4px; font-size: 12px; }
    .wf-step.done { background: rgba(76, 175, 80, 0.1); color: #7ee787; }
    .wf-step.active { background: rgba(88, 166, 255, 0.1); color: #58a6ff; border: 1px solid #1f6feb; }
    .wf-step.pending { color: #484f58; }

    .section-header {
        font-size: 11px; font-weight: 600; text-transform: uppercase;
        letter-spacing: 1px; color: #8b949e; margin-bottom: 8px;
        padding-bottom: 4px; border-bottom: 1px solid #21262d;
    }
    .cd-card {
        background: #161b22; border: 1px solid #30363d; border-radius: 6px;
        padding: 10px; margin-bottom: 6px; font-size: 12px;
    }
    .cd-card .cd-title { color: #58a6ff; font-weight: 600; }

    ::-webkit-scrollbar { width: 6px; }
    ::-webkit-scrollbar-track { background: #0d1117; }
    ::-webkit-scrollbar-thumb { background: #30363d; border-radius: 3px; }

    .stButton > button {
        background: #21262d; color: #c9d1d9; border: 1px solid #30363d;
        border-radius: 6px; font-size: 12px;
    }
    .stButton > button:hover { border-color: #58a6ff; color: #58a6ff; }
    .stTextInput > div > div > input {
        background: #0d1117; color: #c9d1d9; border: 1px solid #30363d;
    }
    .stTextInput > div > div > input:focus {
        border-color: #1f6feb; box-shadow: 0 0 0 2px rgba(31, 111, 235, 0.2);
    }
</style>
""",
    unsafe_allow_html=True,
)

# ══════════════════════════════════════════════════════════════
# Session State Initialization
# ══════════════════════════════════════════════════════════════

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Welcome to **evo-CDer** — your AI research companion for carbon dots discovery. I can help you search CD literature, generate hypotheses, design synthesis protocols, and analyze characterization data. What would you like to work on?",
            "time": datetime.now().strftime("%H:%M"),
        }
    ]

if "terminal_history" not in st.session_state:
    st.session_state.terminal_history = [
        ("prompt", "evocder> "),
        ("output", "evo-CDer v0.1.0 — workspace session started"),
        ("output", "Agent status: 3 agents online"),
        ("output", "CD Database: 534 entries loaded"),
        ("output", "Ready."),
    ]

if "workflow_step" not in st.session_state:
    st.session_state.workflow_step = 0

if "active_agents" not in st.session_state:
    st.session_state.active_agents = {
        "researcher": {"status": "idle", "task": None},
        "engineer": {"status": "idle", "task": None},
        "evolution": {"status": "idle", "task": None},
    }

# ══════════════════════════════════════════════════════════════
# Header Bar
# ══════════════════════════════════════════════════════════════

HEADER_ASCII = """ ██╗   ██╗ ██████╗   ██████╗██████╗  ███████╗██████╗
 ██║   ██║██╔═══██╗ ██╔════╝██╔══██╗ ██╔════╝██╔══██╗
 ██║   ██║██║   ██║ ██║     ██║  ██║ █████╗  ██████╔╝
 ╚██╗ ██╔╝██║   ██║ ██║     ██║  ██║ ██╔══╝  ██╔══██╗
  ╚████╔╝ ╚██████╔╝ ╚██████╗██████╔╝ ███████╗██║  ██║
   ╚═══╝   ╚═════╝   ╚═════╝╚═════╝  ╚══════╝╚═╝  ╚═╝"""

col_h1, col_h2, col_h3 = st.columns([3, 1, 2])
with col_h1:
    st.markdown(
        f'<div class="header-logo" style="color:#4FC3F7">{HEADER_ASCII}</div>',
        unsafe_allow_html=True,
    )
with col_h2:
    st.markdown(
        '<div style="padding-top:20px;font-size:12px;color:#8b949e">'
        'Self-Evolving AI Scientist<br>'
        'for <b style="color:#7ee787">Carbon Dots</b> Research<br>'
        '<span style="font-size:11px">v0.1.0</span></div>',
        unsafe_allow_html=True,
    )
with col_h3:
    r_status = st.session_state.active_agents["researcher"]["status"]
    e_status = st.session_state.active_agents["engineer"]["status"]
    ev_status = st.session_state.active_agents["evolution"]["status"]
    dot_class = {"idle": "idle", "running": "active", "error": "offline"}
    st.markdown(
        f"""<div style="padding-top:16px;font-size:12px;line-height:2">
        <span class="status-dot {dot_class.get(r_status, 'idle')}"></span> Researcher<br>
        <span class="status-dot {dot_class.get(e_status, 'idle')}"></span> Engineer<br>
        <span class="status-dot {dot_class.get(ev_status, 'idle')}"></span> Evolution Mgr
        </div>""",
        unsafe_allow_html=True,
    )

st.markdown('<hr style="margin:4px 0;border-color:#21262d">', unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
# Sidebar
# ══════════════════════════════════════════════════════════════

with st.sidebar:
    st.markdown('<div class="section-header">🔬 Workspace</div>', unsafe_allow_html=True)
    page = st.radio(
        "Navigation",
        ["💬 Chat", "📚 Literature", "💡 Hypotheses", "⚗️ Synthesis", "📊 Analysis"],
        label_visibility="collapsed",
    )
    st.markdown("---")
    st.markdown('<div class="section-header">Session</div>', unsafe_allow_html=True)
    st.caption(f"ID: {datetime.now().strftime('%Y%m%d-%H%M')}")
    st.caption("Model: claude-sonnet-4 · Provider: OpenRouter")
    col_n1, col_n2 = st.columns(2)
    with col_n1:
        if st.button("🆕 New", use_container_width=True):
            st.session_state.messages = [
                {"role": "assistant", "content": "New session started. How can I help with your carbon dots research?", "time": datetime.now().strftime("%H:%M")}
            ]
            st.rerun()
    with col_n2:
        if st.button("💾 Save", use_container_width=True):
            st.toast("Session saved", icon="✅")


# ══════════════════════════════════════════════════════════════
# Component Rendering Functions (must be defined BEFORE main content)
# ══════════════════════════════════════════════════════════════


def _render_file_tree():
    """Render a file explorer for the workspace."""
    tree = """<div class="file-tree">
<span class="folder">📁 evo-cder/</span>
<span class="folder">  ├─ 📁 src/evocder/</span>
<span class="file py">  │     ├─ 📄 __init__.py</span>
<span class="file py">  │     ├─ 📄 cli.py</span>
<span class="file py">  │     ├─ 📄 config.py</span>
<span class="file py">  │     ├─ 📄 models.py</span>
<span class="file py">  │     └─ 📄 banner.py</span>
<span class="folder">  ├─ 📁 app/</span>
<span class="file py">  │     └─ 📄 streamlit_app.py</span>
<span class="folder">  ├─ 📁 data/</span>
<span class="file md">  │     └─ 📄 nano_tumor_db.csv</span>
<span class="file md">  ├─ 📄 PLAN.md</span>
<span class="file md">  ├─ 📄 README.md</span>
<span class="file md">  ├─ 📄 README.zh-CN.md</span>
<span class="file yaml">  └─ 📄 pyproject.toml</span>
</div>"""
    st.markdown(tree, unsafe_allow_html=True)
    st.caption("534 CD papers indexed · Last updated: just now")


def _render_terminal():
    """Render a terminal output panel."""
    term_html = '<div class="terminal-output">'
    for line_type, content in st.session_state.terminal_history[-30:]:
        cls = line_type
        term_html += f'<span class="{cls}">{content}</span>\n'
    term_html += '<span class="prompt">evocder> </span><span class="output">▌</span>'
    term_html += "</div>"
    st.markdown(term_html, unsafe_allow_html=True)


def _render_workflow_tracker():
    """Scientific workflow step tracker (6 phases)."""
    steps = [
        ("Intake", "Define research question & gather context"),
        ("Plan", "Literature review & hypothesis formulation"),
        ("Execute", "Synthesis & characterization experiments"),
        ("Evaluate", "Data analysis & property validation"),
        ("Write", "Draft manuscript with results"),
        ("Verify", "Reproducibility check & peer review prep"),
    ]
    current = st.session_state.workflow_step
    for i, (title, desc) in enumerate(steps):
        if i < current:
            cls, icon = "done", "✅"
        elif i == current:
            cls, icon = "active", "🔄"
        else:
            cls, icon = "pending", "⏳"
        st.markdown(
            f"""<div class="wf-step {cls}">
            {icon} <b>{title}</b><span style="margin-left:8px;opacity:0.7">{desc}</span></div>""",
            unsafe_allow_html=True,
        )
    if current < 6:
        if st.button("▶ Advance Phase", use_container_width=True, key="advance_wf"):
            st.session_state.workflow_step = min(current + 1, 6)
            st.rerun()
    else:
        st.success("All phases complete! 🎉")


def _render_agent_panel():
    """Render multi-agent status cards."""
    agents = [
        {"id": "researcher", "name": "🔵 Researcher Agent", "desc": "Literature search & hypothesis", "model": "claude-sonnet-4"},
        {"id": "engineer", "name": "🟢 Engineer Agent", "desc": "Experiment execution & code", "model": "claude-sonnet-4"},
        {"id": "evolution", "name": "🟡 Evolution Manager", "desc": "Memory distillation & strategy", "model": "claude-haiku-4.5"},
    ]
    for agent in agents:
        state = st.session_state.active_agents[agent["id"]]
        border = "running" if state["status"] == "running" else ""
        status_emoji = {"idle": "⏸️", "running": "⚡", "error": "❌"}
        st.markdown(
            f"""<div class="agent-card {border}">
            <div class="agent-name">{agent['name']}</div>
            <div style="color:#8b949e;margin:4px 0;font-size:11px">{agent['desc']}</div>
            <div style="display:flex;justify-content:space-between;font-size:10px;color:#484f58">
                <span>{status_emoji.get(state['status'], '⏸️')} {state['status'].upper()}</span>
                <span>{agent['model']}</span></div></div>""",
            unsafe_allow_html=True,
        )


def _render_cd_knowledge():
    """Quick-access CD knowledge cards."""
    cards = [
        {"title": "PDA-CDs (Liu 2024, AFM)", "props": "QY: 97.2% · λem: 445 nm", "tag": "High QY"},
        {"title": "N,S-CDs (Wang 2023, ACS Nano)", "props": "QY: 89% · λem: 520 nm", "tag": "NIR"},
        {"title": "Nano-Tumor DB", "props": "534 entries · 9 domains", "tag": "Database"},
    ]
    for card in cards:
        st.markdown(
            f"""<div class="cd-card">
            <div class="cd-title">{card['title']}</div>
            <div style="font-size:11px;color:#8b949e">{card['props']}</div>
            <span style="font-size:10px;background:#1f6feb22;color:#58a6ff;padding:2px 6px;border-radius:3px">{card['tag']}</span></div>""",
            unsafe_allow_html=True,
        )


def _render_literature_page():
    """Full-page literature search."""
    st.markdown('<div class="section-header">📚 Carbon Dots Literature Search</div>', unsafe_allow_html=True)
    col1, col2, col3 = st.columns([3, 1, 1])
    with col1:
        query = st.text_input("Search", placeholder="e.g., N-doped CDs high quantum yield hydrothermal", label_visibility="collapsed", key="lit_query")
    with col2:
        st.selectbox("Domain", ["All", "Bioimaging", "Phototherapy", "Sensing", "LED", "Catalysis"], key="lit_domain")
    with col3:
        st.selectbox("Sort", ["Relevance", "Date", "Citations", "QY"], key="lit_sort")

    if query:
        papers = [
            {"title": "Polydopamine-derived carbon dots with 97.2% PLQY", "journal": "Adv. Funct. Mater.", "year": 2024, "qy": 97.2, "em": "445 nm", "prec": "Dopamine", "method": "Hydrothermal"},
            {"title": "N,S co-doped CDs for NIR bioimaging", "journal": "ACS Nano", "year": 2023, "qy": 89.0, "em": "680 nm", "prec": "CA + L-cysteine", "method": "Microwave"},
            {"title": "TCM-derived CDs for tumor-targeted imaging", "journal": "Nano Research", "year": 2024, "qy": 45.3, "em": "520 nm", "prec": "Gardenia extract", "method": "Hydrothermal"},
        ]
        for p in papers:
            with st.container():
                c1, c2 = st.columns([4, 1])
                with c1:
                    st.markdown(f"**{p['title']}**")
                    st.caption(f"{p['journal']} · {p['year']} · {p['method']}")
                with c2:
                    st.metric("QY", f"{p['qy']}%")
                    st.caption(f"λem: {p['em']}")
                st.caption(f"🧪 {p['prec']}")
                st.divider()
    else:
        st.info("Enter a search query to find carbon dots literature (534+ indexed papers).")


def _render_hypothesis_page():
    """Full-page hypothesis generator."""
    st.markdown('<div class="section-header">💡 Hypothesis Generator</div>', unsafe_allow_html=True)
    col1, col2 = st.columns([2, 1])
    with col1:
        st.text_area("Research context", placeholder="Describe the research gap...\n\ne.g., Can we synthesize CDs from unused biomass precursors with tumor-targeting specificity?", height=120, key="hyp_ctx")
        ca, cb, cc = st.columns(3)
        with ca:
            st.selectbox("Application", ["Bioimaging", "Phototherapy", "Drug Delivery", "Sensing", "LED"], key="hyp_app")
        with cb:
            st.selectbox("Novelty", ["High (risky)", "Moderate", "Conservative"], key="hyp_novel")
        with cc:
            st.selectbox("Constraint", ["High QY only", "NIR emission", "Low toxicity", "Cheap precursors"], key="hyp_const")

        if st.button("🚀 Generate Hypotheses", type="primary", use_container_width=True, key="hyp_btn"):
            st.session_state.active_agents["researcher"]["status"] = "running"
            with st.spinner("Researcher Agent generating hypotheses..."):
                time.sleep(1.5)
            st.session_state.active_agents["researcher"]["status"] = "idle"

            hypotheses = [
                {"statement": "Lignin-derived N-doped CDs exhibit mitochondria-targeted photothermal effect via surface quinone groups", "rationale": "Lignin's polyphenol structure provides intrinsic quinone moieties that generate ROS upon NIR irradiation.", "novelty": 0.87, "feasibility": 0.72},
                {"statement": "Co-encapsulation of CDs with DOX in ZIF-8 enables pH-responsive dual-modal therapy", "rationale": "ZIF-8 dissolves at tumor pH, releasing CDs and DOX simultaneously with fluorescence tracking.", "novelty": 0.78, "feasibility": 0.65},
                {"statement": "ML-guided discovery of ternary precursor combinations for ultra-high QY CDs", "rationale": "Bayesian optimization over 500+ precursor combinations identifies synergistic systems with QY > 95%.", "novelty": 0.91, "feasibility": 0.58},
            ]
            for h in hypotheses:
                with st.container():
                    st.markdown(f"### {h['statement']}")
                    st.caption(h["rationale"])
                    cn, cf = st.columns(2)
                    with cn:
                        st.metric("Novelty", f"{h['novelty']:.0%}")
                    with cf:
                        st.metric("Feasibility", f"{h['feasibility']:.0%}")
                    st.progress(h["novelty"], text="Novelty Score")
                    st.divider()

    with col2:
        st.markdown('<div class="section-header">🧠 Idea Memory</div>', unsafe_allow_html=True)
        memories = [
            ("✓", "N,S co-doping enhances QY in polar solvents", "#7ee787"),
            ("✓", "Plant-derived CDs show intrinsic bioactivity", "#7ee787"),
            ("✗", "Rare-earth doping: no PL enhancement", "#f85149"),
            ("✓", "Microwave synthesis reduces time 10x", "#7ee787"),
            ("?", "Aggregation-induced emission: unclear mechanism", "#d29922"),
        ]
        for prefix, text, color in memories:
            st.markdown(f'<span style="color:{color};font-size:12px">{prefix} {text}</span>', unsafe_allow_html=True)


def _render_synthesis_page():
    """Synthesis protocol designer."""
    st.markdown('<div class="section-header">⚗️ Synthesis Protocol Designer</div>', unsafe_allow_html=True)
    col1, col2 = st.columns([3, 2])
    with col1:
        st.subheader("Protocol Parameters")
        ca, cb, cc = st.columns(3)
        with ca:
            method = st.selectbox("Method", ["Hydrothermal", "Microwave", "Solvothermal", "Pyrolysis", "Electrochemical"], key="syn_method")
        with cb:
            temp = st.number_input("Temperature (°C)", 100, 300, 180, key="syn_temp")
        with cc:
            duration = st.number_input("Duration (min)", 10, 1440, 240, key="syn_dur")

        st.markdown("**Precursors**")
        pc = st.columns(4)
        with pc[0]:
            p1 = st.text_input("Precursor 1", "Citric acid", key="syn_p1")
        with pc[1]:
            p1_mass = st.number_input("Mass 1 (g)", 0.1, 10.0, 1.0, key="syn_m1")
        with pc[2]:
            p2 = st.text_input("Precursor 2", "Urea", key="syn_p2")
        with pc[3]:
            p2_mass = st.number_input("Mass 2 (g)", 0.1, 10.0, 2.0, key="syn_m2")

        st.multiselect("Purification", ["Dialysis (1 kDa)", "Centrifugation", "Column chromatography", "Lyophilization"], default=["Dialysis (1 kDa)", "Lyophilization"], key="syn_pur")

        if st.button("⚗️ Generate Protocol", type="primary", use_container_width=True, key="syn_btn"):
            st.session_state.active_agents["engineer"]["status"] = "running"
            with st.spinner("Engineer Agent designing protocol..."):
                time.sleep(1.5)
            st.session_state.active_agents["engineer"]["status"] = "idle"
            st.success("Protocol generated!")
            st.code(
                f"""# Carbon Dots Synthesis Protocol — {datetime.now().strftime('%Y-%m-%d %H:%M')}
METHOD: {method}  |  TEMP: {temp}°C  |  DURATION: {duration} min
PRECURSORS: {p1} ({p1_mass}g) + {p2} ({p2_mass}g) in 30mL DI water

PROCEDURE:
1. Dissolve precursors in 30 mL DI water → Teflon autoclave (50 mL)
2. Heat at {temp}°C for {duration} min → cool naturally
3. Dialyze (1 kDa MWCO, 24h) → Lyophilize

PREDICTED: QY 45-65% | λem ~450 nm | Size 3-5 nm | Surface: -OH, -COOH, -NH2""",
                language="text",
            )

    with col2:
        st.markdown('<div class="section-header">📋 History</div>', unsafe_allow_html=True)
        for method_p, prec, cond, result in [
            ("Hydrothermal", "CA+Urea", "180°C/4h", "QY: 57%"),
            ("Microwave", "CA+Cysteine", "150°C/10min", "QY: 89%"),
            ("Solvothermal", "PDA+EDA", "200°C/6h", "QY: 97%"),
        ]:
            st.markdown(
                f"""<div class="cd-card">
                <span style="color:#58a6ff">{method_p}</span> · {prec}<br>
                <span style="font-size:11px;color:#8b949e">{cond} → {result}</span></div>""",
                unsafe_allow_html=True,
            )


def _render_analysis_page():
    """Characterization data analysis page."""
    st.markdown('<div class="section-header">📊 Characterization Analysis</div>', unsafe_allow_html=True)
    tab1, tab2, tab3 = st.tabs(["UV-Vis / PL", "TEM", "XPS / FTIR"])
    with tab1:
        col1, col2 = st.columns(2)
        with col1:
            st.file_uploader("UV-Vis spectrum (CSV)", type=["csv"], key="uv_upload")
            st.number_input("Absorption peak (nm)", 200, 800, 350, key="abs_peak")
        with col2:
            st.file_uploader("PL spectrum (CSV)", type=["csv"], key="pl_upload")
            st.number_input("Emission peak (nm)", 300, 900, 445, key="em_peak")
        st.line_chart({"Absorbance": [0.1, 0.3, 0.8, 0.5, 0.2, 0.05], "PL Intensity": [0.02, 0.1, 0.3, 0.7, 0.9, 0.6]}, height=200)
        st.caption("Simulated spectra — real data upload in Phase 3")
    with tab2:
        st.file_uploader("TEM image", type=["png", "jpg", "tif"], key="tem_upload")
        st.metric("Mean particle size", "4.2 ± 0.8 nm")
        st.caption("Automated size distribution via ImageJ integration coming in Phase 3")
    with tab3:
        st.file_uploader("XPS survey (CSV)", type=["csv"], key="xps_upload")
        c1, c2, c3 = st.columns(3)
        with c1:
            st.metric("C 1s", "62.3%")
        with c2:
            st.metric("O 1s", "28.7%")
        with c3:
            st.metric("N 1s", "9.0%")
        st.caption("Peak deconvolution engine coming in Phase 3")


def _simulate_response(user_input: str) -> str:
    """Simulate agent response (demo). Phase 2 replaces with real LLM."""
    lower = user_input.lower()
    if any(w in lower for w in ["cd", "carbon dot", "carbon dots", "碳点"]):
        if any(w in lower for w in ["qy", "quantum yield", "量子产率"]):
            return (
                "**High-QY Carbon Dots — Literature Analysis**\n\n"
                "Based on 534 indexed CD papers, top high-QY precursors:\n\n"
                "1. **Polydopamine (PDA)** — hydrothermal 200°C/6h → QY 97.2%\n"
                "   Liu et al., *Adv. Funct. Mater.*, 2024\n"
                "   Mechanism: crosslink-enhanced emission\n\n"
                "2. **CA + L-cysteine** — microwave 150°C/10min → QY 89%\n"
                "   Wang et al., *ACS Nano*, 2023\n"
                "   Mechanism: N,S co-doping surface traps\n\n"
                "3. **CA + EDA** — hydrothermal 180°C/5h → QY 80%\n"
                "   Classic N-CDs recipe\n\n"
                "**Recommendation:** PDA-derived CDs with targeted surface modifications for tumor imaging.\n"
                "Would you like me to generate a detailed synthesis protocol?"
            )
        return (
            "**Carbon Dots Research Assistant**\n\n"
            "I can help with:\n"
            "- 📚 Literature search — find papers by precursor, property, application\n"
            "- 💡 Hypothesis generation — propose novel CD research directions\n"
            "- ⚗️ Synthesis design — generate optimized protocols\n"
            "- 📊 Characterization analysis — UV-Vis, PL, TEM, XPS\n\n"
            "What aspect of carbon dots are you interested in?"
        )
    if any(w in lower for w in ["synthesis", "protocol", "合成"]):
        return (
            "**Synthesis Protocol**\n\n"
            "```\nPRECURSORS: Citric acid (1g) + Urea (2g)\nSOLVENT: 30 mL DI water\nMETHOD: Hydrothermal\nTEMP: 180°C | DURATION: 4h\nPOST: Dialysis (1 kDa) + Lyophilization\nEXPECTED QY: 45-60% | λem: ~445 nm\n```\n\n"
            "This is the most reproducible CD protocol in the literature. Want me to optimize for a specific property?"
        )
    return (
        "I'm **evo-CDer** — your AI research companion for carbon dots.\n\n"
        "What would you like to explore? Try:\n"
        "- High-QY CD precursors\n"
        "- NIR-emitting CDs for bioimaging\n"
        "- CD synthesis optimization\n"
        "- Tumor-targeted CD design"
    )


# ══════════════════════════════════════════════════════════════
# Main Content — Rendered after all functions are defined
# ══════════════════════════════════════════════════════════════

if page == "💬 Chat":
    left, center, right = st.columns([4, 4, 3])

    # ── LEFT: Chat Panel ─────────────────────────────────
    with left:
        st.markdown('<div class="section-header">💬 Agent Chat</div>', unsafe_allow_html=True)

        chat_html = '<div class="chat-container">'
        for msg in st.session_state.messages:
            role_class = msg["role"]
            role_label = "YOU" if role_class == "user" else "ASSISTANT"
            chat_html += f"""<div class="chat-msg {role_class}">
                <div class="role">{role_label} · {msg['time']}</div>
                {msg['content']}</div>"""
        chat_html += "</div>"
        st.markdown(chat_html, unsafe_allow_html=True)

        with st.container():
            col_inp, col_btn = st.columns([5, 1])
            with col_inp:
                user_input = st.text_input("Message", placeholder="Ask about carbon dots research...", label_visibility="collapsed", key="chat_input")
            with col_btn:
                send = st.button("⏎", use_container_width=True, key="send_btn")

            if send and user_input:
                now = datetime.now().strftime("%H:%M")
                st.session_state.messages.append({"role": "user", "content": user_input, "time": now})
                st.session_state.active_agents["researcher"]["status"] = "running"
                st.session_state.active_agents["researcher"]["task"] = user_input[:50]
                response = _simulate_response(user_input)
                st.session_state.messages.append({"role": "assistant", "content": response, "time": now})
                st.session_state.active_agents["researcher"]["status"] = "idle"
                st.session_state.active_agents["researcher"]["task"] = None
                st.rerun()

    # ── CENTER: Workspace Panel ──────────────────────────
    with center:
        st.markdown('<div class="section-header">📂 Workspace</div>', unsafe_allow_html=True)
        ws_tab1, ws_tab2, ws_tab3 = st.tabs(["📁 Files", "⬛ Terminal", "🔄 Workflow"])
        with ws_tab1:
            _render_file_tree()
        with ws_tab2:
            _render_terminal()
        with ws_tab3:
            _render_workflow_tracker()

    # ── RIGHT: Agent Panel ───────────────────────────────
    with right:
        st.markdown('<div class="section-header">🤖 Agents</div>', unsafe_allow_html=True)
        _render_agent_panel()
        st.markdown('<div class="section-header" style="margin-top:16px">🧬 CD Knowledge</div>', unsafe_allow_html=True)
        _render_cd_knowledge()

elif page == "📚 Literature":
    _render_literature_page()

elif page == "💡 Hypotheses":
    _render_hypothesis_page()

elif page == "⚗️ Synthesis":
    _render_synthesis_page()

elif page == "📊 Analysis":
    _render_analysis_page()
