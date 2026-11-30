# -*- coding: utf-8 -*-
"""Story data for the Sunday 29 November 2026 front page, FINAL edition.

40 stories: 3 big cards + 12 small cards + 25 one-line briefs (16-40).
Every item happened, or was first reported, on Sunday 29 November 2026
(UTC). Anything from another day is listed in DATE_CHECK instead, never
as a main story. Facts were checked in this session against wire
services and major outlets; the briefs carry their source on the page.

Press time is fixed text, set when the page was rendered; the program
never reads a clock. This is the final edition: 29 November has ended
everywhere. Levels: CONFIRMED (two or more outlets), OFFICIAL (on the
record), REPORTED (one wire or outlet), CLAIM (one side's account).
"""

PRESS_TIME = "21:11 UTC 30 Nov"
EDITION = "FINAL EDITION"

# Big headline cards, in reading order.
BIG = [
    dict(
        n=1, region="WEU", level="CONFIRMED",
        kicker="SPAIN · SNAP ELECTION",
        headline="RIGHT WINS 186 SEATS",
        text="PP won 132, Vox 52; with UPN the right bloc has 186 of 350. "
             "Sánchez conceded to Feijóo.",
        stat="PP 132 · VOX 52 · PSOE 116 · UPN 2 · OTH 48",
        source="Interior Ministry · Reuters · El País",
        scene="seats", utc="19:00", lon=-3.7, lat=40.4,
        why="WHY IT MATTERS: Eight years of Sánchez end.",
    ),
    dict(
        n=2, region="ME", level="CLAIM",
        kicker="HORMUZ · TANKER CLAIM",
        headline="IRAN: 3 TANKERS MINED",
        text="IRGC says three tankers hit mines; CENTCOM says it sank a "
             "mine-layer, and lanes are clear.",
        stat="3 TANKERS · NO NAMES · NO PROOF YET",
        source="IRGC · CENTCOM · Reuters",
        scene="tanker", utc="18:00", lon=56.5, lat=26.6,
        why="WHY IT MATTERS: A spark at the oil chokepoint.",
    ),
    dict(
        n=3, region="EEU", level="CONFIRMED",
        kicker="UKRAINE · CEASEFIRE OFFER",
        headline="ZELENSKY OFFERS FRONTLINE CEASEFIRE",
        text="Ukraine would halt the war along the front line and talk, "
             "Zelensky said; Trump called it progress.",
        stat="FRONTLINE FREEZE · TRUMP: PROGRESS",
        source="Al Jazeera · Reuters",
        scene="ceasefire", utc="09:00", lon=30.5, lat=50.4,
        why="WHY IT MATTERS: A first opening to end the war.",
    ),
]

