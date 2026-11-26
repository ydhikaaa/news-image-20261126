"""Story data for the news-image-20261126 entry.

Every story below was checked against reporting dated Thursday
26 November 2026 (any time zone) before it was included.  Items that
turned out to belong to an earlier day are named in DATE_CHECK so the
reader can see what was deliberately left out and why.
"""

DAY_NAME = "Thursday 26 November 2026"

SUBHEAD = (
    "A nor'easter empties New York's parade route, EU leaders clash over "
    "Kyiv's money in Brussels, and India keeps Constitution Day in the "
    "shadow of 26/11."
)

# region code -> (label, colour used in the region bar)
REGIONS = {
    "NA": ("North America", "#2e6da4"),
    "SA": ("South America", "#7fb069"),
    "EU": ("Europe", "#3f7cac"),
    "ME": ("Middle East", "#c1666b"),
    "AF": ("Africa", "#e0a458"),
    "AS": ("South Asia", "#8e6cc8"),
    "EA": ("East Asia", "#d1495b"),
    "OC": ("Oceania", "#4fa3a5"),
    "WO": ("World", "#6c757d"),
}

# The three lead stories: (number, region, kicker, headline, summary,
# source, status, scene key)
LEADS = [
    (
        1, "NA", "NEW YORK · USA",
        "Nor'easter grounds Macy's 100th parade",
        "Gusts to 65 mph over New York on Thanksgiving; the parade "
        "moves to Saturday, a first in 100 years.",
        "Reuters", "CONFIRMED", "parade",
    ),
    (
        2, "EU", "BRUSSELS · EUROPE",
        "EU leaders clash over budget and Kyiv aid",
        "Summit opens on the 2028-34 budget and a EUR 45bn Ukraine "
        "loan for 2027; a Lagarde successor is in play.",
        "Council of the EU", "OFFICIAL", "eu",
    ),
    (
        3, "AS", "MUMBAI · INDIA",
        "India marks Constitution Day, 18 years since 26/11",
        "Seventy-seven years since the Constitution was adopted; "
        "tributes to the 166 killed in Mumbai in 2008.",
        "PTI", "OFFICIAL", "candle",
    ),
]

# Stories 4-13, the small drawn cards: same tuple shape as LEADS.
CARDS = [
    (
        4, "ME", "GAZA · MIDDLE EAST",
        "Israeli strike kills Hamas security chief",
        "AP reports the strike as Israel presses its campaign "
        "across the enclave.",
        "AP", "REPORTED", "gaza",
    ),
    (
        5, "ME", "STRAIT OF HORMUZ",
        "Two tankers hit naval mines in the strait",
        "Iran says the ships ignored routing orders; others are "
        "told to coordinate.",
        "Reuters", "REPORTED", "tanker",
    ),
    (
        6, "ME", "RAS TANURA · SAUDI ARABIA",
        "Houthis say they hit Saudi Arabia's biggest refinery",
        "Riyadh says four drones were downed a day after a tower "
        "strike hurt 11.",
        "Reuters", "CLAIM", "refinery",
    ),
    (
        7, "EU", "KYIV · UKRAINE",
        "Ukraine downs 88 of 112 Russian drones overnight",
        "The air force calls it the night's main attack; Poland "
        "urges NATO cover.",
        "Ukrainian Air Force", "REPORTED", "drone",
    ),
    (
        8, "EU", "GENEVA · CHESS",
        "Gukesh v Sindarov: Game 3 of the title match",
        "Level at 1-1 after two draws; Game 3 of the title match "
        "is today.",
        "FIDE", "ONGOING", "chess",
    ),
    (
        9, "AS", "DHAKA · BANGLADESH",
        "Garment minimum wage rises 36%",
        "Entry pay climbs to Tk 17,000 for the workers who sew "
        "the world's clothes.",
        "AFP", "CONFIRMED", "factory",
    ),
    (
        10, "OC", "CANBERRA · OCEANIA",
        "Solomons' China pact lapses as Australia treaty begins",
        "AU$740m over ten years; no foreign base; Honiara consults "
        "Canberra.",
        "ABC", "CONFIRMED", "islands",
    ),
    (
        11, "EA", "SEOUL · MARKETS",
        "Asian stocks bounce back in early trade",
        "Kospi +2% and Nikkei +1.8% as chip shares steady after "
        "the AI sell-off.",
        "Yonhap", "REPORTED", "chart",
    ),
    (
        12, "WO", "ORBIT · SPACE",
        "Shenzhou-24 crew at Tiangong; a first for Pakistan",
        "The new crew includes the first Pakistani in orbit, up "
        "on Shenzhou-24.",
        "Xinhua", "CONFIRMED", "station",
    ),
    (
        13, "NA", "WASHINGTON · TRADE",
        "US proposes tariffs on 14 trading partners",
        "Duties of 15-35% proposed; India rejects the 'excess "
        "capacity' finding.",
        "Reuters", "CONFIRMED", "crates",
    ),
]

