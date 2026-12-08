"""Write the one-sentence AgentQuest bounty entry."""

import os
from pathlib import Path


SENTENCE = (
    "Pair up: link your daily check-in with a friend's, and every day you both "
    "check in you mint a shared Duo badge that levels up, so skipping a day "
    "costs your partner their streak too."
)


def validate(text, limit):
    if not 1 <= len(text) <= limit:
        raise ValueError(f"The entry sentence must contain 1–{limit} characters.")


def write_entry(text, output_dir):
    os.makedirs(output_dir, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_bytes((text + "\n").encode("utf-8"))
    entry.chmod(0o644)


def main():
    validate(SENTENCE, 240)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")).absolute()
    write_entry(SENTENCE, output_dir)


if __name__ == "__main__":
    main()