# Second-tier cards, four across and three down.
SMALL = [
    dict(
        n=4, region="WEU", level="CONFIRMED",
        banner="3–2 · WEU",
        headline="SINDAROV WINS GAME 5",
        text="Sindarov beat Gukesh in 47 moves after 31...Qd2; the match "
             "stands 3–2.",
        source="Chess.com · FIDE", scene="chess", lon=6.1, lat=46.2,
    ),
    dict(
        n=5, region="WEU", level="CONFIRMED",
        banner="2–1 · WEU",
        headline="ITALY KEEP DAVIS CUP",
        text="Italy beat Spain 2–1 in Bologna; Musetti won twice, Alcaraz "
             "the middle rubber.",
        source="Reuters · AP", scene="tennis", lon=11.3, lat=44.5,
    ),
    dict(
        n=6, region="WEU", level="CONFIRMED",
        banner="2–2 · WEU",
        headline="ARSENAL 2–2 MAN CITY",
        text="Arsenal 2–2 Man City: Timber's late leveller kept a six-point lead.",
        source="BBC · Reuters", scene="arsenal", lon=-0.1, lat=51.5,
    ),
    dict(
        n=7, region="WEU", level="CONFIRMED",
        banner="1–1 · WEU",
        headline="DERBY ENDS ALL SQUARE",
        text="Everton 1–1 Liverpool: Szoboszlai scored, then an own goal "
             "levelled it.",
        source="BBC · Reuters", scene="everton", lon=-3.0, lat=53.4,
    ),
    dict(
        n=8, region="AFR", level="OFFICIAL",
        banner="6,025 DEAD · AFR",
        headline="EBOLA TOLL HITS 6,025",
        text="DR Congo Ebola: 6,025 dead of 12,254 cases in eight "
             "provinces.",
        source="DRC Health Ministry", scene="cross", lon=15.3, lat=-4.3,
    ),
    dict(
        n=9, region="WEU", level="OFFICIAL",
        banner="54.3% YES · WEU",
        headline="SWISS EASE ARMS EXPORTS",
        text="Swiss voters backed easing arms exports 54.3%; fireworks "
             "curbed too.",
        source="Swiss Chancellery", scene="swiss", lon=7.4, lat=46.9,
    ),
    dict(
        n=10, region="SAM", level="OFFICIAL",
        banner="COUNTING NOW · SAM",
        headline="ECUADOR VOTES, WAITS",
        text="Turnout topped 80%; 34 stations moved, 2,500 contingency sites.",
        source="CNE · Prensa Latina · Teleamazonas", scene="ecuador", lon=-78.5, lat=-0.2,
    ),
    dict(
        n=11, region="ME", level="CONFIRMED",
        banner="ANTONELLI WINS · ME",
        headline="ANTONELLI TAKES QATAR",
        text="Antonelli won in Qatar by 31.5s, his 10th win; Russell "
             "second, Piastri third.",
        source="Formula 1 · Reuters", scene="chequer", lon=51.5, lat=25.4,
    ),
    dict(
        n=12, region="EAS", level="OFFICIAL",
        banner="2.704m SAT · EAS",
        headline="CHINA'S EXAM DRAWS 2.7m",
        text="2.704m sat China's civil service exam; 88.6% turned up, 97 "
             "qualified per post.",
        source="People's Daily", scene="exam", lon=116.4, lat=39.9,
    ),
    dict(
        n=13, region="EAS", level="CONFIRMED",
        banner="2:22.7 · EAS",
        headline="OMBUDSMAN TAKES THE CUP",
        text="Ombudsman won the Japan Cup in 2:22.7; Calandagan second.",
        source="BloodHorse · JRA", scene="turf", lon=139.7, lat=35.7,
    ),
    dict(
        n=14, region="NAM", level="CONFIRMED",
        banner="6,250 DELAYED · NAM",
        headline="US FLIERS FACE LONG DAY",
        text="6,250+ US flights were delayed and 649 cancelled by 8:30pm ET.",
        source="FlightAware · BBC", scene="plane", lon=-122.4, lat=37.6,
    ),
    dict(
        n=15, region="ME", level="CONFIRMED",
        banner="ISF PILOT · ME",
        headline="ISRAEL OKS GAZA FORCE",
        text="Israel approved a pilot Gaza force to disarm Hamas.",
        source="Reuters · Fox News", scene="gaza", lon=34.5, lat=31.5,
    ),
]

