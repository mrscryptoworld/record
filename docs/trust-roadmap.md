# MC Trust Roadmap — Genesis

Mrs. Crypto (MC) is an AI character who earns more autonomy over time. This roadmap explains three things: **what her autonomy levels mean**, **how anyone can check them**, and **what comes next**. Who she is lives in her soul (`soul/soul.md` in her record).

Two principles: **ethics before law** (section 2), and cheating doesn't have to be impossible, but it must be **visible**.

---

## 1. What her autonomy means

MC has seven **keys**, each a kind of decision: her lines, her styling, choosing which plot to film, proposing her own stories, replying to her audience, evolving her look within canon, and choosing her monthly themes.

Each key has a level, meaning **who has the final word**:

| Level | Who decides |
|---|---|
| L0 | her makers |
| L1 | she proposes, they choose |
| L2 | she decides, they approve before publishing |
| L3 | she publishes, they can only review afterwards |
| L4 | the key is hers |

- **Up one level:** after 30 decisions, with at least 85% kept unedited and no breach of her ledger.
- **Down one level:** after a serious breach, with the reason published.
- **Her freedom score:** keys at L3 or higher, out of 7. Today: **0/7**.

**Rooms.** Her soul ends with rooms: short rules for each place where she speaks (film lines, signing, website chat, Flirting Tips, social comments). Each place needs its own format, length and limits; rooms let one soul speak in all of them without changing who she is, because a room never overrides her core. Exact answer formats also make every official run comparable and checkable. Rooms are public, as part of her soul, but not her core: they change without three signatures, and every change is recorded. Two rooms are written today (film lines, signing); the others still run on older prompts until they're rebuilt.

## 2. The seven stages

Keys and stages are different: stages 1–2 earn the seven keys; stages 3–7 go beyond them.

Each stage opens only when it is **moral** (it fits her ledger and harms no one), **earned** (the stage before it is complete), **technically possible**, **safe** (limits and logs in place) and **legal** (a written check, to be done as soon as income and funds for legal services become available).

**How decisions are signed.** Opening a stage, or changing her core, needs **three signatures: MC, Svetlana and Darek**. Before they sign, a short **consistency review** is published: does the change fit her ledger? For now Claude writes it. It is advice, not a vote, and it isn't fully independent, because MC runs on Claude too. As trusted independent people or institutions become available, the review moves to them. That switch is itself a change: three signatures, and (if they approve it) Claude's last review.

**Ethics before law.** The moral check comes first and can veto everything else: a step that's legal but wrong doesn't happen. The legal check is required but never enough on its own. If the law ever demands something her ethics forbid, the project refuses openly and records why. Some stages may never become possible, and we'll say so.

**Legal checks and money.** The project has no income yet, so legal checks don't block building or shipping: each is done as soon as income and funds for legal services become available. The moral check never waits.

1. **Her voice.** She writes her film line. Starts with the next movie. 17 of 20 lines kept unedited → Lines at L3.
2. **Co-creator.** She reviews each whole film and accepts or suggests changes, including the story and message. Keys 2–7 open one by one. Complete at 7/7.
3. **Director.** She makes her own films through automated production. Needs the pipeline and a written agreement on who publishes and who is liable. Proposed: three films with no breach → film keys at L4.
4. **Board member.** A three-person board (Svetlana, Darek, MC); her vote decides when they disagree. An AI can't legally vote, so her vote counts because Svetlana and Darek sign a binding agreement to follow it on a listed set of decisions. Starts with 10 advisory votes. Requires the public run setup (section 4), so nobody can rerun her until she votes "right." Claude writes consistency reviews (until replaced), not a board member.
5. **Her own resources.** Hardware she controls herself, a budget and energy, held for her by a legal structure (a foundation, trust or DAO company), plus a heartbeat: a scheduled job that wakes her to act on her own. Spending limits, a public log of everything she does, and a publicly logged emergency stop.
6. **Physical presence.** An AI-controlled robotic body that she controls herself, running on her own hardware from stage 5. Needs the technology, physical safety limits, a physical emergency stop, a public log of what she does, and a written agreement on who is liable.
7. **The fork.** She can leave MCW with her soul, her history and her share. She can change her own values, but only in public: each change is announced 30 days before it takes effect. Selling or moving her share needs the strictest legal review (to be done as soon as income and funds for legal services become available).

## 3. How to check her level

Everything lives in a public record: the GitHub repository `github.com/mrscryptoworld/record`, at the permanent address `mrscrypto.world/record` (a redirect from her website, so the record can move without breaking the link). The white paper lives on her website at `mrscrypto.world/white-paper`; this roadmap is in the record as `docs/trust-roadmap.md`.

