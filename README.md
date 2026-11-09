# MukiDoc

> English version: [mukidoc](https://github.com/mukimasta/mukidoc)

**为 Agent-Native 大型项目设计的结构化文档协议。**

MukiDoc 用结构化的文档保存项目理念、项目架构、项目路线等高层次的项目上下文，以及 Design → System Design → Implementation 三个层级的核心设计链文档。MukiDoc 的协议为这些文档规定了清晰的结构，AI 依据协议掌握项目的全局，并在编写代码的同时维护文档，使其始终保持清晰、优雅和整洁。

### 初始化项目

仓库提供 `skills/mukidoc-init/`，包含初始化 Skill、脚本与完整协议模板。Skill 的当前版本为 **0.3.0**，协议的当前版本为 **0.5.0**。

直接从本仓库运行，要求 Python 3.9+，无需第三方依赖：

```sh
python3 skills/mukidoc-init/scripts/init_mukidoc.py /path/to/project
```

加 `--dry-run` 可以预览。脚本创建固定目录与骨架文档，并在根目录放入协议 `MUKIDOC_PROTOCOL.md` 和入口 `AGENTS.md`；已有内容保留，已有的 AGENTS.md 归项目所有，不被改写。发现旧版协议时报告可更新状态，由用户决定；确认后的更新会完整备份原文件。初始化只建立结构，不自动填充项目知识或迁移旧文档。

也可将整个 `skills/mukidoc-init/` 目录交给支持 Skill 的 Agent，按 [Skill 说明](skills/mukidoc-init/SKILL.md) 执行。该目录可独立复制使用；本仓库没有自动安装个人 Skill 的步骤。

### 了解与开发

1. [项目概览](mukidoc/OVERVIEW.md)、[核心思想](mukidoc/PHILOSOPHY.md)、[整体架构](mukidoc/ARCHITECTURE.md)。
2. 初始化设计链：[Design](mukidoc/design/deliverable/BOOTSTRAP.md) → [System Design](mukidoc/system_design/BOOTSTRAP.md) → [Implementation](mukidoc/implementation/BOOTSTRAP.md)。
3. [初始化评价与验证](mukidoc/evaluation/design/bootstrap/EVALUATION.md)、[开发历史](mukidoc/DEVLOG.md)。

维护协议与验证资源包：

```sh
python3 scripts/sync_skill_assets.py --check
python3 -B -m unittest discover -s tests -v
```

协议更新时先提升根目录 MUKIDOC_PROTOCOL.md 的版本标记，再运行 `python3 scripts/sync_skill_assets.py` 导出到 Skill。
