import os
from pathlib import Path


SENTENCE = (
    "Pair up: link your daily check-in with a friend's, and every day you both "
    "check in you mint a shared Duo badge that levels up, so skipping a day "
    "costs your partner their streak too."
)


def main():
    if not 1 <= len(SENTENCE) <= 240:
        raise ValueError("The entry sentence must contain 1–240 characters.")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")).absolute()
    os.makedirs(output_dir, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_bytes((SENTENCE + "\n").encode("utf-8"))
    entry.chmod(0o644)


if __name__ == "__main__":
    main()
