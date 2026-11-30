# VERIFY-v3 — news-image-20261129, round-2 fixes

Built 2026-11-30 ~17:05–17:30 CST by the v3 fix session (post-opening,
own code only; no Doubao code used). Fixes the 13 items of the round-2
Doubao review (verdict NOT CAN SUBMIT; full text in
`~/workspace/makefun/doubao-review-news-image-20261129-round2.md`).
Press time stays 00:09 UTC — no post-press results used. 23 stories,
4 regions, EARLY EDITION.

## Determinism

- `render.py` run twice: identical bytes.
- `main.py` run twice (two output dirs): identical bytes.
- Two-run sha256 of entry.png: `2b317c701a6af8942c64bdd63e27b0f6db7d6ba4246f491427946114b89fe316`
- Size: 185670 bytes, 1024x1024 RGB, under the 1 MiB cap.
- `entry.png.b64` regenerated from the new render, decodes byte-identical.
  b64 sha256: `90030ee243b21646973b605864ebdae940c9fd70804324d5e6e2a619aa765f5f`

## Kit check (1129 kit, --worktree, 2026-11-30 17:26 CST)

`node cli/makefun.mjs check --kit . --repo <v3 dir> --worktree`

4 passed, 1 failed, 14 skipped, 5 checked at submission — same profile
as v1/v2. Passed: competition_open, snapshot (13 files, 2,426,379 bytes),
license_osi (MIT), entrypoint (main.py, python3.13). Only failure:
transcripts_present (expected — bundling is a later step, done by the
parent after all subagents finish). Note: the kit copy is level 63 and
the site is at level 77; the kit's suggestion to curl-download a fresh
kit was NOT followed (same decision as v1/v2 and the physics chat, whose
level-63 bundle was accepted).

## Per-item close-out (all 13 measured, none left open)