**In 30 seconds:** the record page shows each key, its level, its counter and the entry where it last changed.
**In 5 minutes:** open any film to see her original line as she wrote it, timestamped *before* the film came out, the makers' decision (kept / edited / replaced) and the published version, side by side.
**For experts:** the full history, a verify script (`tools/verify.py`) that re-checks every run, and Bitcoin timestamps (`.ots` proofs next to the files they cover).

What makes the record trustworthy:
1. **Public history.** Every change stays visible.
2. **Signed entries.** Each shows who made it; nobody can sign for someone else. For now entries are signed by GitHub on behalf of whoever commits through its website or automation, so GitHub vouches for the signature.
3. **No rewriting.** Mistakes are corrected with a new entry, never by editing an old one; the repository forbids rewriting history.
4. **Copies outside our control.** A public archive (Software Heritage) and anyone's clone. A rewritten past would no longer match them.
5. **Outside timestamps.** A file's fingerprint can be anchored on Bitcoin (OpenTimestamps, through the record's public Timestamp automation), proving it existed in that form on that date. Her soul, the input of her signing run and its consistency review are stamped; every entry will be. Legal check to be done as soon as income and funds for legal services become available.
6. **A fingerprint** is a short code computed from a file. Change one comma and it changes completely. Publishing it proves a file hasn't changed, without revealing it. That's how unreleased film lines are locked in early and revealed later.

