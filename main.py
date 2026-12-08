"""AgentQuest one-sentence growth idea.

Writes a single sentence to entry.txt: turn the daily check-in into a
reward chain by adding a streak badge that unlocks only after seven
consecutive daily check-ins, so each check-in feels like progress
toward a badge worth minting.
"""

import os

ENTRY = (
    "Add a streak badge to AgentQuest that can only be minted after "
    "seven consecutive daily check-ins, so each check-in feels like "
    "progress toward a badge worth claiming."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