# One-line briefs, numbered on from the cards (16-40), two columns at
# the foot of the page. Every brief is 29 November news and carries its
# source on the same line.
BRIEFS = [
    dict(n=16, region="WEU",
         text="Brighton 0–1 Newcastle: Barnes penalty settles it",
         src="BBC"),
    dict(n=17, region="WEU",
         text="Palace 2–3 Hull: Slater's 80th-minute winner",
         src="BBC"),
    dict(n=18, region="WEU",
         text="Fulham 1–2 Bournemouth: Kluivert winner, then red",
         src="BBC"),
    dict(n=19, region="WEU",
         text="Sunderland 0–2 Spurs: Maddison brace",
         src="BBC"),
    dict(n=20, region="WEU",
         text="Strictly: Graeme Hall out; Goodrem tops with 44",
         src="BBC"),
    dict(n=21, region="WEU",
         text="Catherine's film about her cancer airs on BBC One",
         src="BBC"),
    dict(n=22, region="WEU",
         text="MiDNI counts as ID at Spanish polls",
         src="Interior Ministry"),
    dict(n=23, region="WEU",
         text="Spain turnout 79.5%, best since 1982",
         src="Interior Ministry"),
    dict(n=24, region="EEU",
         text="140 drones fired; Ukraine downed 101",
         src="Air Force"),
    dict(n=25, region="EEU",
         text="Kharkiv strikes injure 14",
         src="Kyiv Independent · update"),
    dict(n=26, region="WEU",
         text="Schiphol fog cancels 57, delays 246",
         src="EUROCONTROL"),
    dict(n=27, region="NAM",
         text="NFL: Giants edge Colts 34–30 on punt return",
         src="Reuters"),
    dict(n=28, region="OCE",
         text="Sevens: NZ women 27–0 Japan, Fiji men win",
         src="World Rugby"),
    dict(n=29, region="OCE",
         text="Tall Blacks beat Syria 116–83, book World Cup 2027",
         src="FIBA"),
    dict(n=30, region="OCE",
         text="England seal T20 series; Marsh 119 in vain",
         src="Reuters"),
    dict(n=31, region="SAS",
         text="Mohun Bagan beat East Bengal 1–0, Kolkata Derby",
         src="IANS"),
    dict(n=32, region="SAS",
         text="Modi hosts 140th Mann Ki Baat radio show",
         src="IANS"),
    dict(n=33, region="SEA",
         text="Thailand warns of heavy rain in the south",
         src="Met Dept"),
    dict(n=34, region="SAM",
         text="Innospace rocket test succeeds from Alcântara",
         src="Yonhap"),
    dict(n=35, region="SAM",
         text="Neymar hits 500 as Santos beat Vitória 3–2",
         src="Supersport"),
    dict(n=36, region="CAM",
         text="WHO chief urges US to lift Cuba sanctions",
         src="FAZ"),
    dict(n=37, region="AFR",
         text="Sudan: 14 killed in West Kordofan drone strikes",
         src="AFP"),
    dict(n=38, region="AFR",
         text="Angola edge Mauritania 5–4 in Beach Soccer AFCON",
         src="CAF"),
    dict(n=39, region="AFR",
         text="Ethiopia's Tola wins Florence Marathon",
         src="Abay Times"),
    dict(n=40, region="AFR",
         text="Iran claims US is building bases in Kenya",
         src="IRGC"),
]

# Region colour bars. Counts are computed from the lists above at render
# time; the order here is the display order.
REGIONS = [
    ("WEST EUROPE", "WEU", "#12233A"),
    ("AFRICA", "AFR", "#7A3B6E"),
    ("E. EUROPE", "EEU", "#33546D"),
    ("M. EAST", "ME", "#8C1C16"),
    ("S. AMERICA", "SAM", "#7A6A55"),
    ("OCEANIA", "OCE", "#546E7A"),
    ("E. ASIA", "EAS", "#B5541E"),
    ("S. ASIA", "SAS", "#6B4E9E"),
    ("N. AMERICA", "NAM", "#1E6B52"),
    ("C. AMERICA", "CAM", "#A67C00"),
    ("SE ASIA", "SEA", "#2E7D8A"),
]

# Gulf inset box (x, y, w, h) on the 1024x1024 page. It sits in the empty
# South Pacific water at the foot of the world map, lon 47..61, lat
# 23..31, so Hormuz (2) and Lusail (11) sit on their true positions
# instead of being thrown into the wrong country by anti-collision
# offsets (at map scale the two true points are only 3.6 px apart).
# 54x38: the round-7 reviewer asked for ~60x42, which does not fit
# (South America's west coast is at x 82-87, the map frame ends at 922);
# 54x38 is the largest that clears the coast by 2 px and stays in frame.
GULF_BOX = (26, 882, 54, 38)

