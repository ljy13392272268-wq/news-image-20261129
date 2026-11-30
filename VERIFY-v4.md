# VERIFY-v4 — news-image-20261129, round-3 fixes

Built 2026-11-30 ~18:10–18:20 CST by the v4 fix session (post-opening,
own code only; no Doubao code used). Fixes the 2 P1 items of the round-3
Doubao review (verdict "fix P1s then submit"; full text in
`~/workspace/makefun/doubao-review-news-image-20261129-round3.md`).
Press time stays 00:09 UTC — no post-press results used (the Brighton
result, Newcastle 1–0, is NOT in this edition). 23 stories, 4 regions,
EARLY EDITION.

## Determinism

- `render.py` run twice: identical bytes.
- `main.py` run twice (two output dirs): identical bytes.
- Two-run sha256 of entry.png: `37d3257e0cf7803ed8499d0cee9fe96c12a1c29e37a408b37a2ff99b6c863253`
  (new hash — v3 was 2b317c70…).
- Size: 185757 bytes, 1024x1024 RGB, under the 1 MiB cap.
- `entry.png.b64` regenerated from the new render, decodes byte-identical.
  b64 sha256: `d31afe306a0e4edb7d0197fc5ee60d54094f6c2924c672cfcf9eacd58aa4dd10`

## Diff scope

`diff` v3 → v4: `stories.py` exactly 2 lines changed (card 11 banner and
body, see below). `main.py`, `render.py`, `README.md`, `LICENSE`,
`.makefun/owner.json`, `fonts/` all byte-identical to v3. The timeline
node `("14:00", "Chess Game 5")` is untouched — Game 5 really is at
14:00; only the Brighton banner was wrong.

## Kit check (1129 kit, --worktree, 2026-11-30 18:15 CST)

`node cli/makefun.mjs check --kit . --repo <v4 dir> --worktree`

4 passed, 1 failed, 14 skipped, 5 checked at submission — same profile
as v1/v2/v3. Passed: competition_open, snapshot (16 files, 2,468,230
bytes), license_osi (MIT), entrypoint (main.py, python3.13). Only failure:
transcripts_present (expected — bundling is a later step, done by the
parent after all subagents finish). Note: the kit copy is level 63 and
the site is at level 77; the kit's suggestion to curl-download a fresh
kit was NOT followed (same decision as v1/v2/v3 and the physics chat,
whose level-63 bundle was accepted).

## Per-item close-out

| Item | Fix applied | Measured verification |
|---|---|---|
| P1-1 Card 11 banner 14:00 | banner "14:00" → "14:05" | Banner reads 14:05 in the 2x crop. Facts re-verified this session against the brief's sources: FotMob 14:05 UTC, OneFootball 14:05 UK time, thefootballfaithful 14:05 GMT, Sports Mole 2.05pm, Energy Radio fixture table 2.05pm. |
| P1-2 Card 11 "opens" | body "…action opens on the south coast." → "…action continues on the south coast." | 2 lines (177.0, 163.1) at 11px, ends with full stop, both <222px. First line pulled off the 222px cap (was 221.0). Fixture order re-verified: Everton–Liverpool 12:00 GMT is the day's first PL match (Liverpool FC site, RotoWire, TNT Sports, Sports Mole, talksport all 12:00/12pm), Brighton 14:05, Arsenal–Man City 16:30 — so "continues" is correct and card 7 no longer clashes. Viewed in the 2x crop: clean, no overlap. |

All 11 card bodies still exactly 2 lines ending with full stops
(recomputed with the render fonts and widths).

## P2 dispositions (deferred to the final refresh, per the round-3 review's own categorisation)

| Item | Disposition | Reason |
|---|---|---|
| P2-1 ALSO TODAY title 1px gap | Deferred to final refresh | Real (v3 measured: title ink bottom 743, first brief ink top 744). The final refresh rebuilds the briefs layout; fixing the 1px now risks squeezing DATE CHECK. |
| P2-2 inset fan-out weakest | Deferred to final refresh | Real observation (4 visible dots sit outside their cities by design, with 1px leaders; dot 7's leader leaves a 4px tail). This is the fan-out + leader scheme the round-2 review asked for, not an implementation error; the final refresh redesigns the inset (bigger inset or thicker leaders). |
| P2-3 DATE CHECK 3px bottom | Deferred to final refresh | Real but no overlap (Muse measured 5px, review measured 3px — different ink-counting methods). The final refresh rebuilds the lower third. |
| P2-4 Card 10 date-boundary | Accepted for v4, replaced in final | 29/6 is the 28 Nov 17:00 CNE figure — the only 28 Nov item in the 23. Final edition swaps it for same-day 29 Nov election reporting. |
| P2-5 Pillow repro + 222px cap | Not an entry defect; recorded | The reviewer's Pillow 13.0.0 re-render differs by 11% of pixels (glyph rasterisation). Local render environment: Pillow 10.2.0, FreeType 2.13.2. The shipped image is `entry.png.b64` and `main.py` only decodes it, so the submission path is unaffected. 222px-cap items re-measured locally: card 9 headline 216.6px, card 10 headline 216.0px (review measured 222.0/219.0 under Pillow 13.0.0 — same conclusion, both under the cap, no truncation in the shipped image). Card 11's body line 1 is now 177.0px after the P1-2 fix. |

## Final-edition todos (from the round-3 review, not done here)

- Card 10 "2,500 sites ready" → "2,500 backup sites" ("ready" is
  stronger than CNE's "backup sites / being set up").
- DATE CHECK "Brentford 4–0 Man Utd" → "Man Utd 0–4 Brentford" (home
  team first, English convention).
- Full final-refresh list (results, 29–35 stories, footer wording trap)
  is in `~/workspace/makefun/news1129-final-refresh-notes.md`.

## Other checks

- Viewed: card 11 2x crop (banner 14:05, body 2 lines, clean).
- v3 dir and repo untouched. No code copied from the review; the two
  text changes are my own edits to `stories.py` data strings.
- `__pycache__` removed from the v4 dir before finishing.

## Not done here (parent's work)

- Push to GitHub, then open the round-4 Doubao re-review (the re-review
  rule requires a verdict on v4 before any submission). The round-3
  review asked for the new hash + image to be sent back for a quick look
  before submitting.
- Final refresh after 29 Nov ends (after 30 Nov 20:00 CST): results,
  29–35 stories, balanced regions — then a round-5 re-review, then
  submit only on Junyan's "交".
