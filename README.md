# MukiDoc

> English version: [mukidoc](https://github.com/mukimasta/mukidoc)

MukiDoc 是一套文档规范。它期望在 Agent-Native 时代，人仍然能、并且能更精准高效地实现对一个项目的系统性掌控。

## 为什么

提示词是对开发者真实意图的一种压缩。提示词没有覆盖到的部分，AI 会自己选一个方案实现；方案一旦敲定，就成了既成事实，后续的开发都把它当成规范遵循。AI 分不清哪些是开发者确定的意图，哪些只是临时的、甚至错误的实现。随着会话更替，AI 产出的文档与代码和开发者的真实意图越漂越远。

MukiDoc 只记录开发者的意图，让实现遵循意图，而不是反过来。开发者只需要阅读、审查和修改一套小而可信的文档，就能持续设计和推进整个项目。

## 文档结构

```
项目/
├── AGENTS.md              项目入口，开头引用协议
├── MUKIDOC_PROTOCOL.md    协议：告诉 Agent 在 MukiDoc 项目里怎样工作
├── (information/)         可选：调研、原始素材等非意图参考材料
└── mukidoc/
    ├── OVERVIEW.md        项目概览
    ├── PHILOSOPHY.md      项目理念
    ├── ARCHITECTURE.md    项目架构
    ├── ROADMAP.md         项目路线
    ├── (TOP_DESIGN.md)
    ├── (TOP_IMPLEMENTATION.md)
    ├── (TOP_EVALUATION.md)
    └── _可嵌套节点_/
        ├── (DESIGN.md)
        ├── (IMPLEMENTATION.md)
        └── (EVALUATION.md)

(): optional
```

前四份是 Core Context，关于项目整体；其余是 Node Context，记录项目中具体部分的设计、实现与评估决定，按需建立。

信任等级可以标在整份文档、某个标题或行内的一段文字上：

1. VERIFIED：开发者亲自撰写或完整审查过，Agent 作为确定的意图遵循，不得自行修改。
2. DRAFT：开发者的草稿，或开发者模糊同意、由 Agent 撰写的内容，作为暂定规范参考。
3. UNKNOWN：开发者没有看过的内容，Agent 自行判断可信程度。

## 使用

不用安装，把仓库链接交给你的 Agent 就行。

初始化：

> 用 MukiDoc 初始化这个项目：https://github.com/mukimasta/mukidoc-zh

升级：

> 把这个项目的 MukiDoc 升级到最新版：https://github.com/mukimasta/mukidoc-zh

初始化只建出骨架，文档内容由你来写，或和 Agent 讨论后由它起草。

### 给 Agent

初始化：

1. 把本仓库克隆到临时目录。
2. 运行初始化脚本，需要 Python 3.9 或更新版本，不依赖第三方库：

    ```sh
    python3 skills/mukidoc-init/scripts/init_mukidoc.py /path/to/project
    ```

3. 把脚本的输出告诉开发者。

脚本放入协议，在 `AGENTS.md` 开头引用协议（没有就新建），在 `mukidoc/` 下建出 Core Context 的四份骨架文档（标记为 DRAFT），并在根目录创建可选目录 `information/`，以及在项目尚未纳入 Git 时初始化 Git 仓库。项目里已经有 MukiDoc 时，脚本不做任何改动。

升级：

1. 用本仓库最新的 [MUKIDOC_PROTOCOL.md](MUKIDOC_PROTOCOL.md) 整份覆盖项目里的，不需要逐字比对新旧协议。
2. 读新协议，对照项目的 `mukidoc/` 和 `AGENTS.md`，看有没有需要跟着修改的地方。没有就到此为止；有就按新协议里的修改权限处理，交给开发者审查。

## 了解更多

1. [项目概览](mukidoc/OVERVIEW.md)、[项目理念](mukidoc/PHILOSOPHY.md)、[项目架构](mukidoc/ARCHITECTURE.md)、[项目路线](mukidoc/ROADMAP.md)
2. [协议全文](MUKIDOC_PROTOCOL.md)

## 开发

本仓库是 MukiDoc 的中文源头，英文仓库 [mukidoc](https://github.com/mukimasta/mukidoc) 在中文版发版后整体同步翻译。

修改协议后，把它同步进初始化 Skill，并运行测试：

```sh
python3 scripts/sync_skill_assets.py
python3 -m unittest discover tests
```
