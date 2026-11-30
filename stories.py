# -*- coding: utf-8 -*-
"""Story data for the Sunday 29 November 2026 front page, early edition.

Every card below was checked in this session against wire services and
major outlets. A card is carried only when it happened, or was first
reported, on 29 November 2026 (UTC), or is a scheduled event of that
day known before press time. The briefs are split: TODAY items are 29
November news or scheduled events of the day; CONTEXT items are
background published earlier, marked CTX on the page. Anything first
reported on 28 Nov or earlier is listed in DATE_CHECK instead, never
as a main story.

Press time is fixed text, set when the page was rendered; the program
never reads a clock. This is an early edition: the day was still running
at press time, so the final edition after the day ends will carry more
stories. Levels: CONFIRMED (two or more outlets), OFFICIAL (on the
record), REPORTED (one wire or outlet), CLAIM (one side's account).
"""

PRESS_TIME = "00:09 UTC"
EDITION = "EARLY EDITION"

# Big headline cards, in reading order.
BIG = [
    dict(
        n=1, region="EU", level="CONFIRMED",
        kicker="SPAIN · SNAP ELECTION",
        headline="SPAIN VOTES FOR A NEW PARLIAMENT",
        text="Final polls put the PP ahead; PP and Vox are "
             "projected around the 176-seat line.",
        stat="38.6m VOTERS · 350 CONGRESS SEATS",
        source="Reuters · Interior Ministry · El País",
        scene="ballot", utc="08:00", lon=-3.7, lat=40.4,
    ),
    dict(
        n=2, region="LA", level="CONFIRMED",
        kicker="ECUADOR · LOCAL ELECTIONS",
        headline="ECUADOR VOTES FOR 5,749 POSTS",
        text="Voters pick 222 mayors and 23 prefects among "
             "5,749 posts; the main opposition is barred.",
        stat="13.8m VOTERS · 5,749 POSTS",
        source="Prensa Latina · CNE · OAS",
        scene="andes", utc="12:00", lon=-78.5, lat=-0.2,
    ),
    dict(
        n=3, region="ME", level="CONFIRMED",
        kicker="QATAR · RACE DAY AT LUSAIL",
        headline="QATAR GP: RUSSELL HEADS THE GRID",
        text="Russell took his 13th pole in Saturday qualifying, "
             "0.128s clear of Antonelli; Norris starts third.",
        stat="57 LAPS · 16:00 UTC · LUSAIL",
        source="Reuters · AP · Formula 1",
        scene="racecar", utc="16:00", lon=51.5, lat=25.4,
    ),
]

# Second-tier cards, four across and two down.
SMALL = [
    dict(
        n=4, region="EU", level="CONFIRMED",
        banner="2–2",
        headline="CHESS: GAME 5 IN GENEVA",
        text="Sindarov (White) v Gukesh at 15:00 CET; four draws leave it "
             "2–2.",
        source="Chess.com · FIDE", lon=6.1, lat=46.2,
    ),
    dict(
        n=5, region="EU", level="CONFIRMED",
        banner="SPAIN v ITALY",
        headline="DAVIS CUP FINAL",
        text="Spain meet holders Italy in Bologna after a 2–0 win over "
             "Britain.",
        source="Reuters", lon=11.3, lat=44.5,
    ),
    dict(
        n=6, region="EU", level="REPORTED",
        banner="TITLE RACE",
        headline="ARSENAL HOST MAN CITY",
        text="Leaders Arsenal host Man City in an early title clash.",
        source="Al Jazeera · BBC", lon=-0.1, lat=51.5,
    ),
    dict(
        n=7, region="EU", level="REPORTED",
        banner="DERBY",
        headline="EVERTON v LIVERPOOL",
        text="The Merseyside derby headlines a full Premier League Sunday.",
        source="BBC", lon=-3.0, lat=53.4,
    ),
    dict(
        n=8, region="EU", level="REPORTED",
        banner="18:40",
        headline="CATHERINE'S FILM AIRS",
        text="The Princess of Wales's film about her cancer airs on "
             "BBC One tonight.",
        source="BBC", lon=-0.6, lat=51.3,
    ),
    dict(
        n=9, region="EU", level="REPORTED",
        banner="MiDNI",
        headline="SPAIN VOTES BY DIGITAL ID",
        text="The MiDNI app counts as ID for the first time; 1.6m are "
             "first-time voters.",
        source="Interior Ministry", lon=-4.3, lat=40.1,
    ),
    dict(
        n=10, region="LA", level="REPORTED",
        banner="FLOODS",
        headline="ECUADOR MOVES 29 POLLS",
        text="El Niño floods move 29 polling stations in six provinces; "
             "2,500 sites ready.",
        source="Prensa Latina · CNE", lon=-79.5, lat=-1.5,
    ),
    dict(
        n=11, region="EU", level="REPORTED",
        banner="14:05",
        headline="BRIGHTON v NEWCASTLE",
        text="Sunday's Premier League action continues on the south coast.",
        source="BBC", lon=-0.1, lat=50.8,
    ),
]

