"""Funniest one-line excuse for hitting snooze: a cat-pillow legal appeal."""

import os

# One line, 123 characters, within the 140-character limit.
ENTRY = (
    "Five more minutes, alarm: my cat used my face as a pillow for 6 hours, "
    "so I'm legally furniture until she signs my release."
)


def main():
    # ENTRY_OUT names the output directory for entry.txt.
    out_dir = os.environ.get("ENTRY_OUT", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
