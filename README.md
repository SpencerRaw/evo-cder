<div align="center">
  <pre>
 ███████╗██╗   ██╗ ██████╗       ██████╗██████╗ ███████╗██████╗
 ██╔════╝██║   ██║██╔═══██╗     ██╔════╝██╔══██╗██╔════╝██╔══██╗
 █████╗  ██║   ██║██║   ██║     ██║     ██║  ██║█████╗  ██████╔╝
 ██╔══╝  ╚██╗ ██╔╝██║   ██║     ██║     ██║  ██║██╔══╝  ██╔══██╗
 ███████╗ ╚████╔╝ ╚██████╔╝     ╚██████╗██████╔╝███████╗██║  ██║
 ╚══════╝  ╚═══╝   ╚═════╝       ╚═════╝╚═════╝ ╚══════╝╚═╝  ╚═╝
  </pre>
  <h3>Self-Evolving AI Scientist for Carbon Dots Research</h3>
  <p>
    <a href="https://pypi.org/project/evo-cder/"><img src="https://img.shields.io/badge/pypi-v0.1.0-blue" alt="PyPI"></a>
    <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-green" alt="License MIT"></a>
    <a href="https://www.python.org/downloads/"><img src="https://img.shields.io/badge/python-3.11+-blue" alt="Python 3.11+"></a>
  </p>
</div>

---

**English | [简体中文](./README.zh-CN.md)**

**evo-CDer** is a self-evolving AI scientist specialized for carbon dots (CD) research. Built on the multi-agent architecture proven by [EvoScientist](https://github.com/EvoScientist/EvoScientist), it adds deep domain knowledge — structured CD literature, synthesis-structure-property relationships, and physical simulation integration — enabling autonomous hypothesis generation, experiment design, and continuous improvement from research outcomes.

## ✨ Features

- **🔬 CD Domain Specialization** — Structured knowledge of precursors, synthesis methods, optical properties, and biological applications
- **🤖 Multi-Agent Architecture** — Researcher, Engineer, and Evolution Manager agents working in concert
- **🧠 CD Knowledge Graph** — Structure-property relationships encoded as queryable graph data
- **⚗️ Physical Simulation** — DFT/MD job submission interfaces for mechanism validation
- **📚 Literature Engine** — Integrated CD paper database with structured field extraction
- **🖥️ Multi-Surface** — CLI (Rich/TUI), WebUI (Streamlit), and messaging (Telegram/WeChat)
- **🔄 Self-Evolving** — Learns from every experiment, distilling successes and failures into reusable strategies

> 🚧 **Phase 1 Scaffold** — CLI framework, config system, data models, and WebUI skeleton are live. Full agent loop coming in Phase 2.

## 📦 Installation

Requires **Python 3.11+**.

```bash
# Install from PyPI (coming soon)
pip install evo-cder

# Or install with WebUI support
pip install "evo-cder[webui]"

# Development install
git clone https://github.com/SpencerRaw/evo-cder.git
cd evo-cder
pip install -e ".[dev]"
```

## ⚡ Quick Start

```bash
# Interactive setup wizard
evocder onboard

# Show version and banner
evocder --version

# Check system dependencies
evocder doctor

# View / modify config
evocder config
evocder config set llm.model deepseek-chat

# Launch Streamlit WebUI
evocder --ui webui

# Single-shot query (Phase 2)
evocder -q "What are the best precursors for high-QY N-doped CDs?"
```

## 🏗️ Architecture

```
evo-cder/
├── src/evocder/          # Core engine
│   ├── cli.py            # CLI entry point (Typer + Rich)
│   ├── config.py         # Configuration system
│   ├── models.py         # CD domain data models (Pydantic)
│   └── banner.py         # ASCII art startup banner
├── app/
│   └── streamlit_app.py  # WebUI (6-page dashboard)
├── data/                 # Local database storage
├── tests/                # Test suite
├── PLAN.md              # Full project plan & roadmap
└── README.md
```

## 🎯 Roadmap

| Phase | Status | Deliverables |
|-------|--------|-------------|
| **Phase 1: Scaffold** | ✅ Done | CLI, config, data models, WebUI skeleton |
| **Phase 2: Core Agent** | 🚧 Planned | LLM integration, CD lit search, hypothesis gen |
| **Phase 3: Physical** | 📋 Planned | DFT/MD interfaces, synthesis protocols, characterization |
| **Phase 4: Web+Mobile** | 📋 Planned | Full Streamlit dashboard, Telegram/WeChat bot |
| **Phase 5: Self-Evolution** | 📋 Planned | Evolution Manager, cross-paper mining, feedback loop |

See [PLAN.md](./PLAN.md) for the full roadmap, competitive analysis, and architectural decisions.

## 🤝 Contributing

Contributions welcome! evo-CDer is designed to be extended — whether you work on carbon dots, other nanomaterials, or AI-driven scientific discovery.

```bash
git clone https://github.com/SpencerRaw/evo-cder.git
cd evo-cder
pip install -e ".[dev]"
pytest tests/ -v
```

## 📝 Citation

```bibtex
@software{evo-cder2026,
  author = {Yiwei Xu},
  title = {evo-CDer: Self-Evolving AI Scientist for Carbon Dots Research},
  year = {2026},
  url = {https://github.com/SpencerRaw/evo-cder}
}
```

Inspired by [EvoScientist](https://github.com/EvoScientist/EvoScientist) (Lyu et al., 2026).

## 📄 License

MIT © 2026 Yiwei Xu
