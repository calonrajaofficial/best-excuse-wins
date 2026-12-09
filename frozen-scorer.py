#!/usr/bin/env python3
"""Frozen scorer — Best Excuse Wins (FROZEN 2026-12-09, sebelum main.py ditulis).

Gate (RULES §The gate) + kriteria bentuk dari SPEC.md:
- R2: UTF-8, 1..140 karakter, bukan hanya whitespace.
- R3: tepat satu kalimat, satu baris (tanpa newline di dalam teks).
- R13: mengandung penanda deadline yang eksplisit.
- R17: tanpa ekor penjelasan setelah punch (heuristik beku: tidak ada
  kata sambung penjelasan di akhir: 'karena', 'soalnya', 'sebab').
- R19 (SARAN): panjang 110..140 karakter.

Usage: python3 frozen-scorer.py <file>  ->  exit 0 PASS, 1 FAIL.
"""
import sys

DEADLINE_MARKERS = ("deadline", "tenggat", "telat", "terlambat", "menyerahkan")
TAIL_WORDS = ("karena", "soalnya", "sebab", "makanya")


def score(path: str) -> tuple[bool, list[str]]:
    problems: list[str] = []
    try:
        raw = open(path, "rb").read()
    except OSError as e:
        return False, [f"cannot read: {e}"]
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        return False, ["not valid UTF-8"]
    n = len(text)
    if not 1 <= n <= 140:
        problems.append(f"length {n} not in 1..140")
    if not text.strip():
        problems.append("only whitespace")
    if "\n" in text.strip() or "\r" in text:
        problems.append("contains newline (must be one line)")
    # Satu kalimat: tepat satu terminator kalimat di akhir, tanpa
    # terminator di tengah (singkatan dikecualikan secara beku: tidak ada).
    body = text.strip()
    terminators = sum(body.count(c) for c in ".!?")
    if terminators != 1 or body[-1] not in ".!?":
        problems.append(f"not exactly one sentence (terminators={terminators})")
    low = body.lower()
    if not any(m in low for m in DEADLINE_MARKERS):
        problems.append("no explicit deadline marker (R13)")
    words = low.rstrip(".!?").split()
    if words and words[-1] in TAIL_WORDS:
        problems.append("ends with explanatory tail word (R17)")
    if not 110 <= n <= 140:
        problems.append(f"length {n} outside advised 110..140 (R19 SARAN)")
    return (not problems), problems


if __name__ == "__main__":
    ok, probs = score(sys.argv[1])
    print(("PASS" if ok else "FAIL") + f"  {sys.argv[1]}")
    for p in probs:
        print(f"  - {p}")
    sys.exit(0 if ok else 1)
