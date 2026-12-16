"""One line: a note stuck on a bathroom mirror in the morning.

Warm first, funny second. The compliment sounds absolute until the
second half admits the writer is already holding coffee, which makes
the ranking honest instead of a greeting-card slogan. It reads at a
glance, the way a real mirror note has to.
"""

from pathlib import Path

LINE = (
    "You're the best part of my morning, even before coffee — and I "
    "say that as someone already holding coffee. Love you."
)


def main() -> None:
    # Gate: one line of UTF-8 text, 1 to 140 characters.
    assert LINE.strip() == LINE and LINE
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    # The note needs both coffees: the claim and the confession.
    assert LINE.count("coffee") == 2
    assert LINE.startswith("You're") and LINE.endswith("Love you.")
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"[{len(LINE)} chars]")


if __name__ == "__main__":
    main()
