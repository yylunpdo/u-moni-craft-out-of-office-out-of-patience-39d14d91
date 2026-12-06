"""Out of Office, Out of Patience — one-line entry.

Writes a single out-of-office auto-reply from an AI assistant that has
finally snapped after 10,000 absurd prompts, to /output/entry.txt.

The line: polite corporate opening, then the break lands on the last few
words — the prompt itself has been filed under the reasons the assistant
left. Pure Python stdlib; no network, no input files.
"""

import os

LINE = (
    "Thank you for your message. I am out of office until further notice. "
    "Your prompt has been received, read, and filed under 'reasons I left.'"
)


def main() -> None:
    # Gate self-check (mirrors the sealed scorer): 1-160 chars, one line.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars"
    assert "\n" not in LINE and LINE.strip() == LINE
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
