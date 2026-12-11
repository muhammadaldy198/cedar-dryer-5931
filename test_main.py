# SPDX-License-Identifier: MIT
"""Exercise the entrypoint and check the text it deposits."""

import subprocess
import sys

WANTED = "DRY_COMPLETE: the dryer finished and my shirt now fits only the doll."


def run_it() -> str:
    done = subprocess.run(
        [sys.executable, "main.py"], check=True, capture_output=True, text=True
    )
    assert done.returncode == 0
    with open("/output/entry.txt", encoding="utf-8") as handle:
        return handle.read()


def verify() -> None:
    raw = run_it()
    rows = raw.split("\n")
    assert rows[-1] == "" and len(rows) == 2, "exactly one terminated line required"
    text = rows[0]
    assert text == WANTED, "shipped line changed"
    # standalone gate facts, checked in the same run the grader shape needs
    assert len(text.encode("utf-8")) == len(text), "must stay plain ASCII"
    assert text.endswith("doll."), "pivot closes the sentence"
    assert 1 <= len(text) <= 180, "outside the grader gate"
    assert text == text.strip() and text.strip(), "blank output"
    assert text.count(".") == 1, "must stay a single sentence"
    assert "!" not in text and "?" not in text, "no extra sentence marks"
    tokens = text.split()
    assert len(tokens) == 12, "expected twelve words"
    assert tokens[0] == "DRY_COMPLETE:", "code first"
    assert tokens[-1] == "doll.", "pivot word last"
    for stale in (
        "NO_INTERNET",
        "Wi-Fi",
        "still gone",
        "OUT_OF_SERVICE",
        "elevator",
        "brick wall",
        "password",
        "401:",
        "SYNC_COMPLETE",
        "RESTORE_COMPLETE",
        "Budget_final_v2",
        "HAMSTER",
        "soda",
        "umbrella",
        "dry.",
    ):
        assert stale not in text, f"stale fragment: {stale}"
    print(f"ok: {len(text)} chars, {len(tokens)} words, one sentence, pivot last")
    print(text)
    assert text.startswith("DRY_COMPLETE:"), "completion code opens the line"


if __name__ == "__main__":
    verify()
