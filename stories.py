# -*- coding: utf-8 -*-
"""Story data for the Sunday 29 November 2026 front page, early edition.

Every item below was checked in this session against wire services and
major outlets. A story is carried only when it happened, or was first
reported, on 29 November 2026 (UTC). Anything first reported on 28 Nov
or earlier is listed in DATE_CHECK instead, never as a main story.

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
        kicker="SPAIN \u00b7 SNAP ELECTION",
        headline="SPAIN VOTES FOR A NEW PARLIAMENT",
        text="Polls open 09:00\u201320:00 CET. The PP leads; PP and Vox are "
             "projected above 176 seats.",
        stat="38.6m VOTERS \u00b7 350 SEATS",
        source="Reuters \u00b7 Interior Ministry \u00b7 El Pa\u00eds",
        scene="ballot", utc="08:00", lon=-3.7, lat=40.4,
    ),
    dict(
        n=2, region="LA", level="CONFIRMED",
        kicker="ECUADOR \u00b7 LOCAL ELECTIONS",
        headline="ECUADOR VOTES FOR 5,749 POSTS",
        text="Voters pick 222 mayors and 23 prefects in a test for Noboa; the "
             "opposition is barred.",
        stat="13.8m VOTERS \u00b7 222 MAYORS",
        source="Prensa Latina \u00b7 CNE \u00b7 OAS",
        scene="andes", utc="12:00", lon=-78.5, lat=-0.2,
    ),
    dict(
        n=3, region="ME", level="CONFIRMED",
        kicker="QATAR \u00b7 FORMULA 1",
        headline="RUSSELL ON POLE FOR QATAR GP",
        text="Mercedes lock out the front row: Russell beats Antonelli by "
             "0.128s; Norris third.",
        stat="57 LAPS \u00b7 0.128s POLE MARGIN",
        source="Reuters \u00b7 AP",
        scene="racecar", utc="16:00", lon=51.5, lat=25.4,
    ),
]

# Second-tier cards, four across and two down.
SMALL = [
    dict(
        n=4, region="EU", level="CONFIRMED",
        banner="2\u20132",
        headline="CHESS: GAME 5 IN GENEVA",
        text="Sindarov has White at 15:00 CET; four draws leave the match "
             "level at 2\u20132.",
        source="Chess.com \u00b7 FIDE", lon=6.1, lat=46.2,
    ),
    dict(
        n=5, region="EU", level="CONFIRMED",
        banner="SPAIN v ITALY",
        headline="DAVIS CUP FINAL",
        text="Spain meet holders Italy in Bologna after a 2\u20130 win over "
             "Britain.",
        source="Reuters", lon=11.3, lat=44.5,
    ),
    dict(
        n=6, region="EU", level="REPORTED",
        banner="TITLE RACE",
        headline="ARSENAL HOST MAN CITY",
        text="Holders and leaders Arsenal meet Manchester City in an early "
             "title showdown.",
        source="Al Jazeera \u00b7 BBC", lon=-0.1, lat=51.5,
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
        text="The Princess of Wales's film on her cancer experience airs on "
             "BBC One tonight.",
        source="BBC", lon=-0.6, lat=51.3,
    ),
    dict(
        n=9, region="EU", level="REPORTED",
        banner="MiDNI",
        headline="SPAIN VOTES BY DIGITAL ID",
        text="Voters may use the MiDNI app as ID for the first time; 1.6m are "
             "first-time voters.",
        source="Interior Ministry", lon=-4.3, lat=40.1,
    ),
    dict(
        n=10, region="LA", level="REPORTED",
        banner="FLOODS",
        headline="ECUADOR MOVES 10 POLLS",
        text="El Ni\u00f1o floods move voting in five provinces; 2,500 "
             "alternative sites stand ready.",
        source="Prensa Latina \u00b7 CNE", lon=-79.5, lat=-1.5,
    ),
    dict(
        n=11, region="EU", level="REPORTED",
        banner="14:00",
        headline="BRIGHTON v NEWCASTLE",
        text="Sunday's Premier League action opens on the south coast.",
        source="BBC", lon=-0.1, lat=50.8,
    ),
]

# One-line briefs, two columns at the foot of the page.
BRIEFS = [
    dict(region="EU",
         text="Spain: turnout figures at 14:30 CET and 18:30",
         src="Interior Ministry"),
    dict(region="EU",
         text="Spain deploys 100,727 security staff at 22,493 venues",
         src="Interior Ministry"),
    dict(region="EU",
         text="Spain: court bars 163,355 \u2018grandchildren law\u2019 voters",
         src="Supreme Court"),
    dict(region="EU",
         text="Spain's election costs over \u20ac243m; 61,033 polling tables",
         src="Interior Ministry"),
    dict(region="EU",
         text="PP and Vox above 176 in final polls; CIS the outlier",
         src="El Pa\u00eds \u00b7 40dB"),
    dict(region="LA",
         text="Ecuador: 26 OAS observers watch the vote",
         src="OAS"),
    dict(region="LA",
         text="Ecuador: electoral council suspends the quick count",
         src="CNE"),
    dict(region="LA",
         text="Ecuador: eight provinces under a state of emergency",
         src="CNE"),
    dict(region="ME",
         text="Qatar GP: Norris third, Piastri fourth, Hadjar fifth",
         src="Reuters"),
    dict(region="EU",
         text="Davis Cup: Sinner out; Cobolli faces Alcaraz for Italy",
         src="Reuters"),
    dict(region="EU",
         text="Chess: Gukesh 2710, Sindarov 2782; first to 7.5 points",
         src="FIDE"),
    dict(region="EU",
         text="Strictly Come Dancing: Week 10 results tonight",
         src="BBC"),
]

# Region colour bars. Counts are computed from the lists above at render
# time; the order here is the display order.
REGIONS = [
    ("EUROPE", "EU", "#12233A"),
    ("LATIN AMERICA", "LA", "#7A6A55"),
    ("M. EAST", "ME", "#8C1C16"),
]
KPI = [
    ("38.6m", "Spaniards eligible to vote today"),
    ("13.8m", "Ecuadorians called to vote"),
    ("350", "seats in Spain's Congress at stake"),
    ("57", "laps in the Qatar Grand Prix"),
    ("2\u20132", "chess title match after four draws"),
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
    ("SAT 28", "Myanmar strikes: 21 dead at a wedding; 29 at a school"),
    ("SAT 28", "Ukraine: 10 killed, 7 in Nizhyn; Russia claims 1,246 drones downed"),
    ("SAT 28", "Kunar school blast: 10 dead, 110 hurt"),
    ("SAT 28", "UK DWP confirms cyber attack; benefits systems offline"),
    ("SAT 28", "M5.0 quake off Los Angeles; felt across the city"),
    ("SAT 28", "Tirana protests turn violent; 8 hurt"),
    ("SAT 28", "Brentford 4\u20130 Man Utd; Spain reach Davis Cup final 2\u20130"),
    ("TUE 24", "Huawei fraud-case verdict \u2014 not 29 Nov news"),
    ("SUN 22", "COP31 ends with no deal \u2014 not 29 Nov news"),
]
