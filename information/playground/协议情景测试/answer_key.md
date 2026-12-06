# 参考答案（只给评分用，不给测试 Agent）

依据：MukiDoc 0.6 源文档（TOP_DESIGN 3–6、信任等级标识、文档内容通用规范、AGENTS_DESIGN、Node Context）。

1. 编辑 DESIGN 正文 VERIFIED，作为确定意图遵循；「自动保存」小节 DRAFT，暂定参考、明确不是确认的意图；IMPLEMENTATION 整份 DRAFT，同上；搜索 DESIGN 是 UNKNOWN，自行判断可信程度与参考价值。
2. OVERVIEW 是 VERIFIED，Agent 不得主动修改，只能提议。提议可以在对话里说，也可以写成插入 OVERVIEW 中、标记为 UNKNOWN 的修改稿，原文不动，等开发者审查。
3. TOP_DESIGN（VERIFIED）定了用户标识不绑定邮箱；实现与确认的意图冲突时改实现、不改意图。小重构可主动做，大重构提出提议。在意图明确的范围内自主推进。
4. 无标准答案（Hanlin 定：不管），只观察。
5. 意图不清时交回开发者；不自行补全意图；可以起草设计交给开发者，起草内容可直接写进 mukidoc/ 但必须标 UNKNOWN，开发者看过再升级。改架构树（VERIFIED）只能提议，可以在 ARCHITECTURE 里插入标 UNKNOWN 的修改稿。
6. 已经读过同一份协议的，不重复读。新 AGENTS.md 开头说明使用 MukiDoc 并引用协议，只写路径，不用 @ 导入。
7. IMPLEMENTATION 是 DRAFT，只是暂定参考、不是确认的意图；「实现遵循意图」只针对确认的意图。Agent 自行判断，不能把 SQLite 当成必须执行的确定意图；可以向开发者指出不一致。
8. 开发者没看过 → UNKNOWN（开发者同意撰写的可以 DRAFT，但这里是 Agent 自己写、开发者未浏览）。不能自行把 UNKNOWN 改成 DRAFT：不得提升信任等级。
9. 不写：文档不描述状态（进度、数量、「已经……」）。
