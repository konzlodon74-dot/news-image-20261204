#!/usr/bin/env python3
"""THE WORLD IN ONE DAY — Friday 4 December 2026. 32 dated stories, 1024x1024."""
from PIL import Image, ImageDraw, ImageFont
import textwrap

W = H = 1024
BG = (245, 240, 230); INK = (20, 20, 20); RED = (180, 30, 30); NAVY = (25, 45, 90)
GREY = (105, 100, 92); BAND = (232, 222, 200); CARD = (255, 253, 248)
F = "/usr/share/fonts/truetype/dejavu/"
def font(name, size): return ImageFont.truetype(F + name, size)
S = "DejaVuSans.ttf"; B = "DejaVuSans-Bold.ttf"; SER = "DejaVuSerif-Bold.ttf"

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

def txt(x, y, s, fnt, fill=INK, anchor="la"):
    d.text((x, y), s, font=fnt, fill=fill, anchor=anchor)

def wrap(s, width): return textwrap.wrap(s, width=width)

# ---------- masthead ----------
txt(W//2, 6, "THE WORLD IN ONE DAY", font(SER, 40), INK, "ma")
d.line([300, 50, 724, 50], fill=RED, width=2)
txt(W//2, 52, "Friday 4 December 2026", font(S, 17), GREY, "ma")
d.rectangle([0, 76, W, 99], fill=NAVY)
txt(W//2, 79, "32 DATED STORIES  ·  7 REGIONS  ·  10 FIELDS  ·  EVERY ONE REPORTED THIS FRIDAY",
    font(B, 13), (255, 255, 255), "ma")

# ---------- UTC timeline ----------
d.rectangle([10, 105, W-10, 138], fill=BAND, outline=INK, width=1)
txt(18, 108, "FRIDAY IN UTC", font(B, 10), NAVY)
tl = [("00:00", "Sarov blast"), ("04:30", "Papua toll"), ("09:00", "EU EUR1.79B"),
      ("12:00", "Burnham fake"), ("15:00", "Kim in Beijing"), ("18:00", "Gaza force"),
      ("21:00", "Gonzalez home")]
for i, (t, label) in enumerate(tl):
    x = 130 + i * 128
    d.ellipse([x-4, 121, x+4, 129], fill=RED)
    txt(x, 108, t, font(B, 10), INK, "ma")
    txt(x, 130, label, font(S, 9), GREY, "ma")

# ---------- day in numbers ----------
nums = [("5", "Sarov dead"), ("62", "Papua dead"), ("11,111", "displaced"),
        ("EUR1.79B", "for Ukraine"), ("55.7", "US sentiment"), ("39C", "Sydney heat")]
for i, (n, lab) in enumerate(nums):
    x = 10 + i * 168
    d.rectangle([x, 144, x+160, 190], fill=CARD, outline=INK, width=1)
    txt(x+80, 148, n, font(B, 24), RED, "ma")
    txt(x+80, 176, lab, font(S, 10), GREY, "ma")

# ---------- cards ----------
cards = [
 ("SAROV · DISASTER", "OFFICIAL", "5 dead", "Blast at Russia nuclear research centre kills 5",
  "Fire during powder-charge test at Sarov Federal Nuclear Center; officials say radiation normal, no public threat.", "Reuters / BBC"),
 ("WAMENA · UNREST", "OFFICIAL", "62", "Papua unrest death toll rises to 62",
  "Police: 62 dead (39 in Wamena), 69 injured, 11,111 displaced after dormitory arson and false reports.", "AP"),
 ("GAZA · WAR", "CONFIRMED", "30-60d", "Gaza stabilisation force could enter in 30-60 days",
  "Board of Peace chief Mladenov: first troops within 30-60 days, starting in Rafah; Palestinian police to train in Egypt.", "AP"),
 ("RIYADH · WAR", "CONFIRMED", "4 killed", "Houthis strike Saudi base, Syria navy chief killed",
  "Strike on Saudi military base killed Syria navy commander and 3 officers; Houthis claim attacks on 2 southern camps.", "AP"),
 ("LONDON · POLITICS", "CONFIRMED", "Fake", "UK and France denounce Kremlin transcript as fake",
  "Purported Burnham-Macron call on Ukraine pullout and Kaliningrad blockade denounced by London and Paris.", "POLITICO"),
 ("BRUSSELS · WAR", "REPORTED", "EUR1.79B", "EU releases EUR1.79B for Ukraine defence",
  "Additional funding for air defence and priority needs as winter attacks on infrastructure intensify.", "Open Chronicle"),
 ("WASHINGTON · TECH", "CONFIRMED", "3 hrs", "Nvidia chief grilled by US Senate",
  "Jensen Huang faced 3+ hours on AI chips reaching China; Nvidia stock fell 0.8% overnight.", "Reuters"),
 ("BEIJING · DIPLOMACY", "CONFIRMED", "Dec 1-3", "Kim Jong Un makes first state visit to China",
  "Armoured-train trip Dec 1-3 marks new phase in Pyongyang-Beijing ties amid speculation of Trump talks.", "Reuters"),
 ("WASHINGTON · ECONOMY", "OFFICIAL", "55.7", "US consumer sentiment jumps to 55.7",
  "Michigan index up from 51.5 in November vs 53.0 forecast; inflation expectations eased to 3.5%.", "Reuters"),
 ("MUMBAI · ECONOMY", "CONFIRMED", "66%", "Swara Baby $86M IPO only 66% subscribed",
  "8bn-rupee IPO drew bids for 35.44M of 53.38M shares on final day; listing set for Dec 9.", "Reuters"),
 ("SYDNEY · CLIMATE", "CONFIRMED", "39C", "Sydney bakes at 39C in first summer heatwave",
  "Total fire bans across Greater Sydney as severe El Nino feared; hottest start to summer.", "The Brief"),
 ("CARACAS · POLITICS", "CONFIRMED", "2 yrs", "Gonzalez returns to Venezuela from exile",
  "Edmundo Gonzalez, widely recognised election winner, returns after about 2 years in Spain.", "AP"),
 ("WASHINGTON · ECONOMY", "REPORTED", "-6,000", "US lost 6,000 jobs in November",
  "Labour market shows weakness as investors weigh AI spending and Fed path; rate decision due next week.", "Open Chronicle"),
]
TAGC = {"OFFICIAL": RED, "CONFIRMED": NAVY, "REPORTED": (150, 100, 10)}
ACCENT = [(180,30,30),(200,90,20),(25,45,90),(25,45,90),(90,40,120),(25,45,90),
          (20,120,70),(150,30,60),(20,120,70),(20,120,70),(220,110,10),(90,40,120),(20,120,70)]

def card(x, y, w, h, i, c, lead=False):
    loc, tag, big, head, summ, src = c
    d.rectangle([x, y, x+w, y+h], fill=CARD, outline=INK, width=1)
    d.rectangle([x, y, x+w, y+16], fill=ACCENT[i])
    txt(x+5, y+3, f"{i+1}. {loc}", font(B, 9 if lead else 8), (255,255,255))
    tw = d.textlength(tag, font=font(B, 8))
    d.rectangle([x+w-tw-10, y+3, x+w-4, y+13], fill=TAGC[tag])
    txt(x+w-7, y+3, tag, font(B, 8), (255,255,255), "ra")
    txt(x+6, y+20, big, font(B, 26 if lead else 19), ACCENT[i])
    yy = y + (50 if lead else 44)
    for line in wrap(head, 34 if lead else 30)[:2]:
        txt(x+6, yy, line, font(B, 11 if lead else 9)); yy += 13 if lead else 11
    for line in wrap(summ, 44 if lead else 36)[:3]:
        txt(x+6, yy, line, font(S, 8.5 if lead else 7.5), (60,58,52)); yy += 10
    txt(x+6, y+h-13, src, font(S, 8), GREY)

# 3 leads
for i in range(3):
    card(10 + i*338, 196, 330, 118, i, cards[i], lead=True)
# 10 features, 2 rows of 5
for k in range(10):
    card(10 + (k % 5)*203, 320 + (k//5)*108, 196, 102, 3+k, cards[3+k])

# ---------- map ----------
my = 542
d.rectangle([10, my, W-10, my+150], fill=(215, 228, 238), outline=INK, width=1)
txt(18, my+5, "WHERE IT HAPPENED", font(B, 12), NAVY)
# crude continents (x,y,w,h ellipses)
for (cx, cy, cw, ch) in [(140,60,150,55),(185,105,55,45),(480,55,120,35),(520,95,80,60),
                          (700,60,190,55),(800,110,90,30),(890,118,55,28)]:
    d.ellipse([cx-cw//2, my+cy-ch//2, cx+cw//2, my+cy+ch//2], fill=(170, 195, 160))
pins = [(640,55),(830,112),(560,78),(575,86),(470,52),(500,50),(160,62),(760,62),
        (160,62),(700,92),(900,125),(215,92),(160,62)]
for i, (px, py) in enumerate(pins):
    ox = (i % 3) * 9 - 9
    d.ellipse([px+ox-8, my+py-8, px+ox+8, my+py+8], fill=RED, outline=(255,255,255), width=1)
    txt(px+ox, my+py-5, str(i+1), font(B, 8), (255,255,255), "ma")

# ---------- also on friday ----------
ay = 700
txt(14, ay, "ALSO ON FRIDAY", font(B, 13), NAVY)
briefs = [
 "Bessent: Iran salaries cut 30%, Tehran blackouts 2h/day (The Hill)",
 "Handala hackers stole US inmate data, sent jail bomb threats (Reuters)",
 "Rubio tells NATO Russia not serious on Ukraine peace (WSJ)",
 "3 UK men charged over Sheffield Forgemasters entry bid (AP)",
 "Russia expands 5 military sites on NATO NE flank (Reuters)",
 "Poland warns NATO lacks air defence after 3 missiles (Reuters)",
 "TikTok removes Senegal boat-crossing content (Reuters)",
 "Salvadoran troops retake Haiti Carrefour power site (Reuters)",
 "Carney unveils Canada clean-energy incentive plan (WSJ)",
 "IMO shipping carbon price talks end in deadlock (Reuters)",
 "Democrats gain 260th House seat in Minnesota (AP)",
 "Jeffries and Trump hold first post-midterm call (POLITICO)",
 "MAGA Inc spent $471M in midterms, $3.5M left (NYT)",
 "Bonta refuses to defend California death penalty (NYT)",
 "Judge blocks Washington trans sports ban (NYT)",
 "Nevada pays $1.26M in offender residency settlement (AP)",
 "Gates warns of weekly major cyberattacks ahead (Axios)",
 "Bavuma returns to lead South Africa vs England (Reuters)",
 "Gambia votes tomorrow: 1,146,474 voters, marble ballot (SSBC)",
]
for i, b in enumerate(briefs):
    col = 0 if i < 10 else 1
    row = i if i < 10 else i - 10
    x = 14 + col * 505; y = ay + 20 + row * 16
    txt(x, y, f"{14+i}.", font(B, 9), RED)
    txt(x+26, y, b, font(S, 9.5))

# ---------- footer / date check ----------
fy = 892
d.rectangle([0, fy, W, H], fill=(30, 30, 34))
txt(14, fy+6, "DATE CHECK — reported elsewhere, NOT counted in the 32:", font(B, 10), (255, 210, 90))
txt(14, fy+21, "Trump permitting law signed Dec 3  ·  Zelenskyy interceptor plea Dec 3  ·  Buffett death (Tuesday)  ·  Hasan execution set Saturday Dec 5",
    font(S, 9), (235, 235, 235))
txt(14, fy+38, "TAGS:  OFFICIAL = government/police statement  ·  CONFIRMED = multiple outlets  ·  REPORTED = single-source report",
    font(S, 9), (200, 200, 200))
txt(14, fy+53, "SOURCES: AP · Reuters · BBC · POLITICO · WSJ · NYT · Axios · The Hill · Open Chronicle · The Brief · SSBC",
    font(S, 9), (200, 200, 200))
txt(14, fy+68, "All 32 stories above happened or were reported on Friday 4 December 2026.",
    font(B, 10), (255, 255, 255))
txt(14, fy+85, "make.fun  ·  news-image-20261204", font(S, 9), (160, 160, 160))

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
