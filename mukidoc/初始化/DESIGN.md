---
trust: VERIFIED
---
# 初始化 DESIGN

初始化为项目建出 MukiDoc 的最小骨架。可以由 Agent 执行初始化 Skill，也可以由开发者直接运行初始化脚本。

初始化的步骤：

1. 检查项目中是否已存在 MukiDoc：若有，不进行初始化。
2. 在根目录放入内置的 `MUKIDOC_PROTOCOL.md`。
3. 在根目录的 `AGENTS.md` 中引用协议：没有就按模板新建；已有则在开头插入本项目使用 MukiDoc 的说明和协议引用。
4. 在 `mukidoc/` 下新建 Core Context 的四份文档：OVERVIEW、PHILOSOPHY、ARCHITECTURE、ROADMAP，只有标题，标记信任等级标识为 DRAFT。
5. 在根目录新建可选目录 `information/`（若已存在则保留），用于存放非意图参考材料。
6. 检查项目是否已在 Git 仓库中（含父目录已是 Git 仓库的嵌套情况）；若不在，初始化 Git 仓库。
7. 检查 MukiDoc 是否完整。输出结果中对新创建的 `information/` 与 Git 仓库给出说明，提示不需要时可直接删除。
