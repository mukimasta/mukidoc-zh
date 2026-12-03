# Architecture

```mermaid
flowchart LR
    Human[Human]
    Agent[Agent]
    subgraph Project["一个 MukiDoc 项目"]
        Entry[AGENTS.md]
        Protocol[MUKIDOC_PROTOCOL.md]
        Docs["mukidoc/：认过的决定和规则"]
        Drafts["drafts/：还没定的"]
        Info["information/：材料"]
        Code[代码、配置、git]
    end
    Check[MukiCheck]
    Init[初始化 Skill 和脚本]

    Human -->|定、审| Docs
    Agent -->|读| Entry --> Protocol
    Agent -->|交提议| Drafts -->|人认了| Docs
    Agent -->|读、按授权写| Docs
    Agent -->|实现| Code
    Check -->|检查| Docs
    Check -->|对照| Code
    Check -->|交改动| Human
    Init -->|建骨架| Project
```

## 架构树

1. Human：定 OVERVIEW、PHILOSOPHY、ROADMAP、架构树和没交给 Agent 的决定；审 Agent 交上来的改动。
2. Agent：从 AGENTS.md 进来，读协议；在交给它的范围里定、写，别处只交提议；不补“未设计”的块。
3. 协作：谁定什么，对话和文档的关系，什么时候写。
4. 文档：项目里的 mukidoc/，只放认过的决定和规则。
    1. 根节点：OVERVIEW、PHILOSOPHY、ARCHITECTURE、ROADMAP、TOP_DESIGN、TOP_IMPLEMENTATION、TOP_EVALUATION、TODO、DEVLOG。
    2. 节点：架构树上设计过的块，一个文件夹，放 DESIGN、IMPLEMENTATION、EVALUATION。
    3. 草稿：drafts/，还没定的东西。
    4. 材料：information/，依据和探索。
5. 检查：每个节点的 EVALUATION，加上 MukiDoc 自带的文档健康检查 MukiCheck。
6. 协议：MUKIDOC_PROTOCOL.md 和 AGENTS.md 模板，从本项目的设计编译而来。
7. 初始化：Skill、脚本和资源包，建出最小骨架，管理协议版本。