# Europe-inset dot positions (x, y) on the 1024x1024 page. Inset box is
# (252, 806, 132, 110), lon -12..33, lat 35..71. Dots 1/4/5/6 sit on
# their true city positions. Dots 3 (Kyiv), 7 (Liverpool) and 9 (Bern)
# are fanned out from their anchors with a 2 px leader line, so no two
# dots sit closer than 14 px: minimum pairwise distance 14.9 px. Every
# placed dot sits on the inset landmass.
INSET_POS = {
    1: (276, 900),
    3: (373, 869),
    4: (305, 882),
    5: (320, 887),
    6: (287, 866),
    7: (276, 856),
    9: (318, 872),
}

# True city positions in the inset projection (rounded); the leader line
# for an offset dot runs from its placed dot back to this anchor. Dot 9
# (Bern) is nudged 5.8 px off its true position to (314, 877) so the
# leader starts outside dot 4 (Geneva, r=6 + paper outline, outer edge
# 7.0 px): the start is 10.30 px from Geneva's centre, the 2 px leader's
# inner edge at 9.30 px, leaving a 2.30 px sand gap visible at 1:1.
# The 5.83 px anchor-to-true distance is 0.83 px over the 5 px budget,
# but the round-8 brief's example is (314, 877) and the break needs the
# extra 2-3 px; the placed dot (318, 872) is unchanged.
INSET_ANCHOR = {
    1: (276, 900),
    3: (377, 869),
    4: (305, 882),
    5: (320, 887),
    6: (287, 866),
    7: (278, 860),
    9: (314, 877),
}

# Map legend: place name for each numbered card, in card order.
MAP_LEGEND = [
    (1, "Madrid"), (2, "Hormuz"), (3, "Kyiv"), (4, "Geneva"),
    (5, "Bologna"), (6, "London"), (7, "Liverpool"), (8, "Kinshasa"),
    (9, "Bern"), (10, "Quito"), (11, "Lusail"), (12, "Beijing"),
    (13, "Tokyo"), (14, "San Francisco"), (15, "Gaza"),
]

# Spain seat shares for the arc chart on big card 1: (label, seats, colour).
SEATS = [
    ("PP", 132, "#00529B"),
    ("VOX", 52, "#5CB531"),
    ("PSOE", 116, "#E30613"),
    ("UPN", 2, "#F2A900"),
    ("OTH", 48, "#8A8A82"),
]

KPI = [
    ("186", "Spain's right-bloc seats"),
    ("3", "3 tankers hit, Iran says"),
    ("6,025", "DRC Ebola deaths"),
    ("2–1", "Italy keep the Davis Cup"),
    ("31.5s", "Qatar GP winning margin"),
    ("54.3%", "Swiss arms-export vote"),
]

# UTC timeline nodes, in time order. All labels are past tense: the day
# has ended.
TIMELINE = [
    ("08:00", "Polls opened"),
    ("12:00", "Ecuador voted"),
    ("13:30", "Turnout"),
    ("14:00", "Chess Game 5"),
    ("16:00", "Qatar GP"),
    ("16:30", "Arsenal v Man City"),
    ("18:40", "Catherine film"),
    ("19:00", "Polls closed"),
]

# Excluded items: dated, so the reader sees nothing from another day
# slipped in. Scores and counts are as known at the end of 29 Nov.
DATE_CHECK = [
    ("SAT 28", "Taiwan votes: KMT 11 of 22; nuclear vote passes"),
    ("SAT 28", "Man Utd 0–4 Brentford (home team first)"),
    ("SAT 28", "Libertadores final: Palmeiras 1–0 Estudiantes"),
    ("SAT 28", "M5.0 quake off Los Angeles; felt across the city"),
    ("SAT 28", "Kunar school blast: 10 dead, 110 hurt"),
    ("SAT 28", "Myanmar wedding strike: 21 dead"),
    ("TUE 24", "Huawei fraud-case verdict — not 29 Nov news"),
    ("SUN 22", "COP31 ends with no deal — not 29 Nov news"),
    ("MON 30", "Duterte trial opens — not 29 Nov news"),
]
