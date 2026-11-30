# VERIFY-v7 — news-image-20261129, round-7 fix

Final edition v7, built from v6 by a post-opening fix session. Press time
18:39 UTC 30 NOV (set from `date -u` immediately before rendering; the
footer line "29 NOVEMBER HAS ENDED EVERYWHERE" is only true after 30 Nov
20:00 CST, and this press is after that).

## Determinism

- render.py run 1: sha256 bab4ab3e2052fbb4116f7891b23bb9ab0401c0aff20ac8aef5b896008974a814, 240,597 bytes
- render.py run 2: same sha256, byte-identical (cmp clean)
- main.py run 1 and run 2: /output/entry.png sha256 bab4ab3e2052fbb4116f7891b23bb9ab0401c0aff20ac8aef5b896008974a814, byte-identical to entry.png
- entry.png.b64: 320,796 chars, decodes to bytes identical to entry.png
- Image: 1024x1024 RGB, 240,597 bytes (< 1 MiB)

## Kit check

`node cli/makefun.mjs check --kit . --repo <v7 dir> --worktree` (kit level 63;
the site is at level 77 — the kit's own suggestion to curl-download a fresh
kit was NOT followed, same as v5/v6/final and the physics chat, whose level-63
bundle was accepted):

- **4 passed, 1 failed, 14 skipped, 5 checked at submission**
- Pass: competition_open, snapshot, license_osi (MIT), entrypoint (main.py,
  python3.13)
- FAIL: transcripts_present only — no transcripts were uploaded with this
  local check; transcripts are bundled by the top-level agent at submit time.
- Skip: all transcript-gate checks (no session parsed); at submission:
  repo_public, repo_owner, repo_created_after_open, commit_in_repo,
  duplicate_snapshot (checked by the site on submit).

## Environment

- Python 3.12.3 (local build env; the entry runs on python3.13 per the kit)
- Pillow 10.2.0, FreeType 2.13.2 (libfreetype6 2.13.2+dfsg-1ubuntu0.2)

## Map point counts (recorded so the next review does not miscount)

- Europe inset: **7 points** (1 Madrid, 3 Kyiv, 4 Geneva, 5 Bologna,
  6 London, 7 Liverpool, 9 Bern)
- Gulf inset: **2 points** (2 Hormuz, 11 Lusail)
- World map: **6 points** (8 Kinshasa, 10 Quito, 12 Beijing, 13 Tokyo,
  14 San Francisco, 15 Gaza)
- Total: 7 + 2 + 6 = **15**, matching the 15 cards. No document in this
  project says Europe has 8 points (see P2-7 below).

## Round-7 close-out

All 14 items closed (13 fixed, 1 verified not-a-problem). Unverified items
in round 7: 0.

### P1-1 — dot 13 (Tokyo) sat on the Russian Far East coast
- Fix: the anti-collision offset list now tries (6, -4) before (17, -12),
  so Tokyo lands at (224.4, 835.3) = 149.1E/40.3N, in the sea east of
  Hokkaido, 20.6 px from Beijing (12) — the minimum pairwise distance on
  the world map. The world-map leader is now 2 px wide.
- Verification: point-in-polygon test against the Asia landmass confirms
  the dot is in the sea, not on land; 8x crop viewed — dot 13 sits in
  paper-coloured water just off the coast, next to dot 12, with a short
  leader pointing back toward Japan. No small anchor was added: at 7.2 px
  from its true position the dot would swallow an anchor circle.

### P1-2 — dot 9 (Bern) leader started inside dot 4 (Geneva)
- Fix: INSET_ANCHOR[9] moved (309, 880) -> (312, 878).
- Verification: the leader start is now 8.06 px from Geneva's centre
  (305, 882), outside its r=6 circle plus the 2 px leader's half-width
  (needs > 7 px); Bern's anchor is 3.61 px from its true position
  (309, 880), within the 5 px budget. 8x crop viewed: a hairline of sand
  separates the leader start from dot 4; the two dots no longer read as
  connected.

