---
name: mukidoc-init
description: 为项目初始化 MukiDoc：放入协议 MUKIDOC_PROTOCOL.md，在 AGENTS.md 中引用协议，在 mukidoc/ 下建出 Core Context 的四份骨架文档，并默认创建可选目录 information/ 及按需初始化 Git。用户要求初始化、接入 MukiDoc 时使用；不负责填写文档内容、更新已有的 MukiDoc 或迁移旧版本。
---

# MukiDoc 初始化

初始化只由随附的脚本完成。不要自己生成或改写协议、AGENTS.md 和骨架文档：直接运行脚本和通过 Agent 初始化，结果必须完全一样。

1. 确定目标项目目录：用户说的是当前项目，就用当前工作目录；有歧义先问清楚。不要把本 Skill 所在的目录当成项目目录。
2. 用绝对路径运行本 SKILL.md 同目录下的脚本（需要 Python 3.9 或更新版本）：

   ```sh
   python3 /absolute/path/to/mukidoc-init/scripts/init_mukidoc.py /absolute/path/to/project
   ```

3. 把脚本的输出转告用户（包括对新创建的 `information/` 和 Git 仓库的提示：不需要可直接删除）。

脚本发现项目中已经有 MukiDoc（根目录有 `MUKIDOC_PROTOCOL.md` 或 `mukidoc/`）时会拒绝初始化。照实告诉用户找到了什么，不要删掉已有文件后重跑，也不要手动补齐。

初始化只建出骨架：四份文档只有标题，信任等级是 DRAFT。不要说成项目文档已经写好。之后的内容由开发者撰写，或和 Agent 一起讨论后起草。
