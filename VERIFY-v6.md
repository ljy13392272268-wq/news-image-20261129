# VERIFY-v6 — news-image-20261129, round-6 fix

Final edition v6, built from v5 by a post-opening fix session. Press time
16:44 UTC 30 NOV (set from `date -u` immediately before rendering; the
footer line "29 NOVEMBER HAS ENDED EVERYWHERE" is only true after 30 Nov
20:00 CST, and this press is after that).

## Determinism

- render.py run 1: sha256 a90debb97ff6799253334ec6740809f8b56adce08aac541a7c5e31ccec44e3b8, 240,406 bytes
- render.py run 2: same sha256, byte-identical (cmp clean)
- main.py run 1 and run 2: /output/entry.png sha256 a90debb97ff6799253334ec6740809f8b56adce08aac541a7c5e31ccec44e3b8, byte-identical to entry.png
- entry.png.b64: 320,544 chars, decodes to bytes identical to entry.png
- Image: 1024x1024 RGB, 240,406 bytes (< 1 MiB)

## Kit check

`node cli/makefun.mjs check --kit . --repo <v6 dir> --worktree` (kit level 63;
the site is at level 77 — the kit's own suggestion to curl-download a fresh
kit was NOT followed, same as v5/final and the physics chat, whose level-63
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

## Round-6 close-out

All 10 items closed. Unverified items in round 6: 0.

### P1-1 — card 6 headline "ARSENAL HELD BY CITY" had the direction backwards
- Fix: headline is now the neutral scoreline "ARSENAL 2–2 MAN CITY".
- Verification: goal order Haaland 34', Havertz 40', Enzo Fernandez 48',
  Timber 83' — Arsenal were twice behind, twice level, never ahead, so any
  "held by / hold" headline misleads. Headline at 13pt = 172.3 px, fits the
  222 px headline zone. Full page viewed: headline reads as a scoreline.

### P1-2 — brief 18 "Kluivert double" is false
- Fix: brief 18 now reads "Fulham 1–2 Bournemouth: Kluivert winner, then
  red".
- Verification: Tavernier 21', Muniz 28' pen, Kluivert 62' — one goal only;
  Kluivert yellow 80', second yellow / sent off 90+6'. New brief full width
  266.8 px, right margin 6.6 px (>= 4 px).

### P1-3 — card 10 "2,500 contingency sites" sourcing did not match
- Fix: the figure is KEPT and the source line is corrected to
  "CNE · Prensa Latina · Teleamazonas". The reviewer's teleSUR claim is
  wrong: teleSUR's "2.500 observadores electorales" is a different figure
  (election observers); the 2,500 contingency sites are real and CNE-sourced
  (see "Card 10 sourcing" below). The reviewer's suggested replacement
  "final results due 13 Feb" was NOT used — it was not verified. The banner
  already carries "RESULTS FEB · SAM" (final results due February), so all
  three facts stay on the card: turnout, 34 moved, 2,500 sites in the body;
  February in the banner.
- Verification: body wraps to exactly 2 lines (179.8 / 179.7 px); source
  line fits the 298 px source zone; full page viewed.

### P1-4 — map dots 2 (Hormuz) and 11 (Lusail) sat in the wrong countries
- Fix: both dots moved out of the world map into a new Gulf inset —
  GULF_BOX = (28, 884, 50, 34), in the empty South Pacific water at the foot
  of the map. The inset draws a sand landmass with a paper Gulf channel
  (lon/lat band 48..58, 25..29.5) and the two dots at their true inset
  positions: Hormuz (61.9, 902.7), Lusail (44.1, 907.8), 18.6 px apart, no
  leaders. No locator rectangle on the world map: a 5x4 px speck 2.6 px from
  Gaza's dot would read as a smudge. Footer text now reads "Europe and Gulf
  dots are in the insets."
- Verification: computed and visually confirmed. Inset box is inside the map
  frame (24, 802)-(384, 922) and clear of South America's west coast
  (x ~82-87 at those y) by ~4 px. Hormuz lat 26.6 sits inside the channel
  band at lon 56.5 (band 25.75-26.75); Lusail lat 25.4 sits on the sand side
  below the band — geographically correct. Remaining world-map dots after
  removing 2/11: minimum pairwise distance 32.7 px (12-13), all >= 18 px.
  Gaza (15) confirmed at its true position (152.4, 843.0) = 34.5E/31.5N.
  Gulf inset crop viewed at 4x: "GULF" label legible, both dots on the
  channel's shore.

### P2-1 — region bar tail CAM/SEA showed only the code, no "1"
- Fix: narrow segments now stack the code (8pt bold) over the number (7pt
  bold) inside the segment, so every segment shows its number. Bar height
  unchanged (20 px).
- Verification: measured — CAM segment 24 px, "CAM 1" on one line would be
  24.8 px (does not fit); stacked rendering fits. Region-bar crop viewed:
  CAM over 1 and SEA over 1 both legible. Visible bar numbers sum to 40
  (15+5+3+3+3+3+2+2+2+1+1); region counts from the story data also sum to 40
  (WEU 15, AFR 5, EEU 3, ME 3, SAM 3, OCE 3, EAS 2, SAS 2, NAM 2, CAM 1,
  SEA 1). Footer REGIONS line lists the same counts.

### P2-2 — timeline caption text overlapped horizontally
- Fix: caption font 10pt -> 9pt; label rows 275/286 -> 274/288 (14 px apart);
  a general right-align rule: a row-0 (even-i) label whose centred span
  intersects any row-1 (odd-i) time span is right-aligned to end 2 px before
  that time's left edge. Times stay 11pt at y 252/263 (the 13:30/14:00 time
  pair overlaps ~15x3 px in bounding box, but digit ink is ~8 px tall so
  there is no visual collision — not flagged, left alone).
