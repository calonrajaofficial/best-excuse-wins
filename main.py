"""Best Excuse Wins entrypoint — writes the winning excuse to /output/entry.txt.

Line (127/140 chars): rule of three — two ordinary deadline-killers, then a
cat who files for overtime. Specific, sayable out loud, punch at the end.
"""

import os

LINE = "My deadline died of three causes: a 47-tab browser, a 'quick' meeting, and a cat who sat on my keyboard and filed for overtime."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line must be 1..140 chars, got {len(LINE)}"
    # Gate hardening (RULES §The gate): one line, one sentence — enforce in
    # code, not only in the scorer, so a future edit cannot silently break
    # the gate while the length assert still passes.
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only whitespace"
    assert sum(LINE.count(c) for c in ".!?") == 1, "line must be one sentence"
    assert LINE[-1] in ".!?", "line must end with sentence punctuation"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        back = f.read()
    assert back == LINE, "round-trip mismatch"


if __name__ == "__main__":
    main()
