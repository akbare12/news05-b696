from PIL import Image, ImageDraw, ImageFont
import textwrap, math, random
W=H=1024
img=Image.new('RGB',(W,H),(244,236,216)); d=ImageDraw.Draw(img)
FD='/usr/share/fonts/truetype/dejavu/'
def F(n,s): return ImageFont.truetype(FD+n,s)
serB=lambda s:F('DejaVuSerif-Bold.ttf',s); sansB=lambda s:F('DejaVuSans-Bold.ttf',s); sans=lambda s:F('DejaVuSans.ttf',s)
INK=(24,28,34); PAPER=(250,246,232); RED=(178,34,34); TEAL=(13,54,62); GOLD=(216,164,65); BLUE=(35,82,124)
def rect(x,y,w,h,c,outline=None,width=1): d.rectangle([x,y,x+w,y+h],fill=c,outline=outline,width=width)
def txt(x,y,s,f,c=INK,anchor=None): d.text((x,y),s,font=f,fill=c,anchor=anchor)
def wrap(x,y,s,f,w,c=INK,lh=None,maxl=4):
    lh=lh or int(f.size*1.18); lines=[]
    for para in s.split('\n'):
        cur=''
        for word in para.split():
            t=(cur+' '+word).strip()
            if d.textlength(t,font=f)<=w: cur=t
            else: lines.append(cur); cur=word
        if cur: lines.append(cur)
    for i,l in enumerate(lines[:maxl]): txt(x,y+i*lh,l,f,c)
    return y+min(len(lines),maxl)*lh
def pill(x,y,s,c):
    w=d.textlength(s,font=sansB(10))+14; d.rounded_rectangle([x,y,x+w,y+18],8,fill=c); txt(x+w/2,y+9,s,sansB(10),(255,255,255),'mm'); return x+w+6
def num(x,y,n,c=RED):
    d.ellipse([x,y,x+30,y+30],fill=c); txt(x+15,y+15,str(n),sansB(15),(255,255,255),'mm')
# masthead: deep teal, date right
rect(0,0,W,96,TEAL); rect(0,96,W,6,GOLD)
txt(22,14,'THE WORLD, TODAY',serB(38),(250,246,232))
txt(24,60,'One day  •  every lead numbered  •  sources on the page',sans(14),(190,215,210))
txt(1002,16,'Saturday',serB(30),GOLD,'ra'); txt(1002,50,'5 December 2026',serB(26),(255,255,255),'ra')
# ticker
rect(0,102,W,28,RED); txt(512,116,'KYIV BARRAGE  •  GAMBIA VOTES  •  FORT HOOD 1PM CST  •  HORMUZ CLAIMS DISPUTED  •  BITCOIN BELOW $50K',sansB(14),(255,255,255),'mm')
# KPI strip shuffled order
kpis=[('123','drones over\nKyiv/Kaniv'),('1.15M','Gambia\nvoters'),('1961','last US military\nexecution'),('26','dead, Fujian\ntunnel fire'),('3rd','night over\nRiyadh'),('5 + ~30','Reko Diq dead\n+ hostages'),('4','killed Kyiv/\nKaniv')]
rect(0,130,W,58,(232,218,182))
for i,(v,l) in enumerate(kpis):
    x=14+i*146; txt(x,136,v,serB(20),RED if i%2 else TEAL); wrap(x+d.textlength(v,font=serB(20))+6,136,l,sansB(9),70,INK,11,2)
    if i: d.line([x-8,138,x-8,180],fill=(180,160,115),width=2)