### P2-1 — card 10 banner "RESULTS FEB" read as "no results until Feb"
- Fix: banner is now "COUNTING NOW · SAM". The reviewer's first choice
  "FINAL RESULTS FEB · SAM" measures 160.1 px at 11 pt bold and does not
  fit before the OFFICIAL label (about 154 px available); "COUNTING NOW ·
  SAM" measures 139.1 px and fits.
- Verification: CNE published preliminary results on its SIER platform
  from 18:00-18:30 on 29 Nov; "COUNTING NOW" is accurate at press time.
  Banner viewed on the full page.

### P2-2 — card 3 "Ukraine will halt the war" stated a proposal as a fact
- Fix: body now reads "Ukraine would halt the war along the front line
  and talk, Zelensky said; Trump called it progress."
- Verification: wraps to exactly 2 lines (12 pt, 298 px zone); full page
  viewed.

### P2-3 — brief 25 "Kharkiv strikes injure 11" was out of date
- Fix: brief 25 now reads "Kharkiv strikes injure 14, two children",
  source "Kyiv Independent".
- Verification: Kyiv Independent's 29 Nov 16:05 UTC update puts the
  city-wide toll at at least 14 (11 was the Nemyshlianskyi district
  figure only). The wording drops "incl. " so the longer source fits:
  full line measures 263.0 px, right margin 10.5 px (>= 4 px).

### P2-4 — bottom headers at y=782 touched the small cards' bottom edge
- Fix: both headers moved to y=785 and set in 11 pt (was 13 pt).
- Verification (measured ink boxes, not text y): header ink spans
  788-796; the small cards end at 784 (4 px clearance) and the first
  brief row's ink starts at 798 (2 px clearance). Moving the headers to
  y=786 or lower would touch the briefs, so 785 is the furthest down
  they go; this is recorded here rather than silently leaving the
  reviewer's 4-6 px suggestion unmet.

### P2-5 — Gulf inset too small; dot 11's number filled its dot, dot 2 covered the channel
- Fix: GULF_BOX enlarged 50x34 -> 54x38 at (26, 882); the channel band
  widened to ~1.8 deg (Hormuz stays inside it, Lusail stays on the sand
  below it); dot numbers reduced 9 pt -> 8 pt.
- Verification: 54x38 is the largest box that fits — the reviewer's
  ~60x42 would hit South America's west coast (x 82-87) and the map
  frame's bottom edge (922); the new box's right edge is x=80 (2 px
  clear of the coast) and its bottom edge y=920 (2 px inside the frame).
  Hormuz (62.6, 902.9) and Lusail (43.4, 908.6) are 20.1 px apart;
  Hormuz sits inside the channel band (25.35-27.15 at 56.5E), Lusail
  below it (band 27.73-29.52 at 51.5E). 8x crop viewed: the white wedge
  is visible around dot 2, "11" no longer fills its dot, "GULF" is
  legible.

### P2-6 — Europe locator box missed Kyiv (30.5E)
- Fix: the box is now L-shaped — the existing [124, 809, 142, 839] plus
  a top strip [142, 809, 152, 832] that reaches lon 33.1, so Kyiv's
  world position (149.9, 826.4) sits inside it.
- Verification: the strip's bottom edge (y=832, drawn edge 832-833)
  stops 2 px above the Gaza dot's top edge (835), so the round-6 P2-3
  clearance is kept; the reviewer's lat range for the old box (35..50)
  was wrong (it is 36..70) but that does not change the fix. 10x crop
  viewed: the step is visible and the strip clears dot 15. All 7 Europe
  dots' world positions fall inside the L-shaped box.

### P2-7 — reviewer said the handover wrote "Europe 8 points": NOT A PROBLEM
- The round-6 handover, the round-7 handover and VERIFY-v6.md were all
  grepped: none of them contains "欧洲 8 点" or any claim that Europe
  has 8 points. The Europe inset has exactly 7 points (1, 3, 4, 5, 6, 7,
  9); 7 + 2 (Gulf) + 6 (world map) = 15, complete. No document was
  changed; the counts are written down in the "Map point counts" section
  above so the next review does not repeat the miscount.

