import json, sys
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1350
BG=(11,15,26); GOLD=(245,166,35); WHITE=(240,242,247); GREY=(150,158,175); GREEN=(46,204,113); RED=(231,76,60); PANEL=(20,27,43)
B="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; R="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
f=lambda p,s:ImageFont.truetype(p,s)
img=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(img)
for x in range(0,W,60): d.line([(x,0),(x,H)],fill=(16,22,36))
for y in range(0,H,60): d.line([(0,y),(W,y)],fill=(16,22,36))
d.text((80,70),"SENTINEL TRADING",font=f(B,30),fill=GOLD)
d.text((80,112),"Mercado · lunes 28 de diciembre",font=f(R,26),fill=GREY)
d.text((80,180),"Bitcoin pierde",font=f(B,78),fill=WHITE)
d.text((80,268),"los $50.000",font=f(B,78),fill=GOLD)
d.text((80,370),"Mínimo de hoy: $47.676 · caída de ~5 % en horas",font=f(B,30),fill=RED)

# chart: 1H bars grouped into 4H
b=json.load(open(sys.argv[1]))["bars"]
o,h,l,c=[],[],[],[]
for i in range(0,len(b["c"])-len(b["c"])%4,4):
    o.append(b["o"][i]); c.append(b["c"][i+3]); h.append(max(b["h"][i:i+4])); l.append(min(b["l"][i:i+4]))
x0,x1,y0,y1=80,1000,460,770
d.rounded_rectangle([60,440,1020,805],radius=22,fill=PANEL)
pmin,pmax=47300,50950
Y=lambda p:y1-(p-pmin)/(pmax-pmin)*(y1-y0)
n=len(c); X=lambda i:x0+30+i*(x1-x0-80)/(n-1)
y50=Y(50000)
for xx in range(x0,x1,26): d.line([(xx,y50),(xx+13,y50)],fill=GOLD,width=3)
d.text((x1-10,y50-32),"$50.000",font=f(B,24),fill=GOLD,anchor="ra")
for i in range(n):
    col=GREEN if c[i]>=o[i] else RED
    d.line([(X(i),Y(h[i])),(X(i),Y(l[i]))],fill=col,width=3)
    d.rectangle([X(i)-9,Y(max(c[i],o[i])),X(i)+9,Y(min(c[i],o[i]))+1],fill=col)
im=min(range(n),key=lambda i:l[i])
d.text((X(im)-14,Y(l[im])+6),"Ataque a Cuba + Mt. Gox",font=f(B,22),fill=WHITE,anchor="ra")
d.text((x0+20,y1+30),"BTC/USDT 4H · 25–28 dic · Binance",font=f(R,22),fill=GREY,anchor="lb")

# causes
d.text((80,845),"Lo que movió el precio:",font=f(B,34),fill=WHITE)
d.text((80,898),"- EE. UU. ataca un astillero militar en La Habana",font=f(R,29),fill=WHITE)
d.text((80,942),"- Mt. Gox mueve 34.358 BTC (~$1.660 M)",font=f(R,29),fill=WHITE)
d.text((80,986),"- Coinbase: hackeo de ~$80 M en Navidad",font=f(R,29),fill=WHITE)

# tip
d.rounded_rectangle([60,1040,1020,1200],radius=22,fill=GOLD)
d.text((95,1063),"TIP DEL DÍA",font=f(B,26),fill=BG)
d.text((95,1100),"Las noticias no avisan.",font=f(B,34),fill=BG)
d.text((95,1147),"Poco apalancamiento y stop puesto siempre.",font=f(R,28),fill=BG)

d.line([(80,1228),(1000,1228)],fill=(40,48,66),width=2)
d.text((80,1250),"@sentineltradinghq",font=f(B,28),fill=WHITE)
d.text((80,1294),"Contenido educativo. No es asesoría financiera.",font=f(R,22),fill=GREY)
img.save(sys.argv[2],quality=92)
