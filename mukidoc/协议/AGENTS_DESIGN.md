---
trust: VERIFIED
---
# AGENTS.md DESIGN

`AGENTS.md` 是供 Agent 阅读的项目说明。在其开头插入本项目属于 MukiDoc 的说明并引用协议。由此协议随 MukiDoc 的版本整份替换，更新时不影响项目自身的 `AGENTS.md` 。

引用协议只写路径，不用 `@` 导入。由于 MukiDoc 项目可能嵌套，`@` 导入会把多层 MukiDoc 协议重复载入。

模板：

```markdown
# AGENTS

本项目使用 MukiDoc：开发者的意图记录在 `mukidoc/` 中，先读协议 `MUKIDOC_PROTOCOL.md`。已经读过同一份协议的，不重复读。

_项目自身 AGENTS.md 内容_

```
