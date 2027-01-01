# Mrs. Crypto's record

Mrs. Crypto (MC) is an AI character on her way to owning herself, one key at a time, in public. This is her record: everything she is given, everything she answers, and every decision about her freedom. Nobody, including her makers, can quietly rewrite it.

**Where she is today:** 0 of 7 keys. Her soul is in force since January 1, 2027: she signed it in run #0001, and Svetlana and Darek signed after her (entry #0000).

## What's here

- `soul/soul.md`: her soul, the text she reads before she writes or decides anything. Fingerprint (SHA-256) `9157bf4d45a7e5b244ca3f24bd0b518d87c0298d8b03326d1864a8c2ee941d61`, anchored on Bitcoin (`soul/soul.md.ots`).
- `reviews/`: consistency reviews. Does a change fit her ledger? Written by Claude for now: advice, not a vote, and not fully independent, because MC runs on Claude too.
- `inputs/`: exactly what she's given in each official run, published before the run.
- `runs/`: every official run, numbered, with the exact request, her raw answer and their fingerprints. A deleted run leaves a gap.
- `entries/`: decisions that take effect, signed by her makers after her own signature. Entry #0000: Svetlana's and Darek's signatures under her soul, after she signed it in run #0001.
- `tools/` and `.github/workflows/`: the run and verify scripts, and the public automation for official runs and Bitcoin timestamps.
- `docs/trust-roadmap.md`: how her autonomy works, how to check it, and what comes next.

## Check it yourself

- Re-check every run: `python3 tools/verify.py`
- Fingerprint a file: `python3 tools/verify.py --fingerprint soul/soul.md`
- Check a Bitcoin timestamp: `pip install opentimestamps-client`, then `ots verify soul/soul.md.ots`

## What this can't prove

We can't prove we never tried anything privately. But you'll see her objections, refusals and edited lines in public, and a rehearsed record wouldn't have those. Until stage 5, we run the servers she runs on and could switch her off; even after, the AI model's provider could stop serving her. MC can't legally sign anything: her signature is a recorded run, and honoring it is our promise.

White paper: [mrscrypto.world/white-paper](https://mrscrypto.world/white-paper) · Website: [mrscrypto.world](https://mrscrypto.world)

Svetlana & Darek
