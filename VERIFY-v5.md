# VERIFY-v5.md — news-image-20261129 v5 (final edition, round-5 fixes)

## Build

- Built 2026-11-30 14:22 UTC (22:22 CST) by the post-opening fix session, from
  the final edition (commit 6303be2b). Only `stories.py` and `render.py` changed,
  plus the regenerated `entry.png` / `entry.png.b64` / `entry_300.png`.
- Press time: `14:22 UTC 30 NOV` (`stories.PRESS_TIME`, set to the actual render
  time). 29 Nov has ended everywhere.
- 40 stories: 3 big + 12 small + 25 briefs. Edition: FINAL EDITION.

## Determinism

- `render.py` run 1: sha256
  `f51cf6acac65347e3291f9281e0934ff748ec3a1867b1b93de9059fb5818eb16`
  (240,104 bytes). Run 2: identical sha256.
- `main.py` run 1 (`/tmp/v5-out1`) and run 2 (`/tmp/v5-out2`): identical sha256
  `f51cf6acac65347e3291f9281e0934ff748ec3a1867b1b93de9059fb5818eb16`.
- `entry.png.b64` sha256
  `d35b50764018315254dde6ba49ca6573b39f5452c5999a2085d46f3514f9ee5b`
  (320,140 chars); decodes byte-identical to `entry.png`.
- 1024 x 1024 RGB, 240,104 bytes (< 1 MiB). No network, no clock, no randomness
  in `main.py` (it only decodes the b64).
- Local: Python 3.12.3, Pillow 10.2.0, FreeType 2.13.2
  (libfreetype6 2.13.2+dfsg-1ubuntu0.2). The kit entrypoint selects python3.13
  on the site, as in v4.

## Kit check

- Command: `node cli/makefun.mjs check --kit . --repo <v5 dir> --worktree`
  (run 2026-11-30 14:07 UTC, kit at `~/workspace/makefun/news-image-20261129-kit`).
- Result: **4 passed, 1 failed, 14 skipped, 5 checked at submission** — the same
  shape as v4 and the final edition.
- The 1 fail is `transcripts_present` (no transcripts uploaded — expected;
  transcripts are bundled at submission by the parent, as in v1-v4).
- The kit is level 63 and the site is at level 77; the kit's suggestion to
  curl-download a fresh kit was NOT followed (same decision as v1-v4 and the
  physics chat; the level-63 bundle was accepted for the physics submission).

## Round-5 close-out table

