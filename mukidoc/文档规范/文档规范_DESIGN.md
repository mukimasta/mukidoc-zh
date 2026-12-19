---
trust: VERIFIED
---
# 文档规范 DESIGN

MukiDoc 将项目的意图分为两个层级：
1. Core Context：关于项目整体，高层视角、思路、理念等
2. Node Context：项目内的具体设计，包括设计、实现与评估

Core Context 里，MukiDoc 设计四个文档：
3. OVERVIEW 对项目做基本的概述
4. PHILOSOPHY 叙述项目的理念、哲学、原因、理念与思考
5. ARCHITECTURE 从系统整体视角描述项目架构
6. ROADMAP 讲述项目整体脉络与方向

Node Context 是落到具体的整体设计或模块设计：
1. DESIGN 记录对功能外在表现的设计
2. INPLEMENTATION 记录对功能的实现方式的设计决定，核心在于实现的设计决定，不是对于实现的描述
3. EVALUATION 记录对如何进行评估验证的决定


## 目录结构

项目根目录放入口 `AGENTS.md` 和协议 `MUKIDOC_PROTOCOL.md`，MukiDoc 文档都在 `mukidoc/` 下。根目录可设可选目录 `information/`，用于存放调研、原始素材、讨论记录、外部资料等非意图材料，避免混入 `mukidoc/`。

```
项目/
├── AGENTS.md
├── MUKIDOC_PROTOCOL.md
├── (information/)
└── mukidoc/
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

