# VERIFY-v8 — news-image-20261129, round-8 fix

Final edition v8, built from v7 by a post-opening fix session. Press time
21:11 UTC 30 NOV (set from `date -u` immediately before rendering; the
footer line "29 NOVEMBER HAS ENDED EVERYWHERE" is only true after 30 Nov
20:00 CST, and this press is after that).

## Determinism

- render.py run 1: sha256 df53438dade7ce0e585782324b82b72fad0882bbbde86c51cff8e7d02ab80b83, 241,080 bytes
- render.py run 2: same sha256, byte-identical (cmp clean)
- main.py run 1 and run 2: /output/entry.png sha256 df53438dade7ce0e585782324b82b72fad0882bbbde86c51cff8e7d02ab80b83, byte-identical to entry.png
- entry.png.b64: 321,440 chars, decodes to bytes identical to entry.png
- Image: 1024x1024 RGB, 241,080 bytes (< 1 MiB)

## Kit check

`node cli/makefun.mjs check --kit . --repo <v8 dir> --worktree` (kit level 63;
the site is at level 79 — the kit's own suggestion to curl-download a fresh
kit was NOT followed, same as v5/v6/v7/final and the physics chat, whose level-63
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
  project says Europe has 8 points (see round-7 P2-7, already closed).

## Round-8 close-out

All 11 items closed (10 fixed, 1 design revert with the trade-off recorded).
Unverified items in round 8: 0.

### P1-1 — Bern leader STILL connected to Geneva's dot (round-7 P1-2 not truly closed)
- Fix: INSET_ANCHOR[9] moved (312, 878) -> (314, 877), 2-3 px back along
  the leader direction, per the round-8 brief's example.
- Verification (pixel-level, 1:1, not a zoomed crop): along the ray from
  Geneva's centre (305, 882) toward the anchor, the pixels are INK
  (dot 4's WEU fill) to d=5.0, PAPER (the dot's outline) at d=6.0,
  SAND (216, 205, 178) from d=6.5 to d=9.0, and INK (the leader) from
  d=9.3. That is a **2.3 px sand gap** (9.30 - 7.0 outline edge) between
  the leader start and dot 4, visible at 1:1; the two dots no longer
  read as connected. The v7 "8.06 px" fix failed because it counted only
  the r=6 circle and ignored the 1 px paper outline and the
  leaders-first/dots-second draw order.
- Recorded deviation: the anchor is now 5.83 px from true Bern
  (309, 880), 0.83 px over the 5 px budget — the round-8 brief's own
  example is (314, 877), and the break needs the extra 2-3 px. The
  placed dot (318, 872) is unchanged; the leader still points at Bern.

### P2-1 — Tokyo dot 13: leader hidden inside the dot, circle pressing the coast
- Fix: the anti-collision offset list now tries (12, -1) before
  (17, -12). Tokyo lands at (230.4, 838.3) in the sea east of Honshu,
  26.8 px from Beijing (12).
- Verification (mask test against the actual CONTINENTS polygons): the
  whole r=8 circle clears every coast segment by 2.8 px (minimum
  distance from the centre to any continent segment is 10.84 px, centre
  outside all polygons). The leader from the true position (218.4,
  839.3) is 12.0 px long, so **4.0 px shows** outside the dot — pixel
  check on row y=839 finds INK at x=218, 219, 220, 221 and PAPER (sea)
  at x=222. The dot's left edge (222.4) and top point (230.4, 830.3)
  are both in PAPER sea. 4x crop viewed: dot 13 sits in white water
  just off the coast with a short leader pointing back toward Japan.
- Why not the brief's example (10, -6): it fails the whole-circle test
  — its top point (228.4, 825.3) sits 1.9 px west of the Russian Far
  East coast (min segment distance 5.46 px < 8). (12, -7) and (14, -7)
  fail the same way (5.35 / 6.15 px). (12, -1) is the smallest offset
  in a 12..22 x -8..0 grid search that clears the coast by a real
  margin (min segment distance > 8.5 px) with a >= 3 px visible leader
  and >= 18 px from Beijing.

### P2-2 — KPI 1 "Iran claims mined ships" read as Iran admitting it laid the mines
- Fix: label is now "3 tankers hit, Iran says".
- Verification: measured 126.0 px at 11 pt in the 143 px label zone —
  it fits on **one line** (the wrap() check returns a single line), so
  the brief's first choice was used, not the shorter "Iran says 3
  tankers hit" (122.5 px). "Iran-claimed strikes hit 3 tankers" would
  wrap to two lines with "tankers" orphaned, so it was not used.

### P2-3 — card 3 title touched the body (4 px gap)
- Fix: the big-card headline formula changed from
  `hy = by + 82 + (2 - len) * 11` to `hy = by + 76 + (2 - len) * 17`,
  and the kicker moved from by+67 to by+65.
- Verification (measured ink boxes, PIL textbbox): card 3's two-line
  title ink now ends at 420, body ink starts at 430 — **10 px gap**.
  Cards 1/2 (one-line titles) keep a 16 px gap (title ink ends 414).
  The kicker moved up so its ink (ends 378) still clears the two-line
  headline ink (starts 382) by 4 px; the kicker ink starts 5 px below
  the scene's bottom edge (365). Card-3 crop viewed at 1:1.

### P2-4 — timeline labels crowded (13:30/14:00, 16:00/16:30, 18:40/19:00)
- Fix: time rows spread from 252/263 to **250/265** (15 px apart);
  label rows unchanged at 274/288.
- Verification (measured ink boxes): adjacent time pairs now have a
  **7 px vertical ink gap** (row-0 ink 253-261, row-1 ink 268-276),
  up from ~3 px. The three close pairs (centres 20.3 / 20.3 / 13.6 px
  apart) no longer read as one block. Timeline crop viewed at 1:1:
  all eight times and eight labels legible, no overlaps; the existing
  row-0-label dodge logic still applies (e.g. "Turnout" shifts left of
  the "14:00" span). Label row-1 ink ends at 299, 3 px above the big
  cards at 302.

### P2-5 — Gulf inset still too small ("11" filled its dot, "GULF" pressed the channel)
- Fix: Gulf dots r=6 -> **r=7** with numbers 8 pt -> **7 pt**; the
  "GULF" label moved to the **top-right corner (55, 884) at 7 pt**.
  The box stays 54x38 at (26, 882).
- Verification: "11" measures 9.8 px wide in a 14 px dot; "2" is
  4.9 px — neither fills its dot. "GULF" spans 55-75.7 (box right edge
  80); its ink ends at y 891 while the channel's top edge at x=55 is
  y 894.8 — clear by ~4 px. The white channel wedge is visible around
  dot 2 on both sides (8x crop viewed). Hormuz (62.6, 902.9) and Lusail
  (43.4, 908.6) are 20.0 px apart (>= 14 for r=7+7); both dots stay
  inside the box (Hormuz right edge 69.6 < 80, Lusail bottom 915.6 <
  920).
- The reviewer's suggested Indian Ocean spot (x200-330, y880-930) was
  NOT used: Australia sits at x 202-227 and the Europe inset at
  x 252-384 there, so 60x42 does not fit — verified from the layout,
  same conclusion as v7.

### P2-6 — Europe L-shaped box read as a notch cut to dodge the Gaza dot
- Fix: **reverted to the plain rectangle [124, 809, 142, 839]**; the
  top strip [142, 809, 152, 832] is removed.
- Verification: pixel check — the strip area (147, 820) is PAPER
  (no strip drawn); the box corner (142, 809) is INK; the Gaza dot's
  left edge is 144.4, so the box still clears it by 2.4 px.
- Trade-off, recorded: Kyiv (30.5E, world x 149.9) now sits outside
  the locator box; the box marks the inset's core (western/central
  Europe). The L-shape was removed because the round-8 review found
  it reads as a notch, not a locator. The Gaza clearance (round-6
  P2-3) is the hard constraint — the box must not be extended toward
  Gaza again.

