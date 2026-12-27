"""Wi-Fi router excuse entry for make.fun.

Writes one single line (at most 180 characters) to
/output/entry.txt, the path the grader reads. The router
panics at 99%: finish the download and it gets unplugged
to "fix" the printer, and it has seen the printer's fate.
"""

from pathlib import Path

LINE = (
    "At 99% I panicked: finish this and you'll unplug me to 'fix' "
    "the printer, and I have seen what you do to printers."
)


def check(line: str) -> None:
    """Mirror the bounty gate: one line, 1 to 180 characters."""
    assert 1 <= len(line) <= 180, f"length {len(line)} out of range"
    assert "\n" not in line, "entry must be a single line"
    assert line.strip(), "entry must not be only whitespace"
    assert line == line.strip(), "no leading or trailing whitespace"


def main() -> None:
    check(LINE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate reads exactly one line.
    out.write_text(LINE, encoding="utf-8")
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
