"""The Alarm Clock's Funniest Excuse.

Prints the single excuse (81 characters) and also writes it to the
harness output file, /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

EXCUSE = (
    "I rang at six. Your dream was at the plot twist \u2014 "
    "I stayed to find out whodunnit."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 100, "entry must be 1-100 characters"
    assert "\n" not in EXCUSE, "entry must be a single line"
    assert EXCUSE == EXCUSE.strip(), "entry must not be only whitespace"
    # 81 characters / 83 bytes: the em dash is one character, three bytes,
    # and short beats the 90+ char leaders on the byte tie-break.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(EXCUSE)
    except OSError:
        # The printed line is the entry; never let a missing output
        # directory hide it.
        pass
    print(EXCUSE)


if __name__ == "__main__":
    main()
