# PLAN.md — evo-CDer

> **Tagline:** Self-Evolving AI Scientist for Carbon Dots Research
> **Status:** Phase 1 — Scaffold (CLI + WebUI skeleton)
> **Stack:** Python 3.11+ / Rich / Typer / Streamlit / Pydantic

---

## Thesis

**Why evo-CDer should exist:**

Carbon dots (CDs) are one of the fastest-growing nanomaterials — 10,000+ papers published, applications spanning bioimaging, phototherapy, sensing, LEDs, and catalysis. Yet the research pipeline remains deeply inefficient:

1. **Literature is siloed.** CD papers describe synthesis-structure-property relationships in free text. No structured database connects precursors → QY → emission peak → application.
2. **Hypothesis generation is trial-and-error.** Researchers pick precursors based on intuition and incremental analogies, missing cross-paper patterns that could suggest high-QY combinations.
3. **Physical mechanism understanding lags behind synthesis.** The photoluminescence origin debate (surface state vs. carbon core vs. molecular state) remains unresolved because no system systematically links characterization data to mechanism hypotheses.
4. **Experimental protocols are not reusable.** Two labs using the same precursors often get different results because protocols lack machine-readable standardization.

EvoScientist (Lyu et al., 2026) demonstrated that self-evolving multi-agent systems can outperform static pipelines on AI/ML research tasks. But it's domain-agnostic — it knows nothing about carbon dots, cannot parse CD-specific data, and cannot run physical simulations.

**evo-CDer** fills this gap: a domain-specialized AI scientist that encodes CD knowledge as structured data, generates hypotheses grounded in physical constraints, and continuously improves from experimental outcomes.

