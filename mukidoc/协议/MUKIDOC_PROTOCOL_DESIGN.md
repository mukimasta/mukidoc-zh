---
trust: DRAFT
---
# MUKIDOC_PROTOCOL.md DESIGN


`MUKIDOC_PROTOCOL.md` 告诉 Agent 在 MukiDoc 项目里怎样工作：怎样理解 `mukidoc/` 中的文档，怎样按信任等级参考它们，怎样以开发者的意图为依据开发，以及怎样维护文档。Agent 从项目入口 `AGENTS.md` 读到协议。

用 MukiDoc 的项目只拿到协议，看不到 MukiDoc 自己的文档。协议要自成一体：规则写全，不引用 MukiDoc 源仓库中的文档。

协议开头标明 MukiDoc 的版本号，正文分为四部分：

**Role → MukiDoc → 文档 → 开发**

1. Role：开发者与 Agent 的关系。意图归开发者，实现归 Agent。在意图明确的范围内，Agent 自主推进，实现方式、调试和任务拆解由它决定；意图不清或需要改变意图时，交回开发者。
2. MukiDoc：MukiDoc 为什么存在、`mukidoc/` 的地图，以及信任等级标识，让 Agent 知道怎样对待不同信任等级的内容。协议给出地图、边界和不能破坏的约束，不规定阅读顺序和固定流程，Agent 按当前任务决定读多少上下文。
3. 文档：Core Context 与 Node Context 各记录什么、目录结构、文档内容通用规范，以及 Agent 撰写文档时怎样标记信任等级。
4. 开发：实现遵循意图、为贴合意图主动重构、文档缺失或有误时起草交给开发者。

MukiCheck 落地后，再加入 Evaluate 部分。

## 编译

协议由 MukiDoc 自己的 VERIFIED 与 DRAFT 文档编译而来，是这些文档面向 Agent 的版本。保留会影响 Agent 理解、判断和行为的内容，省去推导和面向人的展开。修改协议时先改源文档，再重新编译，不直接改协议。

编译时尽量保持源文档的原文，只做删减和必要的衔接，尽量减少改写。