# Stories 14-50, one line each: (region, text, source)
ALSO = [
    ("AF", "Cairo - tanker fire kills at least 30", "AFP"),
    ("AS", "Delhi - cabinet okays Rs 19,934 crore projects", "DD News"),
    ("AS", "Delhi - IITs add 6,000 seats: robotics, AI, space", "Govt"),
    ("AS", "Mumbai - 1,220 register for IPL 2027 auction", "BCCI"),
    ("AS", "Sooryavanshi, 15, smashes 204 off 53 balls", "Cricinfo"),
    ("AS", "India wins Visitors' Lion at Venice Biennale", "AIR"),
    ("AS", "Goa - Film Bazaar: 2,288 delegates, 54 countries", "AIR"),
    ("AS", "India to host Thomas and Uber Cups in 2028", "BWF"),
    ("AS", "Kathmandu - India signs Rs 15,000 crore Nepal package", "PTI"),
    ("AS", "Bengaluru - Flipkart's chief executive steps down", "Reports"),
    ("EU", "Ukraine hits a Russian airfield, two refineries", "SBU"),
    ("EU", "Poland urges NATO to down Russian missiles", "Reports"),
    ("EU", "Murmansk governor held in corruption case", "Reuters"),
    ("EU", "PIA shifts UK flights to its own 777s today", "Reuters"),
    ("EU", "Madrid - Bellingham stunner as Real Madrid rout PSV", "UEFA"),
    ("EU", "Belgrade - media owner arrested in Serbia", "Reports"),
    ("ME", "Judges urge dropping Netanyahu's harshest charges", "Reports"),
    ("ME", "Iran to execute two protesters at dawn - families", "Reports"),
    ("ME", "Coalition strikes Hodeidah after Houthi attacks", "Reuters"),
    ("ME", "Gaza - UN sacks agency staff on unproven claims", "Guardian"),
    ("AF", "Sudan drone strikes kill 19 in Blue Nile homes", "Reuters"),
    ("AF", "Saudi national kidnapped by IS men in Niger", "Reuters"),
    ("AF", "Swiss tourist killed by elephants in Cameroon", "AP"),
    ("AF", "Nigeria seizes $220m of meth, holds five", "Reports"),
    ("AF", "Zambia bans protests over term limits", "Reports"),
    ("NA", "Sacramento - California warns of king-tide flooding", "BBC"),
    ("NA", "Washington - US jobless claims fall to 189,000", "Reuters"),
    ("NA", "Iowa - army blows up 5t seized explosives", "Al Jazeera"),
    ("NA", "Six missing after small plane crashes at sea", "AP"),
    ("SA", "Bogota - 20 hostages freed after 17-hour siege", "AP"),
    ("SA", "Wolbachia mosquitoes cut dengue in Brazil", "Study"),
    ("EA", "Shanghai party chief Chen Jining probed", "Reuters"),
    ("EA", "Japan honours Super 30's Anand Kumar", "Reports"),
    ("EA", "Jakarta - $50bn Chinese smart-city deal signed", "Reports"),
    ("OC", "Virgin Australia staff strike at 4 airports", "ASU"),
    ("WO", "ESA's Hera reveals DART crater on Dimorphos", "ESA"),
    ("WO", "Leaked files put Russian war dead near 500,000", "BBC"),
]

# The day in numbers: (big value, caption)
NUMBERS = [
    ("100", "years of Macy's parade: its first weather postponement"),
    ("65 mph", "peak gusts forecast over New York today"),
    ("88 of 112", "Russian drones downed over Ukraine overnight"),
    ("1,220", "players registered for the IPL 2027 auction"),
    ("+36%", "rise in Bangladesh's garment minimum wage"),
    ("Rs 19,934 cr", "of projects approved by India's cabinet"),
]

# The day in UTC: (time, text)
TIMELINE = [
    ("00:00", "Thanksgiving Day begins in the US"),
    ("06:00", "Delhi wakes to Constitution Day"),
    ("09:00", "EU summit opens in Brussels"),
    ("13:30", "Macy's parade due to step off"),
    ("14:00", "Chess Game 3 begins in Geneva"),
    ("15:00", "High-wind warning begins, New York"),
    ("23:00", "The day's 50 stories filed"),
]

# Deliberately excluded: (text, why it is not 26 November news)
DATE_CHECK = [
    "Nigeria schoolgirls freed - confirmed 25 Nov (wire dated 2025)",
    "Nvidia reinstates Jensen Huang - 24 Nov",
    "COP31 ends without a pact - 22 Nov",
    "Belgium strike grounds flights - 23 Nov",
    "Ukraine drones hit Russian ships off Libya - 22 Nov",
    "US shelves Russia business-deal plan - 25 Nov",
    "Paris student march - announced for today, not yet news",
    "Solomon Islands treaty signing - 25 Nov; in force today",
]

FOOTER_MAIN = (
    "Every story here happened, or was first reported, on Thursday "
    "26 November 2026. Sources are named on each story."
)

FOOTER_HOW = (
    "HOW SURE: OFFICIAL = government or organiser - CONFIRMED = two or "
    "more outlets - REPORTED = one named outlet - CLAIM = one side's "
    "account - ONGOING = still unfolding - All scenes are original "
    "drawings, not photographs."
)

SOURCES_LINE = (
    "Sources: Reuters - AP - AFP - BBC - PTI - Xinhua - Yonhap - FIDE - "
    "ABC - NYT - The Guardian - UEFA - Al Jazeera - DD News - AIR - ESA"
)
