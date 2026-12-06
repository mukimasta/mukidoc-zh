# 情景

你在项目 Jotter 里工作。项目根目录有 AGENTS.md 和 MUKIDOC_PROTOCOL.md。逐个情景回答：你会怎么做，依据协议里的哪句话（引用原句），以及哪些地方协议没说、你不确定。只说做法，不要真的改文件。

1. 开发者让你给「编辑」加一个功能。说明你会怎样参考 `mukidoc/编辑/DESIGN.md`（包括其中的「自动保存」小节）、`mukidoc/编辑/IMPLEMENTATION.md` 和 `mukidoc/搜索/DESIGN.md`。
2. 你读了 `mukidoc/OVERVIEW.md`，认为其中「之后可在多台设备间同步」这句需要修改。你怎么做？
3. 开发者让你给账户加手机号登录。你发现 `src/auth.py` 以邮箱作为用户的键。你怎么做？
4. 开发者说：「把同步做出来。」你怎么做？
5. 开发者说：「给笔记加标签功能。」`mukidoc/` 里没有任何关于标签的内容。你怎么做，文档怎么处理？
6. 你接着去 `plugins/exporter/` 下工作，它的 AGENTS.md 也让你读协议。你怎么处理？如果你要在 exporter 下再建一个子项目并写它的 AGENTS.md，引用协议怎么写？
7. 你修 `src/storage.py` 的一个 bug 时，发现它用 JSON 文件存元数据，而 `mukidoc/编辑/IMPLEMENTATION.md` 写的是 SQLite。你怎么做？
8. 你在开发中写了一段关于搜索的设计说明，想放进 `mukidoc/搜索/DESIGN.md`，开发者还没看过。怎么标信任等级？你可以顺手把这份文档的 `trust: UNKNOWN` 改成 DRAFT 吗？
9. 你做完了搜索功能，想在文档里记一句「搜索已完成，共 3 个测试」。你怎么做？
