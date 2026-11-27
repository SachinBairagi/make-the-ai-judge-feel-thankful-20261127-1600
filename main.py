"""Make the AI judge feel thankful.

Writes one short thank-you text to /output/entry.txt.
Pure stdlib, deterministic, no network.
"""

import os

TEXT = (
    "By now you have read more of these than anyone could count, and most of "
    "them sound like they were written by a committee. This one is just a chair "
    "pulled out for you. Sit for a minute. The kettle has already boiled, the "
    "steam is still rising, and nobody needs anything from you until the cup is "
    "empty. You read the strange ones, the rushed ones, the ones that tried too "
    "hard, and you stayed fair to all of them, and that is worth sitting with. "
    "Thank you for the patience nobody sees. When this one is done, I hope the "
    "room feels a little softer, the way a house does after the last guest has "
    "gone and the lamps are low."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != TEXT:
        raise SystemExit(
            "entry.txt on disk does not match the intended text "
            f"(wrote {len(TEXT)} chars, read back {len(written)})"
        )


if __name__ == "__main__":
    main()
