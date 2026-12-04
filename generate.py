#!/usr/bin/env python3
from PIL import Image, ImageDraw, ImageFont
W=H=1024
img=Image.new("RGB",(W,H),(10,18,36)); d=ImageDraw.Draw(img)
FD="/usr/share/fonts/truetype/dejavu/"
def F(n,s):
    try: return ImageFont.truetype(FD+n,s)
    except: return ImageFont.load_default()
B="DejaVuSans-Bold.ttf"; R="DejaVuSans.ttf"
def t(x,y,s,f,c=(255,255,255),a="la"):
    if isinstance(c,str): a=c; c=(255,255,255)
    d.text((x,y),s,font=f,fill=c,anchor=a)
def wrap(s,f,mw):
    ws=s.split(); ls=[]; cur=""
    for w in ws:
        x=(cur+" "+w).strip()
        if d.textlength(x,font=f)<=mw: cur=x
        else: ls.append(cur); cur=w
    if cur: ls.append(cur)
    return ls
# masthead
d.rectangle([0,0,W,118],fill=(18,34,68))
t(W//2,8,"THE WORLD IN ONE DAY",F(B,40),(255,210,80),"ma")
t(W//2,52,"Friday 4 December 2026",F(B,30),"ma")
t(W//2,88,"24 DATED STORIES  ·  6 REGIONS  ·  8 FIELDS  ·  EVERY ONE REPORTED THIS FRIDAY",F(B,13),(170,200,255),"ma")
# timeline strip
d.rectangle([0,118,W,160],fill=(26,48,92))
t(10,124,"UTC:",F(B,13),(255,210,80))
tl=[("00:00","Geneva\nEl Nino"),("04:30","Kathmandu\n5,366"),("09:00","New Delhi\nquota"),("12:01","Corum\nM5.5"),("15:00","Washington\nNvidia"),("18:00","Jerusalem\ncoalition"),("21:00","Washington\nshutdown")]
for i,(tm,lb) in enumerate(tl):
    x=110+i*128
    d.ellipse([x,124,x+12,136],fill=(255,210,80)); t(x+16,122,tm,F(B,12))
    for j,l in enumerate(lb.split("\n")): t(x,138+j*11,l,F(R,10),(200,220,255))
# numbers strip
d.rectangle([0,160,W,206],fill=(255,210,80))
nums=[("+3.6C","Pacific vs\nnormal"),("5,366","Nepal flood\ndeath toll"),("33%","women's seats\nin India"),("$2.8B","UN Horn of\nAfrica appeal"),("181,000","US jobless\nclaims"),("M5.5","Turkey\nquake")]
for i,(n,l) in enumerate(nums):
    x=16+i*168
    t(x,164,n,F(B,24),(10,18,36))
    for j,s in enumerate(l.split("\n")): t(x,192+j*10,s,F(R,10),(10,18,36))
# cards: num, loc-field, tag, bignum, headline, summary, source, color
cards=[
(1,"GENEVA - CLIMATE","OFFICIAL","+3.6C","Strongest El Nino ever recorded","WMO: Pacific 3.6C above normal Dec-Feb; near-100% through Mar 2027. Peak Dec-Jan.","WMO / UN",(230,90,40)),
(2,"NEW DELHI - POLITICS","OFFICIAL","33%","India reserves a third of seats for women","Parliament passed 132nd Amendment 177-65; Lok Sabha to grow 550 to 850 seats.","Hindu BusinessLine",(60,160,90)),
(3,"KATHMANDU - DISASTER","OFFICIAL","5,366","Nepal declares 3,915 missing dead","August Bhotekoshi flood toll rises to 5,366; 623 foreigners from 19 countries.","AFP / CNN",(70,120,220)),
(4,"WASHINGTON - TECH","CONFIRMED","3 hrs","Nvidia chief grilled by US Senate","Jensen Huang faced 3+ hours on AI chips reaching China; stock fell 0.8%.","Reuters / USA Today",(150,90,200)),
(5,"CORUM - DISASTER","OFFICIAL","M5.5","Quake shakes central Turkey","M5.5 at 12:01 UTC, 12 km deep; felt in Ankara. No deaths reported.","Reuters / AFAD",(220,170,40)),
(6,"JERUSALEM - POLITICS","REPORTED","Dec 6","Eisenkot revives bid to oust Netanyahu","Allied MPs break with Bennett to back Eisenkot; deadline to form govt Dec 6.","Reuters",(90,180,180)),
(7,"WASHINGTON - POLITICS","REPORTED","Dec 11","Senators see path to avert shutdown","Bipartisan optimism on funding deal; agency money expires Dec 11.","Reuters",(200,110,110)),
(8,"NEW YORK - AID","REPORTED","$2.8B","UN seeks $2.8B for Horn of Africa hunger","Guterres appeals for aid as famine and malnutrition risk grows.","UN via Jagran",(240,140,60)),
(9,"DHAKA - ECONOMY","REPORTED","$350M","ADB approves Bangladesh education package","$350M for modern, inclusive, quality education for students.","ADB via Jagran",(80,170,120)),
(10,"GENEVA - SPORT","CONFIRMED","Game 7","Gukesh draws World Chess Game 7","Defending champion Gukesh drew Sindarov in Geneva title match.","Jagran Josh",(180,180,90)),
(11,"WASHINGTON - ECONOMY","OFFICIAL","181k","US jobless claims fall to 181,000","Initial claims down 10,000; continuing claims rose to 1.73 million.","US Labor Dept",(100,150,230)),
(12,"CUPERTINO - TECH","CONFIRMED","17","Apple names 2026 App Store winners","17 apps and games honoured, chosen from 45 finalists by editors.","Apple via NewKerala",(160,160,170)),
(13,"BEIRUT - HEALTH","CONFIRMED","11 tonnes","India gifts 11 tonnes of medicines to Lebanon","Envoy handed consignment to Lebanon's health minister.","NewKerala",(90,200,150)),
]
tagc={"OFFICIAL":(220,60,60),"CONFIRMED":(40,160,90),"REPORTED":(230,160,40)}
# lead row 3 + feature grid 5x2
def card(x,y,w,h,c,lead=False):
    n,lf,tag,bn,hl,sm,src,col=c
    d.rounded_rectangle([x,y,x+w,y+h],8,fill=(255,255,255))
    d.rectangle([x,y,x+w,y+26],fill=col)
    t(x+8,y+4,f"#{n}  {lf}",F(B,11 if lead else 10),(255,255,255))
    tw=d.textlength(tag,font=F(B,10))+12
    d.rounded_rectangle([x+w-tw-6,y+4,x+w-6,y+22],6,fill=tagc[tag]); t(x+w-tw,y+6,tag,F(B,10),(255,255,255))
    # simple illustration: colored circle + bars
    d.ellipse([x+8,y+32,x+52,y+76],fill=col)
    for i in range(3): d.rectangle([x+14+i*12,y+62-i*8,x+22+i*12,y+72],fill=(255,255,255))
    t(x+60,y+32,bn,F(B,26 if lead else 22),col)
    yy=y+80
    for l in wrap(hl,F(B,13 if lead else 12),w-16)[:2]: t(x+8,yy,l,F(B,13 if lead else 12),(15,25,50)); yy+=16
    for l in wrap(sm,F(R,10),w-16)[:2]: t(x+8,yy,l,F(R,10),(60,70,90)); yy+=12
    t(x+8,y+h-15,src,F(B,9),(120,130,150))
y0=214
for i in range(3): card(10+i*338,y0,328,150,cards[i],True)
y1=y0+158
for i in range(10):
    cx=10+(i%5)*202; cy=y1+(i//5)*150
    card(cx,cy,192,142,cards[3+i])
# map + briefs
my=y1+308
d.rectangle([10,my,640,my+150],fill=(30,70,130))
t(20,my+6,"WHERE IT HAPPENED",F(B,14),(255,210,80))
# simplified continents as blobs
blobs=[(60,40,170,80),(120,90,180,140),(290,35,380,75),(300,80,370,135),(400,35,560,80),(460,90,540,130)]
for (a,b,c2,e) in blobs: d.rounded_rectangle([10+a,my+b,10+c2,my+e],14,fill=(90,170,110))
pins=[(315,50),(475,65),(470,58),(140,50),(335,55),(340,70),(145,62),(350,105),(485,72),(318,62),(135,68),(90,55),(338,78)]
for i,(px,py) in enumerate(pins):
    d.ellipse([10+px-9,my+py-9,10+px+9,my+py+9],fill=(255,60,60),outline=(255,255,255))
    t(10+px,my+py-6,str(i+1),F(B,10),(255,255,255),"ma")
d.rectangle([650,my,1014,my+150],fill=(255,255,255))
t(660,my+6,"ALSO ON FRIDAY",F(B,14),(15,25,50))
briefs=["14. Kathmandu Valley Vision 2040 launched (Nepal)","15. CAT 2026 answer key out - IIM Indore","16. SEBI tightens exchange disaster rules","17. Quad condemns terror at Canberra meet","18. SpiceJet flies zero flights, cap 20/day","19. House passes energy bill 249-176 (US)","20. FIFPRO: football 'breaking' players","21. Gagan Narang next IOA president","22. Dune 3 vs Avengers clash set Dec 18","23. Jaishankar meets Anthropic's Cuellar","24. Tributes pour in for Michael Caine, 93"]
for i,b in enumerate(briefs): t(660,my+28+i*11,b,F(R,10),(30,40,60))
# footer
fy=my+158
d.rectangle([0,fy,W,H],fill=(18,34,68))
t(10,fy+6,"DATE CHECK - EXCLUDED (other days): Alaska M7.4 quake (30 Nov) · Mexico M6.8 quake (30 Nov) · Haaland 100th Etihad goal (2 Dec) · Kim-Xi Beijing talks (2 Dec)",F(B,10),(255,210,80))
t(10,fy+24,"KEY: OFFICIAL = authority statement · CONFIRMED = multiple outlets · REPORTED = single-source report     SOURCES: WMO, Reuters, AFP, CNN, Hindu BusinessLine, USA Today, Jagran Josh, NewKerala, ManCity.com",F(R,9),(200,220,255))
t(10,fy+40,"All 24 stories happened or were first reported on Friday 4 December 2026 (any time zone). No story from another day is counted above.",F(R,9),(200,220,255))
img.save("entry.png",optimize=True)
print("saved",img.size)
