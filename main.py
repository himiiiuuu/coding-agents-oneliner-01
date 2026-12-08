#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents — make.fun entry.

Writes a single system-prompt line for AI coding agents to /output/entry.txt.
The line targets a real failure mode: calling hallucinated APIs that were
never defined anywhere the agent can see.
"""

import os

SENTENCE = (
    "Before calling any function or API you haven't seen defined here, "
    "check its real definition or docs for the exact signature; "
    "if you can't verify it, say so instead of inventing it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
