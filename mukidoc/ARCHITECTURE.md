---
trust: VERIFIED
---

# Architecture

## 架构树

MukiDoc
1. 文档规范
	1. mukidoc/：目录内容规范
	2. MukiDoc 文档通用规范
	3. Core Context 文档规范
		1. OVERVIEW：项目概览
		2. PHILOSOPHY：项目理念
		3. ARCHITECTURE：项目框架
		4. ROADMAP：项目路线
	4. Node Context 文档规范
		1. DESIGN：设计
		2. IMPLEMENTATION：实现
		3. EVALUATION：评估
2. 协议
	1. MUKIDOC_PROTOCOL.md
	2. AGENTS.md 描述
3. 初始化
	1. 初始化脚本
	2. 初始化 Skill
4. MukiCheck Evaluation


## 架构图

```mermaid
flowchart LR
    subgraph MukiDoc
        Docs[文档规范]
        Protocol[协议]
        Init[初始化]
        MukiCheck[MukiCheck]
	    
	    Docs -->|生成/“编译”| Protocol
	    Docs -->|规定| MukiCheck
	    Docs -->|规定内容| Init
    end
    dir["mukidoc/ 文档框架"]
    Init --> |构建| dir
    MukiCheck -->|检查| dir
```


## Runtime

```mermaid
sequenceDiagram
    actor Human
    participant Agent as AI Agent
    participant Init as 初始化
    participant Dir as mukidoc/
    participant Impl as 实现

    Note over Human,Impl: 1 · 初始化
    alt 通过 Agent
        Human->>Agent: 初始化指令
        Agent->>Init: 执行初始化 Skill
    else Human 直接运行
        Human->>Init: 运行初始化脚本
    end
    Init->>Dir: 构建

    Note over Human,Impl: 2 · 撰写 mukidoc
    alt Human 直接改
        Human->>Dir: 修改
    else 和 Agent 一起写
        Agent->>Dir: 读
        Human->>Agent: 讨论
        Agent-->>Human: 起草更新内容
        Agent->>Dir: Human 确认后更新
    end
    Agent->>Dir: 根据 MukiCheck 检查

    Note over Human,Impl: 3 · 开发
    Agent->>Dir: 读
    Agent->>Impl: 以 mukidoc 内容为规范开发，过程中不随意更改 mukidoc
```

