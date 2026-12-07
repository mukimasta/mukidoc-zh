#!/usr/bin/env python3
"""为项目建出 MukiDoc 的最小骨架。

用法：python3 init_mukidoc.py <项目目录>

步骤：
1. 检查项目中是否已存在 MukiDoc：若有，不进行初始化。
2. 在根目录放入内置的 MUKIDOC_PROTOCOL.md。
3. 在根目录的 AGENTS.md 中引用协议：没有就按模板新建；已有则在开头插入说明和协议引用。
4. 在 mukidoc/ 下新建 Core Context 的四份文档，只有标题，信任等级为 DRAFT。
5. 检查 MukiDoc 是否完整。
"""

import re
import sys
from pathlib import Path

PROTOCOL = "MUKIDOC_PROTOCOL.md"
AGENTS = "AGENTS.md"
DOC_ROOT = "mukidoc"
BUNDLED_PROTOCOL = Path(__file__).resolve().parent.parent / "assets" / PROTOCOL
VERSION = re.compile(r"^MukiDoc (\d+\.\d+\.\d+)$", re.MULTILINE)

REFERENCE = (
    "本项目使用 MukiDoc：开发者的意图记录在 `mukidoc/` 中，"
    "先读协议 `MUKIDOC_PROTOCOL.md`。已经读过同一份协议的，不重复读。"
)
AGENTS_TEMPLATE = "# AGENTS\n\n" + REFERENCE + "\n"

CORE_CONTEXT = {
    "OVERVIEW.md": "Overview",
    "PHILOSOPHY.md": "Philosophy",
    "ARCHITECTURE.md": "Architecture",
    "ROADMAP.md": "Roadmap",
}


class InitError(Exception):
    pass


def skeleton(title):
    return f"---\ntrust: DRAFT\n---\n# {title}\n"


def protocol_version(text):
    versions = VERSION.findall(text)
    return versions[0] if len(versions) == 1 else None


def load_protocol():
    if not BUNDLED_PROTOCOL.is_file():
        raise InitError(f"找不到内置协议：{BUNDLED_PROTOCOL}")
    data = BUNDLED_PROTOCOL.read_bytes()
    version = protocol_version(data.decode("utf-8"))
    if version is None:
        raise InitError("内置协议里没有唯一的版本行（MukiDoc X.Y.Z）")
    return data, version


def insert_reference(text):
    """在 AGENTS.md 开头插入引用：第一行是一级标题就插在它后面，否则插在最前面。"""
    lines = text.splitlines(keepends=True)
    if lines and lines[0].startswith("# "):
        head = lines[0] if lines[0].endswith("\n") else lines[0] + "\n"
        rest = "".join(lines[1:]).lstrip("\n")
        return head + "\n" + REFERENCE + "\n" + ("\n" + rest if rest else "")
    return REFERENCE + "\n" + ("\n" + text if text else "")


def check_existing(root):
    found = []
    protocol = root / PROTOCOL
    if protocol.exists():
        note = PROTOCOL
        if protocol.is_file():
            version = protocol_version(protocol.read_text(encoding="utf-8", errors="replace"))
            if version:
                note += f"（版本 {version}）"
        found.append(note)
    if (root / DOC_ROOT).exists():
        found.append(f"{DOC_ROOT}/")
    return found


def verify(root, protocol_data):
    problems = []
    for name, title in CORE_CONTEXT.items():
        path = root / DOC_ROOT / name
        if not path.is_file():
            problems.append(f"缺少 {DOC_ROOT}/{name}")
        elif not path.read_text(encoding="utf-8").startswith("---\ntrust: DRAFT\n---\n"):
            problems.append(f"{DOC_ROOT}/{name} 的信任等级不是 DRAFT")
    protocol = root / PROTOCOL
    if not protocol.is_file() or protocol.read_bytes() != protocol_data:
        problems.append(f"{PROTOCOL} 与内置协议不一致")
    agents = root / AGENTS
    if not agents.is_file() or REFERENCE not in agents.read_text(encoding="utf-8"):
        problems.append(f"{AGENTS} 里没有协议引用")
    return problems


def initialize(target):
    root = Path(target).expanduser().resolve()
    if not root.is_dir():
        raise InitError(f"项目目录不存在：{root}")
    protocol_data, version = load_protocol()

    # 1. 先全部检查，有一项不通过就一个文件都不写。
    found = check_existing(root)
    if found:
        raise InitError("项目中已存在 MukiDoc，不进行初始化。找到：" + "、".join(found))
    agents = root / AGENTS
    if agents.exists() and not agents.is_file():
        raise InitError(f"{AGENTS} 存在但不是文件")
    agents_text = agents.read_text(encoding="utf-8") if agents.exists() else None

    written = []
    try:
        # 4. Core Context
        (root / DOC_ROOT).mkdir()
        for name, title in CORE_CONTEXT.items():
            (root / DOC_ROOT / name).write_text(skeleton(title), encoding="utf-8")
            written.append(f"{DOC_ROOT}/{name}")
        # 2. 协议
        (root / PROTOCOL).write_bytes(protocol_data)
        written.append(PROTOCOL)
        # 3. AGENTS.md
        if agents_text is None:
            agents.write_text(AGENTS_TEMPLATE, encoding="utf-8")
            agents_note = f"新建 {AGENTS}"
        else:
            agents.write_text(insert_reference(agents_text), encoding="utf-8")
            agents_note = f"在已有的 {AGENTS} 开头插入协议引用"
        written.append(AGENTS)
    except OSError as error:
        raise InitError(f"写入时出错：{error}。已写入：{'、'.join(written) or '无'}，没有回滚") from error

    # 5. 完整性检查
    problems = verify(root, protocol_data)
    if problems:
        raise InitError("完整性检查未通过：" + "；".join(problems) + f"。已写入：{'、'.join(written)}")

    lines = [
        f"已为 {root} 初始化 MukiDoc {version}：",
        f"- 放入 {PROTOCOL}",
        f"- {agents_note}",
        f"- 在 {DOC_ROOT}/ 下新建 " + "、".join(n.removesuffix('.md') for n in CORE_CONTEXT) + "，信任等级为 DRAFT",
        "- 完整性检查通过",
    ]
    claude = root / "CLAUDE.md"
    if not (claude.is_file() and AGENTS in claude.read_text(encoding="utf-8", errors="replace")):
        lines.append(f"提醒：Claude Code 默认读 CLAUDE.md，不读 {AGENTS}；用 Claude Code 的话，需要让 CLAUDE.md 引用 {AGENTS}。")
    return "\n".join(lines)


def main(argv):
    if len(argv) != 2 or argv[1] in ("-h", "--help"):
        print(__doc__.strip())
        return 0 if len(argv) == 2 else 2
    try:
        print(initialize(argv[1]))
    except InitError as error:
        print(f"初始化未完成：{error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
