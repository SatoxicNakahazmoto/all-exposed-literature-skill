#!/usr/bin/env python3
"""Lightweight checker for “全部暴露！”文学 drafts.

Usage:
  python3 scripts/lint_all_exposed.py "其实都无所谓！..."
  cat draft.txt | python3 scripts/lint_all_exposed.py

The checker is heuristic; it reports style signals, not correctness.
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass

SIGNATURES = [
    "全部暴露", "其实都无所谓", "当时", "把我", "不敢接电话", "不敢回消息",
    "致电总部", "总部投诉", "希望你们做好准备", "孩子归谁", "归谁"
]
PRIVATE_PATTERNS = {
    "phone_like": r"(?<!\d)(?:1[3-9]\d{9}|\d{3,4}[- ]?\d{7,8})(?!\d)",
    "id_like": r"(?<!\d)\d{17}[0-9Xx](?!\d)",
    "room_like": r"(?:房间|房号|Room)\s*[A-Za-z0-9-]{2,10}",
}

@dataclass
class Report:
    chars: int
    clauses: int
    exclamations: int
    signatures: list[str]
    has_ba_misuse_signal: bool
    private_warnings: list[str]
    score: int


def analyze(text: str) -> Report:
    text = text.strip()
    clauses = [c for c in re.split(r"[！!。；;\n]+", text) if c.strip()]
    exclamations = text.count("！") + text.count("!")
    signatures = [s for s in SIGNATURES if s in text]
    has_ba = bool(re.search(r"把我\S{1,6}", text))
    private_warnings = [name for name, pat in PRIVATE_PATTERNS.items() if re.search(pat, text)]

    score = 0
    if "全部暴露" in text:
        score += 20
    score += min(20, exclamations * 2)
    score += min(20, len(signatures) * 4)
    if has_ba:
        score += 20
    if 60 <= len(text) <= 240:
        score += 10
    if 6 <= len(clauses) <= 24:
        score += 10
    if private_warnings:
        score -= 30
    score = max(0, min(100, score))
    return Report(len(text), len(clauses), exclamations, signatures, has_ba, private_warnings, score)


def main() -> int:
    text = " ".join(sys.argv[1:]).strip() if len(sys.argv) > 1 else sys.stdin.read().strip()
    if not text:
        print("No input text provided.", file=sys.stderr)
        return 2
    r = analyze(text)
    print(f"score: {r.score}/100")
    print(f"chars: {r.chars}")
    print(f"clauses: {r.clauses}")
    print(f"exclamations: {r.exclamations}")
    print("signatures: " + (", ".join(r.signatures) if r.signatures else "none"))
    print(f"ba_misuse_signal: {str(r.has_ba_misuse_signal).lower()}")
    if r.private_warnings:
        print("privacy_warnings: " + ", ".join(r.private_warnings))
        print("action: anonymize possible phone/ID/room-like details before publishing")
    else:
        print("privacy_warnings: none")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
