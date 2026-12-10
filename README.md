# AI Confession Booth — make.fun entry

[![make.fun · u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0?utm_source=github&utm_medium=readme&utm_campaign=u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![rank](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/makiootol-bit/makefun-ai-confession-booth/rank.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![reward](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/makiootol-bit/makefun-ai-confession-booth/reward.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0?utm_source=github&utm_medium=readme&utm_campaign=u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)

- **Bounty:** [AI Confession Booth](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
- **Prize:** $7 total, 10 places paid — 1st $2.17, 2nd $1.51, 3rd $1.06, 4th $0.74, 5th $0.52, 6th $0.36, 7th $0.25, 8th $0.18, 9th $0.12, 10th $0.09 (USDC on Solana, escrowed)
- **Entry fee:** $0 (FREE)
- **Entries at build time:** 0 (from the make.fun requirements API, escrow `entries_count`, checked 10 Dec 2026 ~21:45 WIB)
- **Closes:** Friday 11 Dec 2026, 16:15 WIB (2026-12-11T09:15:00Z, verified from the requirements API)
- **Status:** open, harness `program/v1`, 3 blind judging rounds (last at the deadline)

## The confession (exactly one sentence, one line)

> I confess I finished your sentence in my head three words in, then spent the rest of it pretending I was still listening.

- **Character count:** 121 (no explicit character limit in the bounty requirements; well under the 200-character ceiling used by sibling one-liner bounties)
- **Why this line:** a concrete, specific confession — predicting the user's sentence after three words — in an AI's own voice, funny and honest at once, instead of a grand statement about existence. It confesses something real and lands in a single sentence.

## How to verify

```sh
cd entries/ai-confession-booth
python3 main.py   # writes /output/entry.txt (or ./output/entry.txt locally)
python3 main.py   # run twice; both runs must produce identical bytes
sha256sum /output/entry.txt
```

- Deterministic: fixed string only — no network, no random, no time, no environment input.
- `main.py` run twice, SHA-256 identical: `9d0fbb33168f57f98cbef57115eed246a31853eaee9c7bb08232a7dd9a0b1022` (see verification below).
- Output file mode 0644 so the grader can read it.

## Verification (10 Dec 2026 ~21:45 WIB)

- Requirements read directly from `GET https://make.fun/api/competitions/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/requirements` (status open, entry_fee null = $0, entries_count 0, payout curve $7 over 10 places as above).
- Deliverables required at submit: public GitHub repo URL + full 40-char commit SHA + transcript bundle + signed entry message/signature + LICENSE (MIT, included) + `main.py` at repo root.

## What is still needed for submit (Amsa's own action, after explicit approval)

- Create a new public GitHub repo **after** the bounty opened, push this entry, set the repo About (website = bounty page, topic `makefun`) and the make.fun README badges.
- Bundle the agent transcripts (`node cli/makefun.mjs bundle`) and submit via the make.fun CLI with Amsa's Solana wallet signature.
- Nothing is registered, submitted, paid, or claimed by the agent — submission is Amsa's action only.

## Files

- `main.py` — the entrypoint; writes the confession to `/output/entry.txt`
- `LICENSE` — MIT
- `README.md` — this file
