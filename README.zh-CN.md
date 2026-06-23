<div align="center">
  <pre>
 ███████╗██╗   ██╗ ██████╗       ██████╗██████╗ ███████╗██████╗
 ██╔════╝██║   ██║██╔═══██╗     ██╔════╝██╔══██╗██╔════╝██╔══██╗
 █████╗  ██║   ██║██║   ██║     ██║     ██║  ██║█████╗  ██████╔╝
 ██╔══╝  ╚██╗ ██╔╝██║   ██║     ██║     ██║  ██║██╔══╝  ██╔══██╗
 ███████╗ ╚████╔╝ ╚██████╔╝     ╚██████╗██████╔╝███████╗██║  ██║
 ╚══════╝  ╚═══╝   ╚═════╝       ╚═════╝╚═════╝ ╚══════╝╚═╝  ╚═╝
  </pre>
  <h3>碳点领域的自进化 AI 科学家</h3>
  <p>
    <a href="https://pypi.org/project/evo-cder/"><img src="https://img.shields.io/badge/pypi-v0.1.0-blue" alt="PyPI"></a>
    <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-green" alt="License MIT"></a>
    <a href="https://www.python.org/downloads/"><img src="https://img.shields.io/badge/python-3.11+-blue" alt="Python 3.11+"></a>
  </p>
</div>

---

**[English](./README.md) | 简体中文**

**evo-CDer**（evo-碳点人）是一个面向碳点（Carbon Dots）研究的自进化 AI 科学家。基于 [EvoScientist](https://github.com/EvoScientist/EvoScientist) 验证的多智能体架构，增加了碳点领域深度知识——结构化文献、合成-结构-性质关系、物理模拟接口——实现自主假设生成、实验设计和从研究结果中持续进化。

## ✨ 特性

- **🔬 碳点领域特化** — 结构化前驱体、合成方法、光学性质、生物应用知识
- **🤖 多智能体架构** — 研究员、工程师、进化管理器三大 Agent 协同工作
- **🧠 碳点知识图谱** — 结构-性质关系编码为可查询图数据
- **⚗️ 物理模拟** — DFT/MD 作业提交接口，验证光物理机制
- **📚 文献引擎** — 集成碳点论文数据库，结构化字段提取
- **🖥️ 多端覆盖** — CLI（Rich/TUI）、WebUI（Streamlit）、消息通道（Telegram/微信）
- **🔄 自进化** — 从每次实验中学习，将成功与失败蒸馏为可复用策略

> 🚧 **Phase 1 脚手架** — CLI 框架、配置系统、数据模型、WebUI 骨架已完成。Agent 环路将在 Phase 2 实现。

## 📦 安装

需要 **Python 3.11+**。

```bash
# PyPI 安装（即将上线）
pip install evo-cder

# 含 WebUI
pip install "evo-cder[webui]"

# 开发安装
git clone https://github.com/SpencerRaw/evo-cder.git
cd evo-cder
pip install -e ".[dev]"
```

## ⚡ 快速开始

```bash
# 交互式配置向导
evocder onboard

# 显示版本和启动画面
evocder --version

# 系统依赖检查
evocder doctor

# 查看 / 修改配置
evocder config
evocder config set llm.model deepseek-chat

# 启动 Streamlit WebUI
evocder --ui webui

# 单次查询（Phase 2 实现）
evocder -q "哪些前驱体组合能产生高量子产率的氮掺杂碳点？"
```

## 🏗️ 架构

```
evo-cder/
├── src/evocder/          # 核心引擎
│   ├── cli.py            # CLI 入口（Typer + Rich）
│   ├── config.py         # 配置系统
│   ├── models.py         # 碳点领域数据模型（Pydantic）
│   └── banner.py         # ASCII art 启动画面
├── app/
│   └── streamlit_app.py  # WebUI（6 页仪表盘）
├── data/                 # 本地数据库存储
├── tests/                # 测试套件
├── PLAN.md              # 完整项目计划与路线图
└── README.md
```

## 🎯 路线图

| 阶段 | 状态 | 交付物 |
|------|------|--------|
| **Phase 1: 脚手架** | ✅ 完成 | CLI、配置、数据模型、WebUI 骨架 |
| **Phase 2: 核心 Agent** | 🚧 计划中 | LLM 集成、碳点文献搜索、假设生成 |
| **Phase 3: 物理引擎** | 📋 计划中 | DFT/MD 接口、合成方案生成、表征分析 |
| **Phase 4: Web+移动端** | 📋 计划中 | 完整 Streamlit 仪表盘、Telegram/微信 Bot |
| **Phase 5: 自进化** | 📋 计划中 | 进化管理器、跨论文模式挖掘、反馈闭环 |

详见 [PLAN.md](./PLAN.md)。

## 🤝 贡献

欢迎贡献！evo-CDer 设计为可扩展——无论你做碳点、其他纳米材料还是 AI 驱动科学发现。

```bash
git clone https://github.com/SpencerRaw/evo-cder.git
cd evo-cder
pip install -e ".[dev]"
pytest tests/ -v
```

## 📝 引用

```bibtex
@software{evo-cder2026,
  author = {Yiwei Xu},
  title = {evo-CDer: 碳点领域的自进化 AI 科学家},
  year = {2026},
  url = {https://github.com/SpencerRaw/evo-cder}
}
```

灵感来自 [EvoScientist](https://github.com/EvoScientist/EvoScientist)（Lyu et al., 2026）。

## 📄 许可证

MIT © 2026 Yiwei Xu
