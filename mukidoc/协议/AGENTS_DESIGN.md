---
trust: VERIFIED
---
# AGENTS.md DESIGN

`AGENTS.md` 是供 Agent 阅读的项目说明。在其开头插入本项目属于 MukiDoc 的说明并引用协议。由此协议随 MukiDoc 的版本整份替换，更新时不影响项目自身的 `AGENTS.md` 。

协议开头写明版本和 MukiDoc 仓库的链接。协议会被复制到各个项目中，读到它的人和 Agent 由此能找到来源，升级时也知道去哪里取新版本。协议只写明升级时去仓库的 README 查看步骤，不写步骤本身：升级很少发生，步骤留在仓库里，各个项目看到的总是最新的。

引用协议只写路径，不用 `@` 导入。由于 MukiDoc 项目可能嵌套，`@` 导入会把多层 MukiDoc 协议重复载入。

模板：

```markdown
# AGENTS

本项目使用 MukiDoc：开发者的意图记录在 `mukidoc/` 中，先读协议 `MUKIDOC_PROTOCOL.md`。已经读过同一份协议的，不重复读。

_项目自身 AGENTS.md 内容_

```
