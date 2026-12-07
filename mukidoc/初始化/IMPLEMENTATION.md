---
trust: VERIFIED
---
# 初始化 IMPLEMENTATION

1. 初始化只有脚本一份实现，Skill 只调用脚本。所以逻辑只写在脚本里，Skill 负责确定目标目录、调用脚本、转告结果。
2. Skill 自成一体：`skills/mukidoc-init/` 内含 `SKILL.md`、脚本和内置的协议，只用 Python 标准库。
