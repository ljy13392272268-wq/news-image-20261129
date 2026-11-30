# VERIFY-v2 — news-image-20261129, round-1 fixes

Press time stays 00:09 UTC, early edition. No post-press-time results in
v2: no Spain/Ecuador counts, no Qatar winner, no Davis Cup result, no
football scores. Those belong to the final refresh.

## Two-run identity

- `python3 main.py out1` and `python3 main.py out2`, then `sha256sum`:
  both `020f99d05a34eb22ab0341cd6082a478a36f8e4c7b8165beb53caf77b9d25246`,
  identical to the rendered `entry.png`.
- `entry.png`: 186,939 bytes (limit 1,048,576), 1024x1024 RGB.
- `entry.png.b64` was regenerated from the new render: it still held the
  v1 image until this was done (caught because the first two-run check
  returned the v1 hash 7e42b2a0...). It now decodes byte-identical to
  `entry.png`.

## Kit check (1129 kit, --worktree, 2026-11-30 00:59 UTC)

4 passed, 1 failed, 14 skipped, 5 at submission — same profile as v1.
Passed: competition_open, snapshot (21 files at check time, before the
out1/out2/verify/__pycache__ cleanup), license_osi (MIT), entrypoint
(main.py, python3.13). Only failure: transcripts_present (expected —
bundling is a later step, done by the parent after all subagents finish).
The 5 at-submission items (repo_public, repo_owner,
repo_created_after_open, commit_in_repo, duplicate_snapshot) are normal
pre-submission states.

## Measured checks (PIL, same fonts as render.py, on the final files)

- Big cards: headlines 2 lines, bodies 2 lines, all end with ".".
- Small cards 4/5/6/7/8/9/10/11: headlines 1 line (widest 216.6 px of 222),
  bodies exactly 2 lines, all end with ".".
- TODAY briefs fit at 10 px (230.6–276.5 px of 288); CONTEXT briefs fit
  (214.6–260.7 px of 265 after the CTX tag).
- Region counts: EU 15, LA 5, ME 1, AS 2 = 23, 4 regions (masthead agrees).
- Timeline labels inside the 24–1000 px margins: first 28.8 px, last 995.6 px.
- Inset dots: minimum pairwise distance 15.2 px (dots are 12 px wide);
  all 8 dot centres tested inside a land polygon.
- "POLE" search: the only pole mention on the page is big card 3's body,
  "Russell took his 13th pole in Saturday qualifying, ..." — the
  Saturday qualifier is explicit; no headline or stat bar says POLE.
- Visual: full image at 100%, 300 px preview, and crops of the small
  cards, the map at 3x, the top (masthead/stamp/KPI) and the bottom
  (map/briefs) all viewed. No clipped text, no overlap, the EARLY EDITION
  stamp is readable at 300 px, the ME 1 segment label reads "ME 1".

## Close-out: every round-1 review item

