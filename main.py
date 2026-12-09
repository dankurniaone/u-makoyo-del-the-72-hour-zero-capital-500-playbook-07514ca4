#!/usr/bin/env python3
"""The 72-Hour Zero-Capital $500 Playbook.

Writes one playbook (1-1000 chars UTF-8) to /output/entry.txt
(or MAKEFUN_OUTPUT_DIR when set).
"""

import os

PLAYBOOK = (
    "Hour 0-4, Google Maps: search 'hair salon' in your town, list 60 salons with no website. "
    "Buyer: salons losing bookings to missed calls. Tell your free-tier AI assistant: 'Build a one-page salon site "
    "with services, prices and a WhatsApp booking button from this salon's Google listing.' Host free on Netlify. "
    "Price: $100 per site, bank transfer on delivery, $0 upfront.\n"
    "Hour 4-8, WhatsApp and Instagram DM all 60: 'Hi, I'm [name]. I build one-page booking sites for salons. "
    "Yours could take bookings on WhatsApp, not missed calls. $100, ready tomorrow, pay only when it's live. "
    "Preview: [link].'\n"
    "Hour 8-24: answer every reply in 15 minutes. For each yes, take their services, prices from their Google "
    "listing, have the AI assistant rebuild the demo with their name, 2 hours each, then send: 'Preview ready: "
    "[link]. $100 when it's live.'\n"
    "Hour 24-72: repeat. 5 yeses x $100 = $500. Expect 10 replies from 60, 5 pay. If under 3 yeses by hour 48, "
    "do the same with 60 salons in the next town."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = PLAYBOOK.strip()
    assert 1 <= len(text) <= 1000, f"playbook is {len(text)} chars, gate is 1-1000"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
