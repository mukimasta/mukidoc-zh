---
trust: VERIFIED
---

# Overview

MukiDoc 是一套文档规范。

MukiDoc 期望在 Agent-Native 时代，人仍然能、并且能更精准高效地实现对一个项目的系统性掌控。

AI-Native 时代，AI 产出的文档与代码与开发者的真实意图会产生漂移。MukiDoc 提供结构化的文档，覆盖了高层设计理念与各层级功能设计意图，通过信任等级标识等工具，希望以意图作为软件工程开发的核心，以及 Agent 参考的最高依据。

一个 MukiDoc 的文档结构是这样的：

```
mukidoc/
├── OVERVIEW.md
├── PHILOSOPHY.md
├── ARCHITECTURE.md
├── ROADMAP.md
├── (TOP_DESIGN.md)
├── (TOP_IMPLEMENTATION.md)
├── (TOP_EVALUATION.md)
└── _可嵌套节点_/
    ├── (DESIGN.md)
    ├── (IMPLEMENTATION.md)
    └── (EVALUATION.md)

(): optional
```

**交付物。**

1. 项目入口 `AGENTS.md` 的模板以及一份协议 `MUKIDOC_PROTOCOL.md`，告诉 Agent 在 MukiDoc 项目里怎样工作。
2. 初始化 MukiDoc 的 Skill 和脚本，为项目建出最小的骨架。
3. MukiCheck：检查 MukiDoc 文档是否健康的评估工具。

**用户场景。** 你可以和 Agent 一起畅想项目的设计，将逐渐明确的意图沉淀到 MukiDoc 的四分顶层文档与各模块文档中，然后将实现交给 Agent。你只需要阅读、审查和修改一套小而可信的文档，就能持续设计和推进整个项目。你可以随时切换会话、更换 Agent，也可以大胆地调整设计，让 Agent 主动重构实现。随着项目不断发展，你所积累的不仅是越来越多的代码，更是越来越清晰的项目意图。即使项目变得十分庞大，你仍然能牢牢掌握整个系统与发展方向。