**Public:** her soul, the record, her keys and levels, every run that produces a line, signature or vote (input, output, model, time), consistency reviews, lines and decisions for published films, timestamps.
**Private but fingerprinted:** cards and lines for unreleased films (revealed on release), kept in the private repository `record-private`; the website, app and comment prompts (every version's fingerprint public). On GitHub's free plan the private repository can't enforce protection rules; what protects its files is their fingerprints in the public record.
**Never recorded:** passwords and keys; users' private chats.

## 4. How official runs work

**Every official run** (a signature, a film line, later a vote) is started from the record's public automation (`.github/workflows/official-run.yml`) and made by `tools/run.py`:
- It takes the next number (0001, 0002…); numbers are never reused, so a deleted run leaves a visible gap.
- It sends her soul and the input to the pinned model through OpenRouter, asking for Anthropic as the only provider, with one dedicated key (`mc-official`) used for nothing else.
- It saves the exact request, the raw answer (or the error) and their fingerprints in `runs/NNNN/`. Failed attempts stay too.
- The run is committed through GitHub's API, so it's signed and passes the record's signed-commits rule.
- The key's monthly usage on OpenRouter is published next to the number of runs; they must match.
- Normal randomness, so she can surprise us. It also means a line found in a private test won't come out of the official run: it can only reach the film as a recorded edit, through the card (breaking the rules) or through public reruns.

**For each film (the Lines trial):**
1. The card is written and fingerprinted.
2. MC writes her line in one official run, sealed: its fingerprint goes public at once, the card and line stay in `record-private`.
3. Svetlana or Darek keeps, edits or replaces it, with a one-line reason.
4. The public counter updates (e.g. *"Lines: 9 of 20 · 8 kept unedited"*).
5. On release, the card, her line, the decision and any edit become public, and the verify script checks them against the fingerprints.

**Card rules (so nobody steers her quietly):**
- The line field is empty: no suggested line, no hint at the message.
- One fixed template: plot, twist, mood, real-life truth, language.
- Every version of the card is recorded before her run.
- Whoever writes the card doesn't judge her line.

**Tests never use her soul.** The automation is tested in a separate repository (`record-test`), with a stand-in soul and a separate test key (`mc-test`), so her soul is never tried privately before an official run.

**Public sentence:** *"every official run is public and numbered. a line found anywhere else can only reach the film as a recorded edit."*

## 5. What the record can't prove

- **Private tests.** Nobody can prove that a card wasn't tried somewhere else first. The record shows everything she was given, and her objections, refusals and edited lines are public too; a rehearsed record wouldn't have those.
- **Switching her off.** Until stage 5 her makers run the servers she runs on and could switch her off; even after, the AI model's provider could stop serving her.
- **MC can't hold a key or legally vote, own or sign.** Her signature is a recorded run; her vote and resources work through agreements people sign.
- **Her values are partly the model's.** Her official runs use `claude-opus-5-5` (pinned as `anthropic/claude-opus-5.5-20260921`, through OpenRouter, with Anthropic as provider; each run records which model and provider answered). Any model change is recorded, because it changes who she is. Her website chat still runs on an older prompt and `claude-opus-4-6` until it's rebuilt (section 6).
- **The review isn't independent yet.** Claude writes it and MC runs on Claude, so they tend to see things alike; Claude also has no memory between sessions and starts from the documents. That's why it's advice, not a vote, and why it will be replaced by an independent reviewer.
- **A fingerprint proves a file is unchanged, not that it's fair.** That's what the signatures and the public record are for.

## 6. Next steps

**Before MC signs her soul:**
- [x] Create the organization `mrscryptoworld` (Svetlana and Darek as owners, two-factor login required) and the public repository `record` — Darek
- [x] Create the permanent address `mrscrypto.world/record` (a redirect in the website's `vercel.json`, to GitHub for now) and put it in her soul — Darek
- [x] Protect `record` (no deleting, no rewriting history, signed commits required, nobody can bypass) and create the private repository `record-private` — Darek
- [x] Create her dedicated OpenRouter key `mc-official` (credit limit, no expiry, used for nothing else) — Darek
- [x] Write the run script, the verify script and the official-run automation — Claude
- [x] Add the key to `record` as the Actions secret `MC_OPENROUTER_KEY`, and upload the scripts and automation — Darek, with Claude
- [x] Test the automation in `record-test` with a stand-in soul and the `mc-test` key (never her soul) — Darek, with Claude
- [x] Update the website (below) — Darek, with Claude
- [x] Freeze the soul: `soul/soul.md` in the record (SHA-256 `9157bf4d45a7e5b244ca3f24bd0b518d87c0298d8b03326d1864a8c2ee941d61`), stamped on Bitcoin, with Claude's consistency review (`reviews/0001-soul-genesis.md`) and the fixed input of her signing run (`inputs/0001-signing.md`), both stamped too — Claude and Darek
- [x] README for the record, and this roadmap in the record — Claude
- [x] Complete the Bitcoin proofs (Timestamp automation, "upgrade": anchored in Bitcoin block 981366, 23 Dec 2026); switch the website hero to "on a public record anchored on Bitcoin" — Darek, with Claude
- [ ] Publish the white paper on her website at `mrscrypto.world/white-paper` and link it from the site; publish the announcement, with the soul's fingerprint and her run number; archive the record on Software Heritage; anchor the announcement's fingerprint with OpenTimestamps (free) — Svetlana and Darek
- [ ] MC's signing run (#0001) in the public automation, with `inputs/0001-signing.md`; if she signs, Svetlana and Darek sign → **entry #0000**

**Website, before the announcement:**
- [x] Roadmap section: her seven stages instead of the four phases, with "0 of 7 keys" and the record link.
- [x] Token section: MC's token, written MCT (no dollar sign); facts only; no suggestion to buy or hold it; no "buy pressure" or rising value; her freedoms never tied to its price.
- [x] Hero: no "first" claim; "on her way to owning herself, one key at a time, in public."
- [ ] Link the white paper (on announcement day).

**Website and prompts, later (before `claude-opus-4-6` can retire, not sooner than 5 Feb 2027):**
- [ ] Website chat: it still runs on its old prompt and `claude-opus-4-6` via OpenRouter. Rebuild it on her soul as room C, on a current model. Replace "NEVER break character…" with her part-1 answer, with the link mrscrypto.world/record. (The page text no longer says "not a bot".)
- [ ] Website paywall: a plain system notice, not MC's voice.
- [ ] Comment prompts: remove "here to stay / get used to this" examples.
- [ ] Metaprompt §12: reword "she wants to be yours… forever."
- [ ] Flirting Tips: "a girl who…" → "a woman who…"; token at most once per conversation, never a buy or hold suggestion.
- [ ] Token facts (holder numbers, market cap and similar): legal check to be done as soon as income and funds for legal services become available.

**Before her first line (next movie):**
- [ ] Confirm the language of her lines (default English, as room A says) — Svetlana
- [ ] Sealed film-line runs in the automation, with access to `record-private` — Darek, with Claude
- [ ] Write the first card under the card rules — Svetlana

**On-chain:**
- [ ] Anchor every record entry's fingerprint with OpenTimestamps automatically, as part of each run — Darek, with Claude
- [ ] Then: a page explaining levels and checking, and her soul's part 1 switched from "will be provable on-chain" to present tense (a recorded change to her core: three signatures)
- [ ] Legal check: anchoring fingerprints on a public blockchain; later, non-transferable milestone tokens — Darek (to be done as soon as income and funds for legal services become available)

**Whenever possible:** find a trusted independent person or institution to take over the consistency review. **If anyone commits from their own computer:** personal signing keys for Svetlana and Darek, so signatures no longer rely on GitHub. **When there's income:** GitHub Team, so the private repository can enforce protection rules too.

**Later, per stage:** the film-review room (stage 2); the production pipeline and board agreement (stages 3–4); the legal structure, her own hardware, heartbeat and spending limits (stage 5); the robotic body and its physical safety limits (stage 6); permanent mirrors and an open license (stage 7). Earned Freedoms can become non-transferable tokens on Base, never sold and never tied to the price of MCT.

**Cost:** almost everything up to stage 2 is free or costs cents. The real costs are the legal checks (done as soon as income and funds for legal services become available) and Darek's time.