| Item | Verdict | What was done |
|---|---|---|
| P0-1 Qatar pole as a 29 Nov headline | Fixed | Big card 3 is now a race-day card: kicker "QATAR · RACE DAY AT LUSAIL", headline "QATAR GP: RUSSELL HEADS THE GRID", body puts the pole in Saturday qualifying, stat "57 LAPS · 16:00 UTC · LUSAIL", sources "Reuters · AP · Formula 1". The Qatar qualifying brief is gone from ALSO TODAY (replaced by the two Asia TODAY briefs). |
| P0-2 small cards 6/8/9/10 truncated mid-sentence | Fixed | All four bodies rewritten in my own wording and measured at 2 lines each, every one ending with a full stop. VERIFY re-done card-by-card above; the v1 "no clipped text" conclusion is withdrawn. |
| P1-1 map Europe cluster unreadable | Fixed | Map widened 296 to 360 px; Europe dots moved to an inset (128x110, box 256,754,384,864) with a callout box on the world map and a connector line. World map now draws only dots 2, 3, 10. Inset dots all readable, min 15.2 px apart, all on land. |
| P1-2 Asia 0 stories | Partly fixed | Two verified 29 Nov Asia stories added as TODAY briefs: China civil service exam (People's Daily) and Japan Cup (BloodHorse). Africa still 0: nothing verifiable at press time. Footer line 3 says so honestly: "Africa / N. America: no verified 29 Nov story at press time." Final edition still needs Asia 6–8, Africa 3–4. |
| P1-3 briefs mostly pre-event background | Fixed | 12 briefs split into TODAY (4) + CONTEXT (8). CONTEXT items carry a grey "CTX" tag and grey text; the section title states the split ("ALSO TODAY · 4 NEWS + 8 CONTEXT"); the masthead drops the false "ALL FROM" claim and now reads "23 STORIES · 4 REGIONS · SUN 29 NOV 2026". The 23-story count is honest. |
| P2-1 stat-bar/wording mismatches | Fixed | Big 1 stat "38.6m VOTERS · 350 CONGRESS SEATS", big 2 stat "13.8m VOTERS · 5,749 POSTS"; big 2 body "the main opposition is barred"; big 1 body "Final polls put the PP ahead"; the polls brief names CIS ("CIS poll disagrees"); card 10 (floods, five provinces) and the emergency brief (eight provinces, security) use distinct wording so the two scopes are not confused; big 3 carries Lusail and the 13th pole. |
| P2-2 bottom-third spacing | Fixed | KPI box height 54 to 56 px; DATE CHECK rows start 900 with 12 px leading; section titles moved 730 to 732; brief rows 21 to 22 px. |
| P2-3 timeline/footer overflow | Fixed | Timeline nodes 70 to 954; measured labels 28.8–995.6 px, inside the margins. Footer Sources now includes "Supreme Court" and "40dB" (measured 950.1 px, fits). |
| P2-4 EARLY EDITION invisible at 300 px | Fixed, with a deviation | The review's stamp spot (x~880, y~50) collides with the date title: "Sunday 29 November 2026" at 60 px serif measures 902.5 px wide, leaving only ~73 px, not ~160 px. The stamp is instead a one-line red-outline box at (820,100,994,130), at the right of the sub-headline row (sub-headline is 659 px wide, ends x=683). "EARLY EDITION ·" was dropped from the press line. Stamp is readable at 300 px. |
| P2-5 render.py needs Pillow + DejaVu, repo has no fonts/ | Fixed | fonts/ now holds exactly the 3 fonts render.py needs (DejaVuSerif-Bold, DejaVuSans-Bold, DejaVuSans); the unused DejaVuSerif, DejaVuSansCondensed-Bold and DejaVuSansCondensed were removed. README documents the dependency and that the fonts are bundled. |

## New issue found during my own visual check (not in the review)

The inset's Europe outline, drawn from CONTINENTS[3], rendered as a
thin diagonal stripe, not a landmass: that polygon is a coastal outline
that goes up the west coast and back along a parallel interior line.
At 1x on the world map it passes as a small blob; at inset scale it
reads as a boomerang and most dots sat on blank paper. Fixed by drawing
a simplified Europe landmass instead (INSET_EUROPE in render.py: fat
mainland with a Mediterranean south coast, plus Britain) and re-placing
all 8 dots on land (INSET_POS in stories.py). Verified by point-in-
polygon test and by viewing the map at 3x: Britain top left with dots
7/6, Iberia bottom left with dots 1/9, dots 8/11/4/5 across the middle,
Scandinavia top right.

## What v2 does NOT do (open, for the final refresh)

- Story count is still 23, below the 29–35 target. Expansion needs the
  post-press results and more stories; the layout is full as-is.
- Regions still unbalanced: Asia 2 (target 6–8), Africa 0, N. America 0.
- Press-time wording: the footer "FULL EDITION AFTER 29 NOV ENDS
  EVERYWHERE" becomes false at 2026-11-30 08:00 CST (29 Nov is still
  running in the Americas then). The final refresh must reword it or
  press after 2026-11-30 20:00 CST.
- Transcripts are not bundled (parent's step, after all subagents finish).
- The review's claim that dot 9 overlapped other dots was overstated in
  the v1 verification (dot 9's nearest neighbour was 21.3 px away); now
  moot — all Europe dots live in the inset.

## Files changed vs v1

stories.py (new texts, TODAY_BRIEFS + CONTEXT_BRIEFS, ASIA region,
INSET_POS), render.py (counts, masthead, stamp, press line, KPI height,
region-bar label fallback, timeline range, map widening + inset +
INSET_EUROPE, briefs split, DATE CHECK rows, footer lines),
README.md (23 stories, 4 regions, TODAY/CONTEXT split, fonts note),
entry.png + entry.png.b64 (re-rendered), entry_300.png (re-rendered),
fonts/ (3 fonts only). Removed from v2: VERIFY-v1.md, __pycache__.
main.py, LICENSE, .makefun/owner.json unchanged. No code was copied
from the review; all wording is my own.