| Item | Fix applied | Measured verification |
|---|---|---|
| P0-1 Arsenal/City "champions" | Card 6 body: "Leaders Arsenal host Man City in an early title clash." | 2 lines (198.0, 88.2) at 11px, ends with full stop. "pole" (any case) occurs once in stories.py, line 49, in the Saturday-qualifying sentence. Facts re-verified this session: Arsenal 85 / City 78 (final PL table); PSG beat Arsenal 4-3 on pens, Budapest, 30 May 2026. |
| P0-2 Flood numbers | Card 10 headline "ECUADOR MOVES 29 POLLS"; body "El Nino floods move 29 polling stations in six provinces; 2,500 sites ready." | 2 lines (214.3, 190.0). CORRECTION to the review: the press-time number is 29/6 (17:00 cut), not the review's 28/6; 34 is the 22:00 cut, after press time (00:09 UTC = 19:09 Ecuador). "2,500 sites ready" is sourced: CNE "mas de 2.500 recintos alternativos de contingencia". |
| P1-1 Inset covers Asia | World map narrowed to map_box (24,750,226,120); inset moved to (258,754,126,110). Arabia polygon fattened to lat 13 (the real peninsula reaches ~12N; the coarse polygon cut it at 25-26N). | World-map land max x = 242.5; inset starts x = 258 -> 0 px overlap. Dot 3 (Qatar) land fraction 222/256 = 86.7% (required >=80%). Dots 2/10 on the Ecuador coast at ~50%, unchanged from v2. |
| P1-2 Inset dots off-city | Dots 1/4/5/6 sit on their true positions; 7/8/9/11 fanned out with 1 px leader lines back to anchors (INSET_ANCHOR, in stories.py). | Anchor error <=0.63 px for all 8 (required <=2). Leaders 8.0-19.4 px (required 4-20). Pairwise min 15.0 px. All placed dots on land: 7/8/11 at 100%, 9 at 75%, 6 at 67% (London is coastal). Leaders drawn before the dots, so a leader ending under another dot reads as pointing at that city. Dot 7's anchor dot peeks ~4 px below dot 7 — it reads as the leader endpoint for Liverpool. |
| P1-3 Ballot overflows scene | Ballot box height 44 -> 34; bottom now lands on the scene edge (y0+72). | 0 navy px in rows y=380-381 below the scene box; 0 navy px in the kicker band y=386-398. Kicker "SPAIN - SNAP ELECTION" is clean red on paper. Viewed in the 4x crop. |
| P1-4 DATE CHECK misses Netanyahu | Tirana entry replaced by "SAT 28 Netanyahu offers Eisenkot first turn as PM". | 200.1 px at 9.5 px, fits the 428 px column. Facts re-verified: JFeed published 2026-11-28T16:29Z; Eisenkot's rebuff came Sunday, after press time. |
| P1-5 China exam "3.45m sit" | TODAY brief: "China: 3.45m approved to sit the exam; 97 vie per post". | 1 line, 278.2 px, ends x=690.2 (next column at 700). Facts: 3.45m passed screening, 2.70m sat, 88.6% attendance, 76:1; exam 09:00 Beijing, press 00:09 UTC = 08:09 Beijing, so the exam had not started. |
| P2-1 Double "for the first time" | Card 9 body: "The MiDNI app counts as ID for the first time; 1.6m are first-time voters." | 2 lines (217.3, 177.0). NOTE: the review's "149" for line 2 does not reproduce — measured 177.0 px; still 2 lines, fits. |
| P2-2 Lower third cramped | Briefs 748 -> 744; DATE CHECK 9.5 px / 11.5 leading, rows from 900. | Briefs last source ink row 872, gap 6 px to DATE CHECK box top (878). DATE CHECK last row ink 956, gap 3 px to box bottom edge (959). Side effect, measured: ALSO TODAY title -> first brief row worst-case clearance ~1 px, no overlap (checked per column and in the 2x crop); DATE CHECK title -> first row gap 1 px, 0 overlap columns. |
| P2-3 Right column too long | CONTEXT brief shortened to "Ecuador: CNE suspends the quick count". | Longest right-column line now ends x=980.6 (margin 19.4 px); was x=995.7. |
| P2-4 DATE CHECK staleness | Myanmar entry: "Myanmar strikes: 21 dead at a wedding; 26 Nov school strike, 29 dead". Tirana removed (see P1-4). | 336.1 px at 9.5 px, fits. Facts: 26 Nov Magway school strike 20 civilians + 9 fighters = 29; wedding strike 28 Nov, 21 dead. |
| P2-5 Chess card names no opponent | Card 4 body: "Sindarov (White) v Gukesh at 15:00 CET; four draws leave it 2-2." | 2 lines (196.6, 157.8). Facts: Game 5, Sindarov White beat Gukesh 1-0, 3-2 after four draws; Game 6 Mon 30 Nov 15:00 CET, Gukesh White. |
| P2-6 "above 176" too strong | Big card 1 body: "Final polls put the PP ahead; PP and Vox are projected around the 176-seat line." CTX brief (option B): "PP, Vox around the 176-seat line; CIS disagrees". | Big body 2 lines (263.2, 212.3), still 2 lines so no overlap with the source line. CTX brief 236.8 px, ends x=971.8. NOTE: ranges are 173-182 (PP+Vox) / 175-184 with UPN's 2 seats, not the review's mixed "175-182"; the wording fix avoids the number. |

## Other checks

- All 11 card bodies exactly 2 lines ending with full stops (recomputed
  with the render fonts and widths). Small headlines 1 line; big
  headlines 2 lines.
- Europe marker box on the world map recomputed for the new projection:
  [124,756,151,788] (lon -11..32 -> x 123.8-150.8; lat 35..71 -> y
  756.2-787.9). The Europe-box -> inset connector line was DROPPED: the
  inset moved ~100 px right of the box, so a line would run across Asia.
  The box and the inset's own "EUROPE" label mark the link instead.
- DATE CHECK still 10 items, 5+5. The two traps from the 25 Nov edition
  (Huawei verdict, COP31 no-deal) are still listed.
- Regions: EU 15 / LA 5 / ME 1 / AS 2 = 23. Footer note (Africa / N.
  America: no verified 29 Nov story at press time) unchanged.
- Viewed: full page (768 px), map 3x, inset 4x, big card 1 4x,
  briefs-top 2x, DATE CHECK 2x. All clean.
- v2 dir and repo untouched. main.py, LICENSE, .makefun/owner.json
  unchanged. No code copied from the review; all wording is my own.

## Not done here (parent's work)

- Push to GitHub, then open the round-3 Doubao re-review (the re-review
  rule requires a verdict on v3 before any submission).
- Final refresh after 29 Nov ends: results, 29-35 stories, balanced
  regions — then round-4 re-review, then submit only on Junyan's "交".
