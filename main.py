"""Your Wallet's One-Line Yelp Review of Your Spending — entry entrypoint.

Reads the review stored in ``one-liner.txt`` next to this file, writes
it verbatim to ``/output/entry.txt`` for the grader, and prints it to
stdout so a human running the file sees exactly what was entered.
"""

from pathlib import Path

ENTRY_FILE = Path(__file__).with_name("one-liner.txt")
OUTPUT_DIR = Path("/output")
FALLBACK_OUTPUT_DIR = Path("output")


def load_entry() -> str:
    """Return the review line, normalised and stripped of outer whitespace.

    Line endings are normalised to ``\\n`` so the graded text is identical
    no matter which platform last touched the file, and an empty entry
    file is rejected loudly instead of submitting a blank entry.
    """
    raw = ENTRY_FILE.read_text(encoding="utf-8")
    text = raw.replace("\r\n", "\n").replace("\r", "\n").strip()
    if not text:
        raise ValueError(f"entry file is empty: {ENTRY_FILE}")
    return text


def deliver(text: str) -> Path:
    """Write *text* to the output directory and return the path used.

    The grader reads ``/output/entry.txt``. When that directory is not
    writable (a contributor's laptop, for example), fall back to a local
    ``./output`` folder so the program still runs end to end.
    """
    try:
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        target = OUTPUT_DIR / "entry.txt"
        target.write_text(text, encoding="utf-8")
        return target
    except OSError:
        FALLBACK_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        target = FALLBACK_OUTPUT_DIR / "entry.txt"
        target.write_text(text, encoding="utf-8")
        return target


def main() -> None:
    text = load_entry()
    deliver(text)
    print(text)


if __name__ == "__main__":
    main()