| Item | Disposition | Measurement |
|---|---|---|
| P0-1 (4 briefs wrong date) | All 4 replaced (see below) | New briefs all 29 Nov; widths from column x: #30 259.0, #31 281.5, #35 276.2, #38 284.2 (limit 300) |
| P0-2 (card 14 flight numbers) | Banner `6,250 DELAYED · NAM`; text `6,250+ US flights were delayed and 649 cancelled by 8:30pm ET.`; source `FlightAware · BBC` | BBC-cited FlightAware 8:30pm ET snapshot (6,250 delayed / 649 cancelled). The reviewer's "AP 6,400+ / 130+" was not found in any source — do NOT use it. Body wraps to exactly 2 lines (198.5 / 159.2 px at 11 pt) |
| P1-1 (Gaza dot in North Africa) | Gaza placed FIRST at its true position; offset order changed to prefer (17,-12) | Gaza dot centre (152.4, 843.0) = 34.5E / 31.5N (true). World min pairwise 20.6 px (>= 18). Hormuz (183.2, 835.4), Lusail (180.1, 860.4), Tokyo (235.4, 827.3) offset with leaders. Visually confirmed: Gaza sits on the Levant coast |
| P1-2 (Timber header) | Text -> `Timber's late leveller kept a six-point lead.` | Reuters: "bounced in off Timber's hip"; Timber himself: "It was (off my) hip". Body 2 lines (194.0 / 159.7 px) |
| P2-1 (1 px edges) | Scale `12` up 4 px (y 228); big-card stack re-spaced (body by+126, leading 13; WHY by+155; source by+169); titles up 5 px (y 785); DATE CHECK up 2 px total (box 948-998, title 949, items 961/971/981); footer L1 1000 / L2 1011; continent polygons clamped to the map box (Arctic tip no longer pokes above the frame) | Measured on the rendered image: `12` label ink to 236, node dot top 239 -> 2 px gap; titles ink to 797, frame 802 -> 4 px; card 1 source ink to 477, frame 482 -> 4 px; WHY -> source 3 px; DATE CHECK items ink to 991, box edge 997 -> 5 px; footer L1 -> L2 3 px (L1 ink 1001-1008, L2 ink 1012-1021), bottom margin 2 px. Body L1 -> L2 and L2 -> WHY: no shared pixel columns (column-continuity check: no touching columns) |
| P2-2 (inset leaders) | 4 -> (300, 888), 7 -> (276, 856), 3 -> (373, 869); anchors unchanged | Min pairwise 14.9 px (6-7; circles r=6 do not touch, 2.9 px gap). 9's anchor (309, 880) is 12.0 px from 4's dot (outside r=6). 7's leader 4.5 px. 3 is 5 px from the right frame. All 7 placed dots on the inset landmass (point-in-polygon vs INSET_EUROPE) |
| P2-3 (region codes) | Banners unified to the region-bar codes (WEU/SAM/EAS/NAM/AFR); region bar draws the code alone at 8 pt for narrow segments | All 12 banners <= 154 px (max 136.9, #11). CAM/SEA segments show `CAM` / `SEA` at 8 pt (visually confirmed in crop). Footer REGIONS line lists all 11 codes |
| P2-4 (a) 76:1 | Card 12 text -> `97 applied per post` (official 97:1 from 3.45m cleared) | Body 2 lines (212.1 / 209.8 px) |
| P2-4 (b) February wording | Card 10 banner `RESULTS FEB · SAM`; `results wait until February` wording removed | Banner 119.9 px, fits |
| P2-5 (press time) | PRESS_TIME `14:22 UTC 30 NOV` (actual render time + date) | Press line renders `PRESS TIME 14:22 UTC 30 NOV - 29 NOVEMBER HAS ENDED EVERYWHERE - ALL RESULTS INSIDE` (653 px, fits) |
| P2-6 (2,500 sites - UNVERIFIED in round 5) | CLOSED: the 2,500 belongs to card 10 (Ecuador), NOT card 15 (Gaza) as the reviewer wrote. Round 4 required KEEPING it as `2,500 contingency sites`. Card 10 text now reads `Turnout topped 80%; 34 stations moved, 2,500 contingency sites.` (2 lines, 179.8 / 179.7 px). Card 15 (Gaza) is untouched and never contained the figure | The reviewer's card attribution was wrong; the fix follows round 4's requirement |

## Replacement briefs (P0-1) — date evidence

- **#30 OCE** `England seal T20 series; Marsh 119 in vain` — Reuters. England beat
  Australia by 7 runs, 4th T20I, SCG, Sun 29 Nov (England 181/7, Australia 174/7;
  Marsh 119 off 57 in vain; series sealed 3-1).
- **#31 SAS** `Mohun Bagan beat East Bengal 1-0, Kolkata Derby` — IANS. ISL Kolkata
  Derby, Sun 29 Nov (IANS, 29 Nov 11:34 PM; Jamie Maclaren scored the winner).
- **#35 SAM** `Neymar hits 500 as Santos beat Vitória 3-2` — Supersport. Sun 29 Nov
  16:00 Brazil time, Estádio Manoel Barradas (Neymar brace 62', 83' pen, 500 career
  goals incl. unofficial matches; Willian Arão 25'; Baralhas 42'; Renê 90+4').
- **#38 AFR** `Angola edge Mauritania 5-4 in Beach Soccer AFCON` — CAF. Beach Soccer
  AFCON Group B, played Sun 29 Nov in Saly (Morocco beat Malawi 5-3 the same day).
- Rejected for #38 (do NOT reuse): South Sudan voter registration extension
  (announced Sat 28 Nov); CAF Player of the Year finalists (announced Wed 25 Nov);
  Kenya Ebola facility court ruling (26 Nov); Senegal-Ghana 4-2 (Sat 28 Nov);
  Phumzile Mlambo-Ngcuka (died 20 Nov).

## 40-story list (one line each + source)

1. Spain's right wins 186 seats — Interior Ministry · Reuters · El País
2. Iran claims 3 tankers mined (CLAIM) — IRGC · CENTCOM · Reuters
3. Zelensky offers frontline ceasefire — Al Jazeera · Reuters
4. Sindarov wins Game 5, Chess 3-2 — Chess.com · FIDE
5. Italy keep Davis Cup 2-1 — Reuters
6. Arsenal held by City 2-2, Timber's late leveller — BBC · Reuters
7. Derby ends all square, Everton 1-1 Liverpool — BBC
8. Ebola toll hits 6,025 — DRC Health Ministry
9. Swiss ease arms exports, 54.3% yes — Swiss Chancellery
10. Ecuador votes, waits: 80%+ turnout, 34 stations moved, 2,500 contingency sites, results Feb — CNE · Prensa Latina
11. Antonelli takes Qatar, 57 laps, +31.5s — Formula 1 · Reuters
12. China's exam draws 2.7m: 2.704m sat, 88.6%, 97:1 — People's Daily
13. Ombudsman takes the Japan Cup, 2:22.7 — BloodHorse
14. US fliers face long day: 6,250+ delayed, 649 cancelled by 8:30pm ET — FlightAware · BBC
15. Israel OKs Gaza force, ISF pilot — Reuters
16. Brighton 0-1 Newcastle — BBC
17. Palace 2-3 Hull — BBC
18. Fulham 1-2 Bournemouth — BBC
19. Sunderland 0-2 Spurs — BBC
20. Strictly: Graeme Hall out — BBC
21. Catherine's film about her cancer airs on BBC One — BBC
22. MiDNI counts as ID at Spanish polls — Interior Ministry
23. Spain turnout tops 78%, best since 1982 — Interior Ministry
24. 140 drones fired; Ukraine downed 101 — Air Force
25. Kharkiv strikes injure 11 — Ukrinform
26. Schiphol fog cancels 57, delays 246 — EUROCONTROL
27. NFL: Giants edge Colts 34-30 — Reuters
28. Dubai Sevens: NZ women 27-0, Fiji men win — World Rugby
29. Tall Blacks beat Syria 116-83 — FIBA
30. England seal T20 series; Marsh 119 in vain — Reuters (NEW)
31. Mohun Bagan beat East Bengal 1-0, Kolkata Derby — IANS (NEW)
32. Modi hosts 140th Mann Ki Baat — IANS
33. Thailand warns of heavy rain in the south — Met Dept
34. Innospace rocket test succeeds from Alcântara — Yonhap
35. Neymar hits 500 as Santos beat Vitória 3-2 — Supersport (NEW)
36. WHO chief urges US to lift Cuba sanctions — FAZ
37. Sudan: 14 killed in West Kordofan drone strikes — AFP
38. Angola edge Mauritania 5-4 in Beach Soccer AFCON — CAF (NEW)
39. Ethiopia's Tola wins Florence Marathon — Abay Times
40. Iran claims US is building bases in Kenya — IRGC

## Measurements (on the rendered entry.png)

- All 3 big-card bodies exactly 2 lines ending with full stops (line widths
  <= 291.0 px of 298).
- All 12 small-card bodies exactly 2 lines ending with full stops (line widths
  <= 221.5 px of 222; card 4 line 1 is 221.5 px, 0.5 px inside the wrap width).
- All 25 briefs <= 300 px total from column x (max 288.3, #19; #31 is 281.5).
- All 12 banners <= 154 px (max 136.9, #11).
- Regions: 11 regions, counts WEU 15 / AFR 5 / EEU 3 / ME 3 / SAM 3 / OCE 3 /
  EAS 2 / SAS 2 / NAM 2 / CAM 1 / SEA 1 = 40. Region bar total 976 px.
- World map dots: Gaza at true position; min pairwise 20.6 px (>= 18). Inset:
  min pairwise 14.9 px; all 7 dots on land (point-in-polygon vs INSET_EUROPE).
- DATE CHECK: 9 items, all dates correct; `Man Utd 0-4 Brentford` (home team
  first) only in DATE CHECK, not in main stories.
- 300 px thumbnail: masthead, date, big-card titles, KPI numbers legible
  (visually checked).
- Visual check: full page + crops (map/inset, timeline, big card 1, small card 4,
  region bar right end, footer) — no overlaps, no truncation, no garbled text.

## Known non-issues (recorded, not fixed)

- Small-card source lines sit 1 px above the card bottom frame (same as the final
  edition; not flagged in round 5). Re-engineering the small-card layout for 1 px
  was judged riskier than the gain; the big-card source (the flagged one) is
  fixed at 4 px.
- The reviewer's Pillow 13 re-render differs from the local Pillow 10.2.0 render
  in rasterization only (font rasterization); the submitted pixels are fixed by
  `entry.png.b64`.
- The `12` timeline scale label sits 4 px above its siblings (a deliberate dodge
  so the 12:00 node dot does not press it). The reviewer suggested exactly this
  (`12` up 3 px).

## Files in this directory

- `main.py` (entry point; decodes `entry.png.b64`), `stories.py`, `render.py`,
  `entry.png`, `entry.png.b64`, `entry_300.png`, `README.md`, `LICENSE`,
  `VERIFY-v5.md` (this file), `VERIFY-final.md` (parent version's record),
  `fonts/` (3 DejaVu TTFs), `.makefun/owner.json` (payout wallet
  `J5toD281hUZ2shg3eQc1Ac77JuXfZHtuPwVWkngPMy1g`).
