#!/usr/bin/env python3
"""把根目录的 MUKIDOC_PROTOCOL.md 同步进初始化 Skill 的 assets/。

assets/ 里的协议只是副本，不手改。加 --check 只检查副本与源头是否一致，不一致时退出码为 1。
"""

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "MUKIDOC_PROTOCOL.md"
COPY = ROOT / "skills" / "mukidoc-init" / "assets" / "MUKIDOC_PROTOCOL.md"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="只检查，不写入")
    args = parser.parse_args()
    data = SOURCE.read_bytes()
    current = COPY.read_bytes() if COPY.exists() else None
    if current == data:
        print("Skill 里的协议与源头一致")
        return 0
    if args.check:
        print("Skill 里的协议与源头不一致，运行 scripts/sync_skill_assets.py 同步", file=sys.stderr)
        return 1
    COPY.parent.mkdir(parents=True, exist_ok=True)
    COPY.write_bytes(data)
    print(f"已同步：{COPY.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
