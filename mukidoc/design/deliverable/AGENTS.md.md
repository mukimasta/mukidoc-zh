# AGENTS.md Design

AGENTS.md 是 Agent 进入项目的入口，位于仓库根目录，归项目所有。各家 Agent 工具默认读取这个文件，它因此承担两件事：把 Agent 引到 MukiDoc 协议，以及写明本项目要求 Agent 遵守的规矩。

协议与项目规矩分开存放。协议由 MukiDoc 维护，随版本整份更新，放在根目录的 MUKIDOC_PROTOCOL.md（见 [MUKIDOC_PROTOCOL.md Design](MUKIDOC_PROTOCOL.md.md)）；项目规矩由项目随时修改，放在 AGENTS.md。两者挤在一个文件里时，协议更新只能整份替换，项目规矩没有位置；分开后各自整份归属清楚，初始化只管理协议文件，AGENTS.md 一旦存在就不再改动。

初始化提供的 AGENTS.md 只有两部分：一句话说明本项目用 MukiDoc 维护长期上下文、先读 MUKIDOC_PROTOCOL.md，以及空着的「本项目」一节。引用协议只写路径，不用 Claude Code 的 @ 导入。协议按任务读取即可，不必在每个会话开始时整份载入；项目嵌套时，自动导入会让上下两层的协议同时进入上下文；纯路径也能被所有工具理解。

「本项目」写 Agent 在这个项目里必须知道并遵守的规矩：工作约束、只在这里成立的做法，以及上级约定的位置。项目处在更大的体系中、上层目录有自己的约定时，在这里写明上级约定所在的文件，Agent 同样阅读和遵守。它只放规矩，规矩背后的设计与理由进入 mukidoc 的相应文档，AGENTS.md 指过去即可；也不复制协议内容。

已有项目的 AGENTS.md 由项目自己维护，初始化不改写它；没有引用协议时，由人或 Agent 补上那一句。把协议本身放在 AGENTS.md 的旧版项目怎样迁移，见 [Bootstrap Design](BOOTSTRAP.md)。
