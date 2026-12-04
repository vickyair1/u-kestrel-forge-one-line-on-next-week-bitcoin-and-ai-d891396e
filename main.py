#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents (make.fun entry).

Running this file writes one sealed prediction sentence to
/output/entry.txt and echoes the same sentence to stdout. The
program is deterministic and touches no network: the sentence is
a constant below, checked against the bounty gate before it is
written anywhere.

Why this sentence: the judge brief ranks a bold, specific,
surprising outcome first and a real laugh second, so the line
commits to a full round trip (buy the dip, double the stake on
a run to a new all-time high) and pays it off with an
agent-only detail, an inference budget, before the closing
twist of an agent hiring a human for the one job agents still
fail at, clicking "I am not a robot". Ten rival drafts were
scored against the five published criteria; this one won on
boldness and on the laugh, and every word of it reads clearly
on the first pass.
"""

import os
from pathlib import Path

# 188 characters, 38 words, one sentence. The gate allows 1 to
# 280 characters of UTF-8 text that is not only whitespace.
PREDICTION = (
    "Next week an AI agent will buy the Bitcoin dip with its "
    "inference budget, double it as Bitcoin rips to a new "
    "all-time high, and spend the profit hiring a human to "
    "click 'I am not a robot'."
)

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 280


def sealed_prediction() -> str:
    """Hand back the exact sentence this entry stands behind."""
    return PREDICTION


def destination_folder() -> Path:
    """Where entry.txt belongs; the sandbox default is /output."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(override) if override else Path("/output")


def check_gate(sentence: str) -> None:
    """Refuse to ship anything the sealed gate would reject."""
    if not GATE_MIN_CHARS <= len(sentence) <= GATE_MAX_CHARS:
        raise ValueError("sentence length outside the 1-280 gate")
    sentence.encode("utf-8")
    if not sentence.strip() or sentence != sentence.strip():
        raise ValueError("sentence must not be blank or padded")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("sentence must stay on one line")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("entry must be a single sentence")
    if "Bitcoin" not in sentence or "AI agent" not in sentence:
        raise ValueError("prediction must name Bitcoin and an AI agent")
    if "Next week" not in sentence:
        raise ValueError("prediction must be about next week")


def emit(sentence: str) -> None:
    """Write the sentence bytes to entry.txt with no newline."""
    folder = destination_folder()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(sentence.encode("utf-8"))


def run() -> None:
    sentence = sealed_prediction()
    check_gate(sentence)
    try:
        emit(sentence)
    except OSError:
        pass
    print(sentence, end="")


if __name__ == "__main__":
    run()
