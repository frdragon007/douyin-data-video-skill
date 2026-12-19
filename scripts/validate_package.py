#!/usr/bin/env python3
"""Validate a Douyin data-video publishing package."""

from pathlib import Path
import re
import sys

REQUIRED = [
    "## 成品",
    "## 标题",
    "## 发布文案",
    "## 置顶评论",
    "## 口播稿",
    "## 数据与来源",
    "来源链接",
]


def section(text: str, heading: str) -> str:
    start = text.find(heading)
    if start < 0:
        return ""
    rest = text[start + len(heading):]
    end = rest.find("\n## ")
    return rest if end < 0 else rest[:end]


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: validate_package.py <publish-package.md>")
        return 2

    path = Path(sys.argv[1])
    text = path.read_text(encoding="utf-8")
    errors = []

    for heading in REQUIRED:
        if heading not in text:
            errors.append(f"Missing required section: {heading}")

    if not re.search(r"https?://", text):
        errors.append("No source URL found")

    script = section(text, "## 口播稿")
    script_chars = len(re.sub(r"\s+", "", script))
    # Rough Chinese voiceover pace: about 4 to 5 chars per second.
    if script and not 140 <= script_chars <= 260:
        errors.append(
            f"Spoken script is {script_chars} chars; target roughly 140-260 chars for 35-50 seconds"
        )

    if errors:
        print("Package needs work:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"OK: {path} is a complete publishing package ({script_chars} script chars).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