# scenes
def scene(x,y,w,h,kind,seed):
    random.seed(seed)
    skies=[(28,42,74),(240,190,110),(90,140,180),(60,60,70),(200,120,70),(120,170,150)]
    rect(x,y,w,h,skies[seed%len(skies)])
    d.ellipse([x+w-52,y+10,x+w-18,y+44],fill=(250,220,140))
    for i in range(7):
        bw=w//8; bh=25+((seed*17+i*29)%max(30,h//2)); bx=x+6+i*(bw+3)
        rect(bx,y+h-bh,bw,bh,(22,28,40) if i%2 else (48,56,72))
        for wy in range(y+h-bh+8,y+h-8,14):
            if (i+wy+seed)%3: rect(bx+5,wy,6,7,(250,215,120))
    if kind=='fire':
        for i in range(9):
            fx=x+15+i*(w-30)//9; d.polygon([(fx,y+h-6),(fx+12,y+h-6),(fx+6,y+h-38-((i*13)%28))],fill=(240,110,30) if i%2 else (250,190,50))
    elif kind=='ballot':
        rect(x+w//2-42,y+h-58,84,50,(245,240,220)); d.rectangle([x+w//2-42,y+h-58,x+w//2+42,y+h-8],outline=INK,width=3)
        d.line([x+w//2-30,y+h-58,x+w//2+30,y+h-58],fill=INK,width=5)
        for i,c in enumerate([RED,GOLD,BLUE,TEAL]): d.ellipse([x+18+i*22,y+h-28,x+34+i*22,y+h-12],fill=c)
    elif kind=='jet':
        d.polygon([(x+18,y+h//2+18),(x+w-24,y+22),(x+w-52,y+h//2+6),(x+w-30,y+h-24),(x+w//2,y+h//2+16)],fill=(225,230,235))
        d.line([x+18,y+h//2+24,x+70,y+h-14],fill=(255,255,255),width=4)
    elif kind=='ship':
        d.polygon([(x+20,y+h-34),(x+w-20,y+h-34),(x+w-48,y+h-10),(x+48,y+h-10)],fill=(35,45,60))
        rect(x+w//2-34,y+h-66,68,32,(230,230,225)); rect(x+w//2+18,y+h-86,12,24,RED)
        for i in range(5): d.arc([x+12+i*36,y+h-22,x+48+i*36,y+h+2],0,180,fill=(180,220,235),width=3)
    elif kind=='mine':
        d.polygon([(x+8,y+h),(x+w//2,y+14),(x+w-8,y+h)],fill=(105,82,60))
        d.polygon([(x+w//2-24,y+h),(x+w//2,y+h-52),(x+w//2+24,y+h)],fill=(25,20,16))
    elif kind=='power':
        for i in range(3):
            px=x+34+i*(w-68)//2; d.line([px,y+16,px,y+h-8],fill=(20,24,30),width=5); d.line([px-24,y+30,px+24,y+30],fill=(20,24,30),width=4)
        d.polygon([(x+w//2+8,y+34),(x+w//2-14,y+h//2),(x+w//2+2,y+h//2),(x+w//2-10,y+h-16),(x+w//2+24,y+h//2-8),(x+w//2+6,y+h//2-8)],fill=(255,215,60))
    elif kind=='coin':
        d.ellipse([x+w//2-38,y+12,x+w//2+38,y+88],fill=(245,185,55),outline=(160,105,20),width=4)
        txt(x+w//2,y+50,'B',serB(46),(120,75,10),'mm')
    elif kind=='gavel':
        d.line([x+30,y+h-18,x+w-42,y+30],fill=(120,78,40),width=13)
        rect(x+w-78,y+12,58,30,(150,95,45)); rect(x+18,y+h-26,86,12,(90,58,30))
    elif kind=='map-pin':
        d.ellipse([x+w//2-24,y+14,x+w//2+24,y+62],fill=RED); d.polygon([(x+w//2-16,y+52),(x+w//2+16,y+52),(x+w//2,y+h-12)],fill=RED)
        d.ellipse([x+w//2-9,y+29,x+w//2+9,y+47],fill=(255,255,255))
    else:
        for i in range(6): d.line([x+14+i*8,y+h-10,x+w//2,y+18],fill=(255,235,180),width=2)
heroes=[
 (5,'EUROPE · WAR','123 drones, 25 cruise\nmissiles over Kyiv','Russian barrage hits Kyiv + Kaniv overnight; 4 killed. Kaniv dam hit: CLAIM, traffic closed.','CONFIRMED',RED,'fire',5),
 (1,'AFRICA · ELECTION','Gambia votes: Barrow\nseeks a 3rd term','1.15M voters, 7 candidates, marbles as ballots in a closely watched poll.','CONFIRMED',TEAL,'ballot',1),
 (3,'AMERICAS · JUSTICE','Fort Hood: firing squad\nset for 1pm CST','Hasan execution scheduled; first US military execution since 1961. 2009 attack killed 13.','SCHEDULED',BLUE,'gavel',3),
]
for i,(n,kick,head,body,status,col,kind,seed) in enumerate(heroes):
    x=14+i*336; y=196; w=324; h=238
    rect(x,y,w,h,PAPER,(190,175,145),2); scene(x+8,y+8,w-16,104,kind,seed)
    num(x+12,y+118,n,col); txt(x+50,y+122,kick,sansB(11),col); pill(x+w-108,y+118,status,col)
    wrap(x+12,y+152,head,serB(21),w-24,INK,24,2)
    wrap(x+12,y+200,body,sans(12),w-24,(55,58,64),15,2)
cards=[
 (6,'ASIA · DISASTER','Fujian tunnel fire kills 26','Truck fire in tunnel; toll confirmed.','CONFIRMED','fire'),
 (7,'ASIA · ATTACK','Reko Diq mine attack','5 killed; ~24–30 hostages incl. foreigners.','REPORTED','mine'),
 (4,'MIDEAST · HORMUZ','US F-16 down off Oman','Pilot ejected, rescued by drone boat. Cause disputed.','CLAIM','jet'),
 (2,'MIDEAST · GULF','Missile downed over Riyadh','Houthi missile, 3rd night; Farasan pier hit.','REPORTED','city'),
 (9,'EUROPE · ENERGY','Ukraine power cuts all day','Grid strikes force nationwide outages.','CONFIRMED','power'),
 (10,'MIDEAST · DIPLOMACY','Doha Forum opens','Iran/US stalemate; Araghchi in focus.','REPORTED','map-pin'),
 (11,'MIDEAST · SHIPPING','Tankers hit off Fujairah','Fires reported near Hormuz / UAE coast.','REPORTED','ship'),
 (12,'EUROPE · RUSSIA','Sarov explosion: 5 dead','Radiation reported normal. Dated 4–5 Dec.','REPORTED','fire'),
 (8,'MARKETS · CRYPTO','Bitcoin below $50k','~$41–45k intraday range; quantum/AI fears.','REPORTED','coin'),
 (14,'AMERICAS · WHITE HOUSE','Waltz named press secretary','White House role reported Saturday.','REPORTED','city'),
]
for i,(n,kick,head,body,status,kind) in enumerate(cards):
    x=14+(i%5)*202; y=442+(i//5)*158; w=194; h=150
    rect(x,y,w,h,PAPER,(190,175,145),2); scene(x+6,y+6,w-12,58,kind,n*3+2)
    d.ellipse([x+8,y+68,x+32,y+92],fill=RED if i%3==0 else TEAL); txt(x+20,y+80,str(n),sansB(12),(255,255,255),'mm')
    txt(x+36,y+70,kick,sansB(8.5) if False else sansB(9),TEAL)
    wrap(x+8,y+93,head,sansB(13),w-16,INK,15,2)
    wrap(x+8,y+124,body,sans(10),w-16,(60,62,68),11,2)
# bottom: map left, ALSO centre+right (dark)
rect(14,766,318,196,(214,228,222),(150,170,160),2)
txt(26,774,'WHERE IT HAPPENED',sansB(13),TEAL)
# stylised continents
cont=[[(30,830),(95,812),(130,838),(105,880),(70,918),(48,878)],[(118,884),(150,884),(142,940),(122,928)],[(168,820),(215,812),(228,852),(205,905),(178,880)],[(220,812),(305,806),(318,842),(268,862),(232,845)],[(272,884),(312,878),(318,908),(284,916)]]
for poly in cont: d.polygon(poly,fill=(150,180,150),outline=(90,125,100))
pins=[(178,862,'1'),(228,850,'2'),(70,838,'3'),(242,856,'4'),(205,826,'5'),(300,850,'6'),(264,856,'7'),(248,864,'11')]
for px,py,s in pins:
    d.ellipse([px-10,py-10,px+10,py+10],fill=RED,outline=(255,255,255),width=2); txt(px,py,s,sansB(9),(255,255,255),'mm')
txt(26,944,'Pins match story numbers above.',sans(10),(70,80,75))
also=[
 (15,'Kaniv dam hit, traffic closed','CLAIM'),(16,'Gambia: marbles as ballots','CONFIRMED'),
 (17,'Gambia: 7 candidates on ballot','CONFIRMED'),(18,'Reko Diq: 950+ secured','REPORTED'),
 (19,'Hostages include foreigners','REPORTED'),(20,'Araghchi at Doha Forum','REPORTED'),
 (21,'Bitcoin: quantum/AI fears cited','REPORTED'),(22,'Hezbollah: Qassem protest push','REPORTED'),
 (23,'Artex hackers claim; China denies','CLAIM'),(24,'Farasan pier: limited damage','REPORTED'),
 (25,'Hormuz cause: rival claims','CLAIM'),(26,'Pilot rescued by drone boat','REPORTED'),
 (27,'Sarov radiation reported normal','REPORTED'),(28,'Kyiv: 25 cruise missiles','CONFIRMED'),
 (29,'2009 Fort Hood attack killed 13','CONFIRMED'),(30,'Tankers near Hormuz on fire','REPORTED'),
 (31,'Ukraine grid strikes widen cuts','CONFIRMED'),
]
rect(340,766,392,196,(28,32,42))
txt(354,774,'ALSO TODAY — numbered, sourced',sansB(13),GOLD)
for i,(n,s,st) in enumerate(also[:9]):
    y=798+i*18; txt(354,y,f'{n}.',sansB(11),GOLD); txt(382,y,s,sans(11),(240,238,228)); txt(720,y,st,sansB(8),(170,200,195),'ra')
rect(740,766,270,196,(250,246,232),(190,175,145),2)
txt(752,774,'ALSO + DATE CHECK',sansB(13),RED)
for i,(n,s,st) in enumerate(also[9:]):
    y=798+i*16; txt(752,y,f'{n}. {s}',sans(10),INK)
wrap(752,930,'DATE CHECK: 13. Bolton 6 months; US jobs −6,000; Tunisia 23 dead = 4 Dec finals, left out of leads. Hormuz + Kaniv = CLAIM.',sansB(10),246,RED,12,3)
rect(0,970,W,54,TEAL)
txt(22,982,'Sources: wire + aggregator consensus, cross-checked. Labels: CONFIRMED / REPORTED / CLAIM / SCHEDULED.',sansB(12),(240,238,228))
txt(22,1002,'31 stories · 13 pictured · Saturday 5 December 2026 · Numbers match map pins and cards.',sans(11),(190,215,210))
img.save('entry.png')
print('saved entry.png',img.size)
