"""Entry program for make.fun news-image-20261126.

Writes the one-page newspaper image to /output/entry.png (or to the
directory named by MAKEFUN_OUTPUT_DIR, else ./out/entry.png), and also
keeps a copy as entry.png beside this file. Deterministic: no network,
no clock, no randomness.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from draw import render

DATE_LINE = "Thursday 26 November 2026"
SUBHEAD = ("Gaza strikes kill nine  ·  Kim orders nuclear build-up  ·  "
           "Ebola passes 12,000 cases  ·  Oil jumps on Hormuz mines")

STATS = [
    ("9", "killed in Gaza overnight strikes", "Reuters"),
    ("12,021", "confirmed Ebola cases in Congo", "Reuters"),
    ("15%", "US tariff proposed on Taiwan", "Taiwan Executive Yuan"),
    ("3.25%", "Bank of Korea rate after rise", "Reuters"),
    ("26-13", "Rams beat Packers", "Reuters"),
    ("$94.71", "Brent crude a barrel", "Reuters"),
]

REGIONS = [
    ("Americas", 7, (90, 60, 140)),
    ("Asia", 6, (185, 28, 28)),
    ("Europe", 6, (30, 58, 95)),
    ("Africa", 5, (14, 110, 80)),
    ("Middle East", 4, (176, 132, 30)),
    ("Global", 2, (90, 90, 90)),
    ("Oceania", 1, (14, 90, 86)),
]

LEADS = [
    {"n": 1, "label": "GAZA", "art": "gaza", "tag": "GAZA STRIP  ·  WAR",
     "headline": "Israeli strikes kill nine in Gaza overnight",
     "deck": ("A strike on Deir Al-Balah kills the Hamas-appointed deputy "
              "education minister and his wife."),
     "source": "REUTERS"},
    {"n": 2, "label": "NORTH KOREA", "art": "korea", "tag": "PYONGYANG  ·  NUCLEAR",
     "headline": "Kim orders wider nuclear deployment",
     "deck": ("Kim calls tactical-nuclear deployment an urgent task after "
              "inspecting nuclear-material plants."),
     "source": "REUTERS"},
    {"n": 3, "label": "EBOLA", "art": "ebola", "tag": "CONGO  ·  HEALTH",
     "headline": "Congo Ebola cases pass 12,000",
     "deck": ("Confirmed cases exceed 12,000 with 5,904 dead, the "
              "second-largest outbreak on record."),
     "source": "REUTERS"},
]

MEDIUM = [
    {"n": 4, "label": "EU BUDGET", "icon": "flag", "color": (30, 58, 95),
     "tag": "BRUSSELS  ·  SUMMIT",
     "headline": "EU leaders clash over €1.58 trillion budget",
     "deck": "Brussels wrestles with the 2028-34 budget and a €45bn Ukraine loan.",
     "source": "REUTERS"},
    {"n": 5, "label": "UK-EU DEAL", "icon": "flag", "color": (185, 28, 28),
     "tag": "LONDON  ·  DIPLOMACY",
     "headline": "UK to put EU deal before parliament",
     "deck": "Cutting Costs bill enacts the post-Brexit deal agreed last week.",
     "source": "AFP"},
    {"n": 6, "label": "BANK OF KOREA", "icon": "bank", "color": (14, 90, 86),
     "tag": "SEOUL  ·  RATES",
     "headline": "Bank of Korea lifts rate to 3.25%",
     "deck": "A 25-point rise resumes tightening as an AI export boom runs hot.",
     "source": "REUTERS"},
    {"n": 7, "label": "ASIA MARKETS", "icon": "chart", "color": (176, 132, 30),
     "tag": "TOKYO  ·  MARKETS",
     "headline": "Asia shares bounce as Nikkei gains 1.6%",
     "deck": "Kospi up 1.9% after Wall Street fought back from deep lows.",
     "source": "REUTERS"},
    {"n": 8, "label": "SPACEX", "icon": "satellite", "color": (30, 58, 95),
     "tag": "UNITED STATES  ·  SPACE",
     "headline": "SpaceX wins nod for 1 million satellites",
     "deck": "US nod clears orbital data centres run by a million satellites.",
     "source": "JAPAN TIMES"},
    {"n": 9, "label": "RAMS", "icon": "football", "color": (14, 90, 86),
     "tag": "INGLEWOOD  ·  NFL",
     "headline": "Rams beat Packers 26-13 on Thanksgiving Eve",
     "deck": "Corum runs for 184 yards on his 26th birthday; fifth straight win.",
     "source": "REUTERS"},
    {"n": 10, "label": "TIMBERWOLVES", "icon": "basketball", "color": (185, 28, 28),
     "tag": "MINNEAPOLIS  ·  NBA CUP",
     "headline": "Timberwolves stay perfect in NBA Cup",
     "deck": "McDaniels scores 32 as Minnesota beats Oklahoma City 113-106.",
     "source": "REUTERS"},
    {"n": 11, "label": "BITCOIN", "icon": "bitcoin", "color": (176, 132, 30),
     "tag": "GLOBAL  ·  CRYPTO",
     "headline": "Bitcoin tops $61,000 in global rebound",
     "deck": "Bitcoin up 2.5%, Ethereum above $1,700, Hang Seng Tech up 4%.",
     "source": "KUCOIN"},
    {"n": 12, "label": "INDONESIA MINE", "icon": "mine", "color": (90, 60, 140),
     "tag": "WEST JAVA  ·  RESCUE",
     "headline": "Search resumes for 13 trapped in Java mine",
     "deck": "Rescuers hunt 13 workers trapped in an illegal West Java gold mine.",
     "source": "REUTERS"},
    {"n": 13, "label": "OIL", "icon": "oil", "color": (40, 40, 40),
     "tag": "HORMUZ  ·  ENERGY",
     "headline": "Oil climbs as mines hit ships in Hormuz",
     "deck": "Brent $94.71 as two tankers hit Iranian mines in the strait.",
     "source": "REUTERS"},
]

BRIEFS = [
    {"n": 14, "text": "US proposes 15% tariff on Taiwan in overcapacity probe", "source": "Taiwan Executive Yuan"},
    {"n": 15, "text": "ANZ dropped from New York Fed's foreign-exchange list", "source": "Reuters"},
    {"n": 16, "text": "US officials split over spying claims after Nvidia chief's return", "source": "Reuters"},
    {"n": 17, "text": "Chinese firms pose growing threat to Japanese firms abroad", "source": "Reuters"},
    {"n": 18, "text": "Spain's boom misses voters' wallets as Sanchez seeks re-election", "source": "Reuters"},
    {"n": 19, "text": "Kenya court says Ebola site breached constitution", "source": "Reuters"},
    {"n": 20, "text": "Tullow to beat output target as Ghana wells outperform", "source": "Reuters"},
    {"n": 21, "text": "Tiger Brands says fiscal 2027 will remain challenging", "source": "Reuters"},
    {"n": 22, "text": "Turkey probes ex-banking chief Kavcioglu", "source": "Reuters"},
    {"n": 23, "text": "German confidence edges up to -30.2 for December", "source": "FXStreet"},
    {"n": 24, "text": "Italy asks Germany to save Henkel plant, 102 jobs", "source": "Reuters"},
    {"n": 25, "text": "Vilmorin in talks to buy French seed peer Lidea", "source": "Reuters"},
    {"n": 26, "text": "Rwanda hikes policy rate 75 points to 9.5%", "source": "Reuters"},
    {"n": 27, "text": "Gulf markets muted as energy strikes weigh", "source": "Reuters"},
    {"n": 28, "text": "DeepL launches Aure v2 voice translator, halving delay", "source": "PR Newswire"},
    {"n": 29, "text": "Thanksgiving storm lashes East Coast, 80m under alerts", "source": "CBS News"},
    {"n": 30, "text": "Day of Mourning marked in Plymouth for 57th year", "source": "Al Jazeera"},
    {"n": 31, "text": "Thanksgiving travel peaks amid storms across the US", "source": "AP"},
]

DATECHECK = ("Left out as not from today: the Macy's parade postponement, the Houthi "
             "strikes on Saudi ports, the Cairo tanker fire, the tariff plan, the "
             "Shenzhou-24 launch and Wednesday's Champions League results, all first "
             "reported earlier. Every story here happened, or was first reported, "
             "on Thursday 26 November 2026.")

FOOTER = "Sources named beside each story  ·  Every story here happened, or was first reported, on Thursday 26 November 2026."


def main():
    img = render(DATE_LINE, SUBHEAD, STATS, REGIONS, LEADS, MEDIUM, BRIEFS,
                 DATECHECK, FOOTER)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else "out"
    os.makedirs(out_dir, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    img.save(os.path.join(here, "entry.png"))
    img.save(os.path.join(out_dir, "entry.png"))
    print(f"wrote {os.path.join(out_dir, 'entry.png')} ({img.size[0]}x{img.size[1]})")


if __name__ == "__main__":
    main()