### P2-8 — card 1 scene "RIGHT BLOC · MAJORITY 176" read as "right majority 176 seats"
- Fix: the scene line now reads "176 TO GOVERN" (176 is the 350-seat
  majority threshold, not the right bloc's seat count).
- Verification: 82.5 px at 10 pt, fits the scene zone; full page viewed.

### P2-9 — DATE CHECK "MON 30 Duterte trial not yet held" conflicted with the trial opening on 30 Nov
- Fix: now reads "MON 30 Duterte trial opens — not 29 Nov news".
- Verification: ICC's own Q&A schedules the trial opening for 30 Nov;
  CNN/Reuters/HRW confirm it opened on Monday 30 Nov and Duterte
  pleaded not guilty — before the 18:39 UTC press time. The exclusion
  meaning ("not 29 Nov news") is kept. Width 175.4 px, fits the 268 px
  column.

### P2-10 — KPI "Ebola deaths in Congo" was ambiguous (DRC vs Republic of Congo)
- Fix: KPI label is now "DRC Ebola deaths".
- Verification: wraps to one line at 11 pt in the 143 px label zone;
  matches card 8's "DR Congo Ebola".

### P2-11 — region bar labels left-aligned, CAM/SEA stack cramped
- Fix: all segment labels are now centred in their segments (full name,
  short code, and the stacked code-over-number); the stacked code is
  7 pt bold (was 8 pt), so "CAM" measures 17.5 px in a 24 px segment.
- Verification: region-bar crop viewed — "WEST EUROPE 15" and "AFRICA 5"
  are centred with no empty block after them; CAM over 1 and SEA over 1
  are legible with margins. Visible bar numbers still sum to 40.

### P2-12 — brief 23 ">78%" and card 12 "97 applied per post" imprecise
- Fix: brief 23 now reads "Spain turnout 79.5%, best since 1982"
  (AP/Europa Press final figure 79.52%; 1982 record 79.97%); card 12
  now reads "97 qualified per post" (3.45m cleared the qualification
  review — the 97:1 ratio is qualified applicants per post).
- Verification: brief 23 full line 255.9 px (right margin ~18 px);
  card 12 body still wraps to exactly 2 lines ("2.704m sat China's
  civil service exam; 88.6%" / "turned up, 97 qualified per post.").

## Other measurements

- All 15 card bodies exactly 2 lines, each ending with a full stop; no
  truncation anywhere (measured by wrap at the card text widths).
- All 15 headlines fit their zones (big <= 298 px, small <= 222 px);
  no big-card headline orphan.
- Story count 40 = 3 big + 12 small + 25 briefs; numbering 1-40 continuous.
- World-map dots: all at true projected positions except Tokyo (13),
  offset (6, -4) to (224.4, 835.3) in the sea east of Hokkaido; minimum
  pairwise distance 20.6 px (12-13), all >= 18 px.
- Inset dots: all on land (point-in-polygon), pairwise >= 14 px
  (minimum 14.9 px, the 6-7 pair).
- Region bar: visible numbers sum to 40 (15+5+3+3+3+3+2+2+2+1+1);
  footer REGIONS line lists the same counts.
- Briefs: minimum right margin 4.8 px (#29); brief column-0 ink bottom
  939, DATE CHECK top frame 948 = 9 px gap (>= 8 px); column-1 ink
  bottom 928.
- HOW SURE / footer ink right edge measured at 911 px (no clipping).
- Small-card source lines sit 1 px above the card bottom frame (same as
  the final edition; not flagged in rounds 5, 6 or 7).
- Timeline 13:30/14:00 time pair overlaps ~15x3 px in bounding box, but
  digit ink is ~8 px tall so there is no visual collision — not flagged
  in round 7, left alone (same as v6).

## Files in this directory

main.py, stories.py, render.py, entry.png.b64, README.md, LICENSE,
VERIFY-v7.md, fonts/ (3 DejaVu TTFs, copied from v6), .makefun/owner.json
(copied from v6), entry.png, entry_300.png (render outputs, not submitted).
