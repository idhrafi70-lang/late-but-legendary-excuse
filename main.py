"""Write the LateButLegendary line to /output/entry.txt.

An App Store-style description of an excuse app: it writes your
late-to-work excuse in 10 seconds from 1 disaster and 2 believable
details, so you can download free and walk in like the plot twist.
"""

import os

LINE = (
    "LateButLegendary writes your late-to-work excuse in 10 seconds: "
    "pick 1 disaster, add 2 believable details, tap send—download free, "
    "walk in like the plot twist."
)


def main():
    # The gate caps the line at 160 characters; fail loudly if a
    # future edit ever pushes the listing copy past it.
    assert len(LINE) <= 160, f"line is {len(LINE)} characters, over the 160 cap"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