- Verification: measured spans — same-row label pairs all clear; row-0
  labels end 2 px before the next row-1 time (Turnout ends 573.8 vs 14:00
  starts 575.8; Qatar GP ends 675.5 vs 16:30 starts 677.5; Catherine film
  ends 777.2 vs 19:00 starts 779.2); "Polls opened" stays centred (no
  conflict). Timeline crop viewed: no label touches another label or time.

### P2-3 — Gaza dot 15 pressed the Europe locator box corner
- Fix: the Europe box right edge moved 150 -> 142 (box now [124, 809, 142,
  839]). The reviewer's "move left 4 px" would still leave a 1.6 px overlap;
  shrinking the edge clears it fully.
- Verification: Gaza dot ellipse left edge 144.4 px vs box right edge 142 px
  = 2.4 px clearance. Map crop viewed: box and dot clearly separated.

### P2-4 — briefs still tight to the edges
- Fix: bottom-zone titles 785 -> 782; briefs start y 802 -> 797 (last row
  929). Briefs 18, 19, 23, 28 reworded shorter (see P1-2; 19 "Maddison
  brace", 23 "Spain turnout >78%, best since 1982", 28 "Dubai Sevens: NZ
  women 27–0, Fiji win").
- Verification: all 25 briefs re-measured — minimum right margin 4.8 px
  (#29, "Tall Blacks beat Syria 116–83, book World Cup 2027"); #19 64.3 px,
  #28 24.9 px, #23 18.6 px, #18 6.6 px. Ink measurement on the rendered PNG:
  brief column-0 ink bottom 939, DATE CHECK top frame 948 = 9 px gap
  (>= 8 px); column-1 ink bottom 928. HOW SURE text ink ends at 989, clear
  of the 1000 frame edge.

### P2-5 — inset dot 4 sat in southern France
- Fix: INSET_POS[4] moved to (305, 882) = its anchor, so it has no leader
  and sits on Geneva.
- Verification: (305, 882) = 6.1E/46.1N, point-in-polygon test confirms it is
  on inset land; pairwise distances vs 5 = 15.8 px, vs 9 = 16.4 px, vs 6 =
  24.1 px (inset minimum overall 14.9 px, the 6-7 pair). Europe inset crop
  viewed: dot 4 sits on Geneva, no leader ambiguity.

### P2-6 — big-card headline orphans ("SEATS", "MINED" alone on line 2)
- Fix: card 1 headline -> "RIGHT WINS 186 SEATS" (one line); card 2 ->
  "IRAN: 3 TANKERS MINED" (one line). Card 3 keeps its two balanced lines.
  Headline vertical centring: one-line headlines start at by+93, two-line at
  by+82 (hy = by+82 + (2-len(lines))*11). Big cards moved by 298 -> 302 so
  the timeline label row-1 ink (ends ~300) clears the big-card tops by 2 px.
- Verification: measured widths — card 1 263.0 px, card 2 275.5 px (both one
  line, <= 298 px); card 3 "ZELENSKY OFFERS" 210.4 px / "FRONTLINE
  CEASEFIRE" 256.0 px, no orphan. Full page viewed: all three headlines sit
  centred in their zones.

## Card 10 sourcing (the three numbers)

- **Turnout >80%** — CNE via Prensa Latina (voting ended 17:00 Quito,
  turnout over 80% at close; 5,749 authorities elected; no quick count, no
  winners declared, final results not until February 2027).
- **34 stations moved in 6 provinces** — CNE, confirmed in Spanish by El
  Hoy, Panorama Ecuador, Prensa Mercosur and Ecuador Inmediato: 34 recintos
  relocated (Guayas 16, Los Rios 10, Esmeraldas 4, Galapagos 2, Carchi 1,
  El Oro 1), cut 22:00 on 28 Nov (up from 29 at the 17:00 cut, 11
  initially).
- **2,500 contingency sites** — CNE president Cabrera via Teleamazonas
  (18 Nov: "alrededor de 2.500 espacios alternativos"); FM Mundo (15 Nov
  simulation: "mas de 2.500 recintos alternativos de contingencia"); LEXIS
  ("mas de 2.500 espacios alternativos"). These are backup/alternative
  polling sites prepared by CNE — not the teleSUR "2.500 observadores
  electorales" (election observers) the round-6 reviewer cited.

## Other measurements

- All 15 card bodies exactly 2 lines, each ending with a full stop; no
  truncation anywhere (measured by wrap at the card text widths).
- All 15 headlines fit their zones (big <= 298 px, small <= 222 px).
- Story count 40 = 3 big + 12 small + 25 briefs; numbering 1-40 continuous.
- World-map dots: all at true projected positions except Tokyo (13), offset
  (17, -12) to (235.4, 827.3) = 166.8E/49.3N (Sea of Okhotsk) because
  Beijing (12) is 18 px away; the leader points back to Tokyo. This offset
  is unchanged from v5, was not flagged in round 6, and reads as Japan's dot
  displaced north-east with a leader.
- Inset dots: all on land (point-in-polygon), pairwise >= 14 px.
- Small-card source lines sit 1 px above the card bottom frame (same as the
  final edition; not flagged in round 5 or 6).

## Defects found during v6 verification and fixed before delivery

1. The "GULF" label was drawn before the Gulf channel polygon, so the
   channel covered it — the inset was unlabeled. Fixed by drawing the label
   after the channel; re-rendered and viewed at 4x.
2. The lengthened footer line ("Europe and Gulf dots are in the insets.")
   ran to 1029.6 px and was clipped at the right edge (ink found at x=1023).
   Fixed by dropping the redundant "Pictures drawn in code" phrase (the
   masthead already says "15 DRAWN SCENES"); the footer now ends at 911 px.
   Re-rendered; footer ink right edge measured at 911.

## Files in this directory

main.py, stories.py, render.py, entry.png.b64, README.md, LICENSE,
VERIFY-v6.md, VERIFY-final.md (kept from the v5 copy for reference),
fonts/ (3 DejaVu TTFs, copied from v5), .makefun/owner.json (copied from
v5), entry.png, entry_300.png (render outputs, not submitted).
