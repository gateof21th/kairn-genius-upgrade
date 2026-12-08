#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun entry.

Writes one vivid sentence (<= 180 chars) naming the single best
real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl, to /output/entry.txt.
"""

import os

# Final: the Kewpie emulsion, with the off-the-heat technique that makes
# it chef-credible and the sensory payoff spelled out.
LINE = (
    "Whisk one spoonful of Kewpie mayo into the broth off the heat: it blooms "
    "into a silky, pearly emulsion that coats every springy strand, tasting "
    "like slow-simmered tonkotsu."
)

MAX_CHARS = 180


def render() -> str:
    text = LINE.strip()
    assert text, "entry must not be blank"
    assert "\n" not in text, "entry must be a single line"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, cap is {MAX_CHARS}"
    return text


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(render())


if __name__ == "__main__":
    main()
