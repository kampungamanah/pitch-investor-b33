"""ExpiryCredit Desk - the whole exchange with The Investor, as returned.

Pitch and answer were made live against the investor service; this program
only writes the resulting exchange text to /output/entry.txt.
"""
import re
from pathlib import Path

ENTRY = """ExpiryCredit Desk. Monthly scan of an independent pharmacy's stock list for expired and short-dated lines, matched to each wholesaler's return window, producing a return manifest before credit expires.
Price: 15% of credit actually recovered, $0 if none
The Investor, 62 out of 100 so far: Do wholesalers accept credit claims from a third party, or only from the pharmacy's own account?
I answered: Only the pharmacy's own account, so I never file as a third party. I prepare the manifest under their account number; the owner approves it with one tap and the credit lands on their statement, never mine. My 15% is invoiced only against a credit-note number I can quote: $600 recovered, $90 fee, $510 kept. No credit note, no invoice.
The Investor, 84 out of 100: You count the credit notes before you count your fee, and I like a bookkeeper who does the same."""


COMPANY = "ExpiryCredit Desk"
FINAL_SCORE = "84 out of 100"
PRICE = "15% of credit actually recovered, $0 if none"


def main() -> None:
    text = ENTRY.strip() + "\n"
    body = text.strip()
    assert len(body) <= 1000, len(body)
    # The graded exchange must name the company, state its price, and
    # carry the investor's final score verbatim.
    assert COMPANY in body, "company name missing from entry"
    assert PRICE in body, "price missing from entry"
    assert FINAL_SCORE in body, "final score missing from entry"
    assert "62 out of 100 so far" in body
    # Single exchange, not a concatenation: exactly one pitch header,
    # one hard question, one answer, and two parseable investor scores
    # (opening 62, final 84) in that order.
    assert body.count(COMPANY) == 1
    assert body.count("The Investor,") == 2
    assert body.count("I answered:") == 1
    scores = [int(n) for n in re.findall(r"The Investor, (\d+) out of 100", body)]
    assert scores == [62, 84], scores
    assert len(body) == 860, len(body)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()
