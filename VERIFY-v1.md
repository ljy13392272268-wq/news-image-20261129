# news-image-20261129 v1 — verification note

Built 2026-11-29 00:02–00:10 UTC by the post-opening builder session.
Press time on the page: 00:09 UTC. Early edition: the day was still
running, so this page carries only what had happened or been first
reported on 29 Nov 2026 by press time. The final edition, pressed after
the day ends everywhere, must expand the story list to 29–35.

## Image

- 1024 x 1024 RGB PNG, 176,386 bytes (under the 1 MiB cap)
- main.py run 1 sha256: 7e42b2a09edd829cd927dc476ece5247a3da31062f8f261a1000dddfe25b61fa
- main.py run 2 sha256: 7e42b2a09edd829cd927dc476ece5247a3da31062f8f261a1000dddfe25b61fa
- Two runs byte-identical. Rendered entry.png sha256 matches both runs.
- Viewed at 100% and at 300 px: no clipped text; date, KPI numbers and
  big headlines readable at 300 px; small-card text is for zoomed reading.

## Kit check (1129 kit, 2026-11-29 00:10 UTC)

`node cli/makefun.mjs check --kit . --repo <v1 dir> --worktree`

- 4 passed, 1 failed, 14 skipped, 5 checked at submission.
- Passed: competition_open, snapshot (13 files, 3,813,191 bytes),
  license_osi (MIT), entrypoint (main.py, python3.13).
- Failed (expected at this stage): transcripts_present — no transcripts
  bundled yet; bundling is a later step, done by the parent agent.
- The 5 at-submission items (repo_public, repo_owner, repo_created_after_open,
  commit_in_repo, duplicate_snapshot) are normal pre-push items; the repo
  is not created or pushed yet. .makefun/owner.json with the payout wallet
  is present in the directory.

## Stories — 23 total (3 big + 8 small + 12 briefs)

Region split: Europe 16, Latin America 5, Middle East 2 (Europe-heavy:
at 00:09 UTC the day's verifiable news was two European elections plus
European sport; the final refresh must rebalance as global news lands).

### Big cards

1. SPAIN VOTES FOR A NEW PARLIAMENT (EU, CONFIRMED, polls open 08:00 UTC)
   Snap general election; 38.6m eligible; 350 Congress + 209 Senate seats;
   polls 09:00-20:00 CET; PP leads final polls, PP+Vox projected above 176.
   Sources: Reuters live results; Spain Interior Ministry; El Pais / 40dB.
2. ECUADOR VOTES FOR 5,749 POSTS (LA, CONFIRMED, polls open 12:00 UTC)
   Sectional elections; 13.8m voters; 222 mayors, 23 prefects; main
   opposition (Citizen Revolution) barred; El Nino floods moved 10 polling
   stations; 26 OAS observers. Sources: Prensa Latina; CNE; OAS.
3. RUSSELL ON POLE FOR QATAR GP (ME, CONFIRMED, race 16:00 UTC)
   57 laps at Lusail under lights; Russell 13th career pole, 0.128s over
   champion Antonelli; Mercedes front-row lockout; Norris 3rd.
   Sources: Reuters; AP. (Pole itself was set Sat 28 Nov; the race is the
   29 Nov event — the card is framed as race day, not as the pole.)

### Small cards

4. CHESS: GAME 5 IN GENEVA (EU, CONFIRMED, 14:00 UTC) — Sindarov (White)
   vs Gukesh; 2-2 after four draws; ratings Sindarov 2782, Gukesh 2710.
   Sources: Chess.com; FIDE.
5. DAVIS CUP FINAL (EU, CONFIRMED) — Spain vs Italy, Bologna; Spain beat
   Britain 2-0 on Sat 28 Nov; Italy chase a fourth straight title; Ferrer's
   last tie as Spain captain. Source: Reuters.
6. ARSENAL HOST MAN CITY (EU, REPORTED) — holders and leaders Arsenal vs
   Man City, early title showdown. Sources: Al Jazeera; BBC.
7. EVERTON v LIVERPOOL (EU, REPORTED) — Merseyside derby. Source: BBC.
8. CATHERINE'S FILM AIRS (EU, REPORTED) — Princess of Wales documentary
   "Heal" airs BBC One 18:40. Source: BBC.
9. SPAIN VOTES BY DIGITAL ID (EU, REPORTED) — MiDNI app accepted as ID for
   the first time; 1.6m first-time voters. Source: Interior Ministry.
10. ECUADOR MOVES 10 POLLS (LA, REPORTED) — El Nino floods move voting in
    five provinces; 2,500 alternative sites ready. Sources: Prensa Latina; CNE.
11. BRIGHTON v NEWCASTLE (EU, REPORTED) — Premier League, 14:00.
    Source: BBC.

### Briefs (12)

- Spain: turnout figures at 14:30 CET and 18:30 (Interior Ministry)
- Spain deploys 100,727 security staff at 22,493 venues (Interior Ministry)
- Spain: court bars 163,355 "grandchildren law" voters (Supreme Court)
- Spain's election costs over EUR 243m; 61,033 polling tables (Interior Ministry)
- PP and Vox above 176 in final polls; CIS the outlier (El Pais / 40dB)
- Ecuador: 26 OAS observers watch the vote (OAS)
- Ecuador: electoral council suspends the quick count (CNE)
- Ecuador: eight provinces under a state of emergency (CNE)
- Qatar GP: Norris third, Piastri fourth, Hadjar fifth (Reuters)
- Davis Cup: Sinner out; Cobolli faces Alcaraz for Italy (Reuters)
- Chess: Gukesh 2710, Sindarov 2782; first to 7.5 points (FIDE)
- Strictly Come Dancing: Week 10 results tonight (BBC)

## DATE CHECK (10 items, all excluded from the main stories)

- SAT 28: Taiwan votes (KMT 11 of 22; nuclear vote passes 62%)
- SAT 28: Myanmar strikes (21 dead at a wedding; 29 at a school)
- SAT 28: Ukraine (10 killed, 7 in Nizhyn; Russia claims 1,246 drones downed)
- SAT 28: Kunar school blast (10 dead, 110 hurt)
- SAT 28: UK DWP confirms cyber attack; benefits systems offline
- SAT 28: M5.0 quake off Los Angeles
- SAT 28: Tirana protests turn violent; 8 hurt
- SAT 28: Brentford 4-0 Man Utd; Spain reach Davis Cup final 2-0
- TUE 24: Huawei fraud-case verdict — not 29 Nov news
- SUN 22: COP31 ends with no deal — not 29 Nov news

## Unverified / judgement calls

- Qatar GP start time: 16:00 UTC taken from The Times TV listing ("Sunday,
  4pm"); not independently confirmed against the official schedule. If the
  real lights-out is 14:00 UTC, the timeline node is wrong.
- The 00:09 UTC press time means the page is thin on non-European news and
  on reported (not scheduled) events. The final refresh after the day ends
  must replace the "today" framing with results (Spain/Ecuador counts,
  Qatar GP winner, Davis Cup winner, chess Game 5 result, football scores)
  and expand to 29-35 stories with a balanced region split.
- Region counts on the page are computed from the lists at render time
  (EU 16, LA 5, ME 2 = 23).
- Map dots for the two London cards and the two Madrid cards are nudged
  apart by the renderer's collision logic; true positions are in stories.py.
