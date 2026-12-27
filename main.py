"""Your Umbrella Broke in the Rain: one sentence, its funniest excuse.

The umbrella keeps its own ledger: it did not quit in the gust,
it retired at the ninth puddle while its owner texted with a dry
hand, and its third rib has filed for workers' comp. One
sentence, one period, verdict at the end.
"""

import os

LINE = (
    "I did not quit in that gust by the station; I retired at the "
    "ninth puddle you steered me through while texting with your "
    "dry hand, and my third rib has filed for workers' comp."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.endswith(".") and ". " not in LINE, LINE
    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        os.chmod(output_path, 0o644)
    except OSError:
        # Local run outside the gate sandbox: fall back to ./entry.txt.
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        os.chmod("entry.txt", 0o644)
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