### P2-7 — card 1 scene empty on the right (~96 px blank)
- Fix: seat arc enlarged r=30 -> **r=40**, centre moved x0+72 -> x0+93,
  and the "186 / OF 350 / 176 TO GOVERN" text moved x0+122 -> x0+143.
- Verification: the arc spans x0+53..x0+133, the text ends at x0+263 —
  **53 px margins on both sides** of the 316 px scene (was 60 px left /
  96 px right). The arc's right edge (x0+140 at the baseline, ~x0+120
  at the text's height) clears the "186" text (starts x0+143) by
  10 px. Wedge order unchanged: PP / VOX / PSOE / UPN / OTH. Scene
  crop viewed at 1:1 — no longer one-sided.

### P2-8 — brief 28 "NZ women 27–0, Fiji win" did not say who beat whom
- Fix: brief 28 now reads **"Sevens: NZ women 27–0 Japan, Fiji men
  win"**, source World Rugby. Scores and date unchanged (NZ women 27–0
  Japan, Fiji men 33–12 Argentina, both 29 Nov).
- Verification: full line measures 296.7 px, right edge 696.7 — 3.3 px
  clear of brief 29's dot at x=700. The reviewer's example ("Dubai
  Sevens: NZ women 27–0 Japan, Fiji men win") measures 326.0 px and
  would cross into brief 29's dot, so "Dubai" was dropped to fit the
  300 px column; Argentina is still unnamed (the column cannot hold
  both opponents and both scores). This 3.3 px margin is the tightest
  on the page (v7's tightest was 4.8 px) — recorded here, not hidden.

### P2-9 — CONFIRMED cards with only one source printed
- Fix: each of the four cards now prints **two sources**; no label was
  downgraded. All four source lines fit their 222 px zones.
- Second sources, each verified by a fresh search in this session:
  - **Card 5 (Davis Cup) — Reuters · AP.** AP confirmed: the USA Today
    AP report has Musetti and Vavassori beating Alcaraz and Granollers
    6–2, 7–5 on Sunday 29 Nov in Bologna, Italy 2–1 over Spain.
    Source line 54.7 px.
  - **Card 7 (Derby) — BBC · Reuters.** Reuters confirmed: the Reuters
    wire report (carried by thenews.pk, Reuters/Phil Noble photo) has
    Everton 1–1 Liverpool, Szoboszlai 5', Frimpong own goal 25'.
    Source line 61.6 px.
  - **Card 13 (Japan Cup) — BloodHorse · JRA.** JRA confirmed: the
    official JRA page (japanracing.jp, 2026.11.29) has Ombudsman
    winning the Japan Cup in 2:22.7, Calandagan second by 1½ lengths,
    Danon Decile third. Source line 74.9 px.
  - **Card 15 (Gaza force) — Reuters · Fox News.** Fox News confirmed:
    foxnews.com reports Israel approved the initial ISF pilot deployment
    on Sunday 29 Nov to disarm Hamas (citing Axios for the Morocco /
    Uganda first contingents). Source line 85.7 px.

### P2-10 — footer and source lines hugging the edges
- Fix: footer lines moved 1000/1011 -> **997/1008**; the DATE CHECK box
  bottom moved 998 -> **996** so the footer clears it; small-card
  source lines moved y+81 -> **y+80** (all 12 cards, uniform).
- Verification (measured ink boxes): footer line-2 ink ends at 1019,
  **5 px above the canvas bottom (1024)** (was 1022, 2 px). Footer
  line-1 ink starts at 999, 3 px below the DATE CHECK box's bottom
  border (994-996). Cards 12/14 source ink ends at 781, **3 px above
  the card bottom (784)** (was 782, 2 px). DATE CHECK row-3 ink ends
  at 990, 6 px above the box bottom (996). Footer crop viewed at 1:1.

### Extra (round-8 facts note) — brief 25 source should say "update"
- Fix: brief 25 now reads **"Kharkiv strikes injure 14"**, source
  **"Kyiv Independent · update"**. The number 14 is unchanged.
- Verification: the ", two children" tail was dropped so the longer
  source fits — full line 268.7 px, right edge 968.7 (31.3 px margin
  to the 1000 edge). With the tail kept, the line would reach 1029.8
  and overflow. The Kyiv Independent headline still says 13 while its
  updated body says "at least 14", so the "update" tag is the honest
  marker.

### Not changed
- Brief 17 "Slater's 80th-minute winner" was confirmed NOT an error by
  the round-8 review and was left untouched.

## Other measurements

- All 15 card bodies exactly 2 lines, each ending with a full stop; no
  truncation anywhere (measured by wrap at the card text widths).
- All 15 headlines fit their zones (big <= 275.5 px of 298; small <=
  216.6 px of 222); no big-card headline orphan.
- Story count 40 = 3 big + 12 small + 25 briefs; numbering 1-40 continuous.
- World-map dots: all at true projected positions except Tokyo (13),
  offset (12, -1) to (230.4, 838.3) in the sea east of Honshu; minimum
  pairwise distance 26.8 px (12-13), all >= 18 px.
- Inset dots: all on land (point-in-polygon), pairwise >= 14 px
  (minimum 14.9 px, the 6-7 pair).
- Region bar: visible numbers sum to 40 (15+5+3+3+3+3+2+2+2+1+1);
  footer REGIONS line lists the same counts.
- Briefs: minimum right margin 3.3 px (#28, to brief 29's dot);
  #29 is 4.8 px from the page edge; #38 is 5.8 px from its column edge.
  Column-0 ink bottom 939, DATE CHECK top frame 948 = 9 px gap.
- HOW SURE / footer ink right edge measured at 911 px (no clipping).
- Small-card source lines now sit 3 px above the card bottom frame
  (was 1 px in v7).
- Timeline: scale "12" label at y=228 (v5 fix) unchanged; time rows
  250/265, label rows 274/288; big cards still start at by=302.

## Files in this directory

main.py, stories.py, render.py, entry.png.b64, README.md, LICENSE,
VERIFY-v8.md, fonts/ (3 DejaVu TTFs, copied from v7), .makefun/owner.json
(copied from v7, unchanged), entry.png, entry_300.png (render outputs, not submitted).