## Core Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    evo-CDer Core                          │
│                                                           │
│  ┌─────────┐  ┌──────────────┐  ┌────────────────────┐  │
│  │  CD      │  │  Hypothesis  │  │  Physical          │  │
│  │  KB      │◄─┤  Generator   ├─►│  Simulation        │  │
│  │  (Graph) │  │  (Tree Search│  │  (DFT/MD/PyMOL)   │  │
│  └────┬─────┘  └──────┬───────┘  └────────┬───────────┘  │
│       │               │                   │              │
│  ┌────┴───────────────┴───────────────────┴──────────┐  │
│  │              Evolution Manager                     │  │
│  │  Ideation Memory + Experimentation Memory          │  │
│  └────────────────────────────────────────────────────┘  │
│                                                           │
│  Interfaces: CLI (Rich/TUI) / WebUI (Streamlit) / Mobile  │
└─────────────────────────────────────────────────────────┘
```

### Three agent roles (inherited from EvoScientist, specialized for CD):

| Agent | Generic Role | CD-Specific Role |
|-------|-------------|------------------|
| **Researcher Agent** | Idea generation via tree search | CD hypothesis generation constrained by precursor chemistry, optical physics, synthesis feasibility |
| **Engineer Agent** | Experiment code gen + exec | Synthesis protocol generation, characterization data analysis, DFT/MD job submission |
| **Evolution Manager** | Memory distillation | CD knowledge graph updates, structure-property relationship mining, failed-experiment logging |

### Two persistent memories (CD-specialized):

1. **Ideation Memory:** Summaries of promising CD research directions (e.g., "N,S co-doped CDs show enhanced QY in polar solvents") + failed directions ("rare-earth doping of CDs showed no PL enhancement")
2. **Experimentation Memory:** Successful synthesis protocols (precursor ratios, temperatures, times), characterization workflows, and DFT calculation settings

## Competitive Landscape

| System | Domain | CD Knowledge | Physical Sim | Structured Data | Self-Evolving |
|--------|--------|-------------|--------------|-----------------|---------------|
| **EvoScientist** | AI/ML general | ❌ | ❌ | ❌ Text-only | ✅ |
| **AI Scientist v2** | ML general | ❌ | ❌ | ❌ | ❌ |
| **Virtual Scientist** | ML general | ❌ | ❌ | ❌ | ❌ |
| **CD Foundation Model** | Carbon dots | ✅ Literature | ❌ | ✅ VLM fine-tuned | ❌ |
| **evo-CDer** | Carbon dots | ✅ Deep domain | ✅ DFT/MD | ✅ Knowledge graph | ✅ |

**Key differentiator:** evo-CDer is the first system that combines domain-structured CD knowledge, physical simulation, AND self-evolution.

## MVP Scope (Phase 1 — Current)

- [x] CLI framework with Rich ASCII art startup banner
- [x] Configuration system (YAML + env vars)
- [x] CD domain data models (Pydantic: CarbonDot, SynthesisProtocol, OpticalProperties, etc.)
- [x] `evocder onboard` interactive setup wizard
- [x] `evocder config` view/modify
- [x] `evocder doctor` dependency check
- [x] Streamlit WebUI skeleton (6 pages)
- [ ] CD literature database integration (Nano-Tumor DB → Phase 2)
- [ ] Agent loop with LLM provider integration (Phase 2)
- [ ] Hypothesis generation engine (Phase 2)
- [ ] Physical simulation integration (Phase 3)

## Roadmap

### Phase 1: Scaffold ✅
CLI + config + data models + WebUI skeleton

### Phase 2: Core Agent Loop
- LLM provider integration (OpenRouter, Anthropic, DeepSeek)
- CD literature search engine (Tavily + Nano-Tumor DB)
- Basic hypothesis generation (structure-property prediction)
- Interactive chat mode in CLI
- Tool system (web_search, read_paper, query_cd_db)

### Phase 3: Physical + Experimental
- DFT job submission interface (Gaussian/ORCA)
- MD simulation interface (GROMACS)
- Synthesis protocol generation
- Characterization data parsing (UV-Vis, PL, TEM, XPS)
- CD knowledge graph construction

### Phase 4: Web + Mobile
- Full Streamlit dashboard
- Telegram/WeChat bot integration
- Real-time experiment monitoring
- Multi-user collaboration

### Phase 5: Self-Evolution
- Evolution Manager agent
- Cross-paper pattern mining
- Experiment-simulation feedback loop
- Automatic skill creation from successful workflows

## Risks & Mitigations

| Risk | Impact | Mitigation |
|------|--------|------------|
| CD knowledge graph construction is slow | Medium | Start with Nano-Tumor DB (534 entries); use LLM-assisted extraction for new papers |
| Physical simulation is computationally expensive | High | Tiered approach: cheap force-field MD first, DFT only for promising candidates |
| Domain is too narrow for community adoption | Medium | Design extensible knowledge graph schema; other nanomaterial domains can plug in |
| EvoScientist's benchmarks don't apply to CD domain | Medium | Create CD-specific benchmarks (novelty + synthesis feasibility + property prediction accuracy) |

## Why Now

1. **CD literature has reached critical mass** — enough papers to train on, enough patterns to mine
2. **LLMs are good enough** — Claude 4 / GPT-5 can reason about chemical synthesis with high accuracy
3. **EvoScientist proved the architecture works** — domain specialization is the logical next step
4. **No CD-specific AI scientist exists** — first-mover advantage in a rapidly growing field
5. **Your unique position** — access to CD domain expertise (Qu group, Yuan group, Yang group), Nano-Tumor DB, and AI4S infrastructure

## Inspirations

- **EvoScientist** (Lyu et al., 2026) — multi-agent self-evolving framework
- **AI Scientist v2** (Lu et al., 2024) — end-to-end paper generation
- **CD Foundation Model** (SpencerRaw) — VLM fine-tuned on CD literature
- **Sakana AI Scientist** — the original "AI does science" vision
- **Materials Graph Networks** (DeepMind) — structure-property prediction

---

*This PLAN.md evolves with the project. Last updated: 2026-06-23.*
