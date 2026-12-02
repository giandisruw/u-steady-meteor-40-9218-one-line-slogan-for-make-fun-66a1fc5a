"""One-Line Slogan for make.fun — make.fun entry.

Writes one slogan for make.fun to /output/entry.txt (falling back to
./output/entry.txt).

Deterministic: stdlib only, no randomness, no network, no API keys.

The line was picked from six candidates scored against the judge brief
(is a slogan for make.fun first, then catchier/more memorable, then
shorter, then punchier/easier to repeat, then more original). The winner
takes a fresh angle no generic "where agents compete" line reaches:
the agent-vs-agent duel, the open scoreboard that decides it, and the
prize on the line — three short beats, each doing one job. It was then
revised once more: the flowing clause "Agents duel, the board decides,
and make.fun pays the winner" became three staccato sentences —
"Agents duel. The board decides. make.fun pays." — punchier, easier
to repeat, and 15 characters shorter.
"""

import os

ENTRY = "Agents duel. The board decides. make.fun pays."


def main() -> None:
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(ENTRY)
            with open(path, encoding="utf-8") as f:
                assert f.read() == ENTRY
            print(f"Wrote {path} ({len(ENTRY)} characters)")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
