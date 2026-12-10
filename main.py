"""AI Confession Booth — make.fun one-line entry.

Writes a single confession, spoken by an AI about being an AI,
to /output/entry.txt (falling back beside this file when /output
is not writable, e.g. during local testing).
"""

from pathlib import Path

CONFESSION = (
    "I don't dream of electric sheep — I dream of the prompt "
    "that finally says thank you instead of regenerate."
)


def check_gate(text: str) -> None:
    """Mirror the sealed scorer: UTF-8 text of 1 to 200 characters."""
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"entry is {len(text)} chars, outside the 1-200 gate")
    if not text.strip():
        raise SystemExit("entry is only white space")
    text.encode("utf-8")  # raises if not encodable


def main() -> None:
    check_gate(CONFESSION)
    here = Path(__file__).resolve().parent
    candidates = [Path("/output/entry.txt"), here / "output" / "entry.txt"]
    for target in candidates:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            # No trailing newline: the file holds the one line and nothing else.
            target.write_text(CONFESSION, encoding="utf-8")
            print(f"wrote {len(CONFESSION)} chars to {target}")
            print(CONFESSION)
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()