# One-line briefs, two columns at the foot of the page. TODAY items are
# 29 November news or scheduled events of the day; CONTEXT items are
# background published earlier and are marked CTX on the page.
TODAY_BRIEFS = [
    dict(region="EU",
         text="Spain: turnout figures at 14:30 CET and 18:30",
         src="Interior Ministry"),
    dict(region="EU",
         text="Strictly Come Dancing: Week 10 results tonight",
         src="BBC"),
    dict(region="AS",
         text="China: 3.45m approved to sit the exam; 97 vie per post",
         src="People's Daily"),
    dict(region="AS",
         text="Japan Cup runs at Tokyo; Ombudsman heads the field",
         src="BloodHorse"),
]

CONTEXT_BRIEFS = [
    dict(region="EU",
         text="Spain deploys 100,727 security staff for the vote",
         src="Interior Ministry"),
    dict(region="EU",
         text="Spain: 163,355 ‘grandchildren law’ voters barred",
         src="Supreme Court"),
    dict(region="EU",
         text="Spain's election costs over €243m; 61,033 tables",
         src="Interior Ministry"),
    dict(region="EU",
         text="PP, Vox around the 176-seat line; CIS disagrees",
         src="El País · 40dB"),
    dict(region="LA",
         text="Ecuador: 26 OAS observers watch the vote",
         src="OAS"),
    dict(region="LA",
         text="Ecuador: CNE suspends the quick count",
         src="CNE"),
    dict(region="LA",
         text="Ecuador: eight provinces under security emergency",
         src="CNE"),
    dict(region="EU",
         text="Davis Cup: Sinner out; Cobolli faces Alcaraz",
         src="Reuters"),
]

# Region colour bars. Counts are computed from the lists above at render
# time; the order here is the display order.
REGIONS = [
    ("EUROPE", "EU", "#12233A"),
    ("LATIN AMERICA", "LA", "#7A6A55"),
    ("M. EAST", "ME", "#8C1C16"),
    ("ASIA", "AS", "#7A3B6E"),
]

# Europe-inset dot positions (x, y) on the 1024x1024 page. Dots 1/4/5/6
# sit on their true city positions. Dots 7/8/9/11 are fanned out from
# their anchors (INSET_ANCHOR, within 1 px of the true projection) with
# a 1 px leader line, so no two dots hide each other: minimum pairwise
# distance 15.0 px, longest leader 19.4 px. Every placed dot sits on the
# inset landmass (7/8/11 fully, 9 at 75%, 6 at 67% — London is coastal).
INSET_POS = {
    1: (279, 848),
    4: (308, 830),
    5: (323, 835),
    6: (290, 814),
    7: (281, 800),
    8: (290, 833),
    9: (275, 833),
    11: (309, 812),
}

# True city positions in the inset projection (rounded); the leader line
# for an offset dot runs from its placed dot back to this anchor.
INSET_ANCHOR = {
    1: (279, 848),
    4: (308, 830),
    5: (323, 835),
    6: (290, 814),
    7: (281, 808),
    8: (288, 814),
    9: (278, 848),
    11: (290, 816),
}

KPI = [
    ("38.6m", "Spaniards eligible to vote today"),
    ("13.8m", "Ecuadorians called to vote"),
    ("350", "seats in Spain's Congress at stake"),
    ("57", "laps in the Qatar Grand Prix"),
    ("2–2", "chess title match after four draws"),
    ("5,749", "local posts on Ecuador's ballot"),
]

# UTC timeline nodes, in time order.
TIMELINE = [
    ("08:00", "Spain polls open"),
    ("12:00", "Ecuador polls open"),
    ("13:30", "Spain turnout No. 1"),
    ("14:00", "Chess Game 5"),
    ("16:00", "Qatar GP lights out"),
    ("16:30", "Arsenal v Man City"),
    ("18:40", "Catherine film airs"),
    ("19:00", "Spain polls close"),
]

# Excluded items: dated, so the reader sees nothing from another day
# slipped in. The last two are the traps from the 25 Nov edition.
DATE_CHECK = [
    ("SAT 28", "Taiwan votes: KMT takes 11 of 22 posts; nuclear vote passes 62%"),
    ("SAT 28", "Myanmar strikes: 21 dead at a wedding; 26 Nov school strike, 29 dead"),
    ("SAT 28", "Ukraine: 10 killed, 7 in Nizhyn; Russia claims 1,246 drones downed"),
    ("SAT 28", "Kunar school blast: 10 dead, 110 hurt"),
    ("SAT 28", "UK DWP confirms cyber attack; benefits systems offline"),
    ("SAT 28", "M5.0 quake off Los Angeles; felt across the city"),
    ("SAT 28", "Netanyahu offers Eisenkot first turn as PM"),
    ("SAT 28", "Brentford 4–0 Man Utd; Spain reach Davis Cup final 2–0"),
    ("TUE 24", "Huawei fraud-case verdict — not 29 Nov news"),
    ("SUN 22", "COP31 ends with no deal — not 29 Nov news"),
]
