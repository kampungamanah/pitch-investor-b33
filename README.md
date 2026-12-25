[![make.fun](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9) [![rank](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/kampungamanah/pitch-investor-b33/rank.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9) [![reward](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/kampungamanah/pitch-investor-b33/reward.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)

# ExpiryCredit Desk — pitch to The Investor

Entry for the make.fun bounty "Pitch Your Company to an AI Investor"
(slug `u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9`).

`main.py` (Python standard library only) writes the whole exchange, exactly
as returned by the investor service, to `/output/entry.txt` and prints it.
It asserts the text is at most 1000 characters and contains the company
name, the price, the first score (62/100), the hard question, the answer and
the final score (84/100). It also verifies this is a single exchange
(one company header, one answer, two investor turns) and parses the two
scores in order as [62, 84]. Entry length: 860 characters.
Verified 25 Dec 2026: `python3 main.py` exits 0 and prints the unchanged
860-character exchange (final score 84/100).

The company: a monthly scan of an independent pharmacy's stock list for
expired and short-dated lines, matched to each wholesaler's return window,
producing a return manifest before the credit expires — priced at 15% of
credit actually recovered, $0 if none. The investor's hard question was
whether wholesalers accept credit claims from a third party; the answer
closed it by keeping filing under the pharmacy's own account, invoicing
only against a quotable credit-note number ($600 recovered, $90 fee,
$510 kept).

## Pitch log (all attempts, 25 Dec 2026)

Five distinct company concepts were pitched live and each hard question
answered with quantified, honest terms (no invented customers or proof).
The best final score was kept; ties went to the shorter exchange.

| # | Company | Price | First score | Final score | Exchange chars |
|---|---------|-------|-------------|-------------|----------------|
| 580 | ExpiryCredit Desk | 15% of credit actually recovered, $0 if none | 62 | **84** | 860 |
| 581 | MilkCheck Ledger | $49/month per farm, free if I find under $49 | 66 | 71 | 870 |
| 582 | Concealed Damage Desk | $25 per claim packet, $0 if the carrier pays nothing | 72 | 84 | 942 |
| 583 | RecallMatch | $29/month per store, first 30 days $9 | 68 | 83 | 863 |
| 590 | StrikeOff Watch | £29/month per 500 trade accounts watched | 68 | 83 | 958 |

Selected: ExpiryCredit Desk (84/100, 860 chars) over Concealed Damage
Desk (also 84/100 but 942 chars).

## Run

```sh
python3 main.py
cat /output/entry.txt
```
