"""
Streamlit WebUI for evo-CDer.

Multi-page dashboard for carbon dots research workflow:
- Literature search & browse
- Hypothesis generation
- Synthesis protocol design
- Characterization data analysis
- Experiment tracking
"""

import streamlit as st

st.set_page_config(
    page_title="evo-CDer",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Sidebar ──────────────────────────────────────────
with st.sidebar:
    st.title("🔬 evo-CDer")
    st.caption("Self-Evolving AI Scientist for Carbon Dots")

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "🏠 Dashboard",
            "📚 Literature Search",
            "💡 Hypothesis Generator",
            "🧪 Synthesis Protocols",
            "📊 Characterization",
            "⚙️ Settings",
        ],
    )

    st.divider()
    st.caption(f"v0.1.0-alpha")
    st.caption("Built with ❤️ for CD researchers")

# ── Main Content ─────────────────────────────────────

if page == "🏠 Dashboard":
    st.title("evo-CDer Dashboard")
    st.markdown("""
    Welcome to **evo-CDer** — your AI research companion for carbon dots discovery.

    Built on the EvoScientist architecture and specialized for carbon dots research,
    evo-CDer combines literature mining, hypothesis generation, synthesis design,
    and characterization analysis into one self-evolving system.
    """)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(label="📄 CD Papers Indexed", value="534+", delta="from Nano-Tumor DB")
        st.metric(label="🧪 Synthesis Methods", value="7", delta="hydrothermal, microwave...")

    with col2:
        st.metric(label="💡 Hypotheses Generated", value="—", delta="Phase 2")
        st.metric(label="📊 Characterization Types", value="8", delta="TEM, XPS, FTIR, PL...")

    with col3:
        st.metric(label="🔬 CD Materials Cataloged", value="50+", delta="and growing")
        st.metric(label="🤖 Agent Status", value="Idle", delta="ready")

    st.divider()

    st.subheader("Quick Start")
    st.markdown("""
    1. **Literature Search** — Find papers by keyword, property, or application
    2. **Generate Hypotheses** — Let the AI propose novel CD research directions
    3. **Design Synthesis** — Get protocol suggestions with predicted properties
    4. **Analyze Data** — Upload characterization data for automated analysis
    """)

    st.info("🚧 This is an alpha scaffold. Full agent loop coming in Phase 2.")

elif page == "📚 Literature Search":
    st.title("Literature Search")
    st.markdown("Search the carbon dots literature database.")

    col1, col2 = st.columns([3, 1])
    with col1:
        query = st.text_input("Search query", placeholder="e.g., N-doped carbon dots photoluminescence")
    with col2:
        st.selectbox("Field", ["All", "Title", "Abstract", "Precursors", "Properties"])

    st.divider()

    if query:
        st.info("🔍 Literature search engine coming in Phase 2. Will integrate Tavily + CD database.")
    else:
        st.info("Enter a search query above to find CD papers.")

elif page == "💡 Hypothesis Generator":
    st.title("Hypothesis Generator")
    st.markdown("Generate novel carbon dots research hypotheses based on literature analysis.")

    st.text_area(
        "Research context / idea seed",
        placeholder="e.g., Can we use traditional Chinese medicine herbs as CD precursors for tumor-targeted imaging?",
        height=100,
    )

    col1, col2 = st.columns(2)
    with col1:
        st.selectbox("Target application", ["Bioimaging", "Phototherapy", "Sensing", "LED", "Photocatalysis", "Other"])
    with col2:
        st.selectbox("Novelty preference", ["High (risky)", "Moderate", "Conservative (incremental)"])

    st.button("🚀 Generate Hypotheses", type="primary", disabled=True, help="Coming in Phase 2")

    st.info("💡 Hypothesis generation engine coming in Phase 2. Will implement idea tree search with CD domain constraints.")

elif page == "🧪 Synthesis Protocols":
    st.title("Synthesis Protocols")
    st.markdown("Design and optimize carbon dots synthesis protocols.")

    col1, col2, col3 = st.columns(3)
    with col1:
        st.selectbox("Synthesis method", ["Hydrothermal", "Microwave", "Solvothermal", "Pyrolysis", "Electrochemical"])
    with col2:
        st.text_input("Target QY (%)", placeholder="e.g., > 50")
    with col3:
        st.text_input("Target emission (nm)", placeholder="e.g., 450")

    st.divider()
    st.info("🧪 Protocol generation engine coming in Phase 3. Will use CD knowledge graph + literature patterns.")

elif page == "📊 Characterization":
    st.title("Characterization Analysis")
    st.markdown("Upload and analyze carbon dots characterization data.")

    tab1, tab2, tab3 = st.tabs(["UV-Vis / PL", "TEM / Size", "XPS / FTIR"])

    with tab1:
        st.file_uploader("Upload UV-Vis / PL data (CSV)", type=["csv"], disabled=True)
        st.caption("Auto peak detection, QY calculation, and mechanism inference coming in Phase 3.")

    with tab2:
        st.file_uploader("Upload TEM image", type=["png", "jpg", "tif"], disabled=True)
        st.caption("Automated particle size distribution analysis coming in Phase 3.")

    with tab3:
        st.file_uploader("Upload XPS / FTIR data", type=["csv", "txt"], disabled=True)
        st.caption("Peak deconvolution and surface group identification coming in Phase 3.")

elif page == "⚙️ Settings":
    st.title("Settings")
    st.markdown("Configure evo-CDer.")

    st.subheader("LLM Provider")
    st.selectbox("Provider", ["OpenRouter", "Anthropic", "OpenAI", "DeepSeek", "Google", "Local"])
    st.text_input("Model", value="anthropic/claude-sonnet-4")
    st.text_input("API Key", type="password")

    st.subheader("Literature Search")
    st.selectbox("Search Engine", ["Tavily", "Semantic Scholar", "PubMed", "Custom"])
    st.text_input("CD Database Path", placeholder="/path/to/nano-tumor-db")

    st.subheader("Behavior")
    st.checkbox("Verbose output")
    st.checkbox("Auto-approve actions")

    st.button("💾 Save Configuration", type="primary")
