# AGENTS

本项目用 MukiDoc 维护长期上下文，先读协议 MUKIDOC_PROTOCOL.md。

## 本项目

- 本仓库是 MukiDoc 的中文源头。根目录的 `MUKIDOC_PROTOCOL.md` 既是本项目自己遵守的协议，也是对外交付的权威协议。
- 改协议时先提升 `MUKIDOC_PROTOCOL.md` 的版本标记，再运行 `python3 scripts/sync_skill_assets.py` 导出到 Skill。提交前运行 `python3 scripts/sync_skill_assets.py --check` 和 `python3 -B -m unittest discover -s tests -v`。
- 英文仓库 mukidoc 只做翻译（DECISION 8）：这里的改动定稿后，再同步翻译过去。
