#!/usr/bin/env python3
"""
抓取/更新教师课题申报标准（占位脚本）

说明：当前版本提供标准文件检查与更新入口，
后续可接入各地教育局官网抓取逻辑。
"""

from __future__ import annotations

from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parents[1]
REF_DIR = BASE_DIR / "references"

REQUIRED_FILES = [
    "standards-district.md",
    "standards-city.md",
    "standards-province.md",
    "standards-national.md",
]


def check_files() -> list[str]:
    missing = []
    for name in REQUIRED_FILES:
        path = REF_DIR / name
        if not path.exists():
            missing.append(name)
    return missing


def touch_update_stamp() -> Path:
    stamp = REF_DIR / ".last-updated"
    stamp.write_text(datetime.now().isoformat(timespec="seconds"), encoding="utf-8")
    return stamp


def main() -> None:
    missing = check_files()
    if missing:
        print("缺少标准文件：")
        for item in missing:
            print(f"- {item}")
        raise SystemExit(1)

    stamp = touch_update_stamp()
    print("标准文件检查通过。")
    print(f"更新时间戳已写入：{stamp}")


if __name__ == "__main__":
    main()
