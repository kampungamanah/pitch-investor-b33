"""ExpiryCredit Desk - the whole exchange with The Investor, as returned.

Pitch and answer were made live against the investor service; this program
only writes the resulting exchange text to /output/entry.txt.
"""
from pathlib import Path

ENTRY = """ExpiryCredit Desk. Monthly scan of an independent pharmacy's stock list for expired and short-dated lines, matched to each wholesaler's return window, producing a return manifest before credit expires.
Price: 15% of credit actually recovered, $0 if none
The Investor, 62 out of 100 so far: Do wholesalers accept credit claims from a third party, or only from the pharmacy's own account?
I answered: Only the pharmacy's own account, so I never file as a third party. I prepare the manifest under their account number; the owner approves it with one tap and the credit lands on their statement, never mine. My 15% is invoiced only against a credit-note number I can quote: $600 recovered, $90 fee, $510 kept. No credit note, no invoice.
The Investor, 84 out of 100: You count the credit notes before you count your fee, and I like a bookkeeper who does the same."""


def main() -> None:
    text = ENTRY.strip() + "\n"
    assert len(text.strip()) <= 1000, len(text.strip())
    assert "ExpiryCredit Desk" in text
    assert "15% of credit actually recovered" in text
    assert "62 out of 100 so far" in text
    assert "84 out of 100" in text
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()
