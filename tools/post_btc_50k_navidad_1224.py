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
d.text((80,112),"Mercado · Nochebuena 24 de diciembre",font=f(R,26),fill=GREY)
d.text((80,190),"Bitcoin roza",font=f(B,80),fill=WHITE)
d.text((80,280),"los $50.000",font=f(B,80),fill=GOLD)
d.text((80,385),"Máximo de hoy: $49.965 · +11 % en la semana",font=f(B,31),fill=GREEN)

# chart BTC 4H
b=json.load(open(sys.argv[1]))["bars"]
c=b["c"]; hi=b["h"]; lo=b["l"]
x0,x1,y0,y1=80,1000,470,800
d.rounded_rectangle([60,450,1020,830],radius=22,fill=PANEL)
pmin,pmax=42000,50600
Y=lambda p:y1-(p-pmin)/(pmax-pmin)*(y1-y0)
n=len(c); X=lambda i:x0+30+i*(x1-x0-60)/(n-1)
y50=Y(50000)
for xx in range(x0,x1,26): d.line([(xx,y50),(xx+13,y50)],fill=GOLD,width=3)
d.text((x1-10,y50-34),"$50.000",font=f(B,26),fill=GOLD,anchor="ra")
for i in range(n):
    col=GREEN if c[i]>=b["o"][i] else RED
    d.line([(X(i),Y(hi[i])),(X(i),Y(lo[i]))],fill=col,width=2)
    d.rectangle([X(i)-5,Y(max(c[i],b["o"][i])),X(i)+5,Y(min(c[i],b["o"][i]))+1],fill=col)
d.text((x0+20,y1+2),"BTC/USDT 4H · 15–24 dic · Binance",font=f(R,22),fill=GREY,anchor="lb")

# expiry block
d.text((80,870),"Mañana, 25 de diciembre:",font=f(B,34),fill=WHITE)
d.text((80,918),"vencen opciones de BTC por ~$12.000 M",font=f(B,34),fill=GOLD)
d.text((80,970),"Con poca liquidez navideña, ojo a los movimientos bruscos.",font=f(R,27),fill=GREY)

# tip
d.rounded_rectangle([60,1030,1020,1195],radius=22,fill=GOLD)
d.text((95,1055),"TIP DEL DÍA",font=f(B,26),fill=BG)
d.text((95,1093),"Los números redondos atraen stops.",font=f(B,34),fill=BG)
d.text((95,1140),"Menos tamaño y stop donde tu idea se invalida.",font=f(R,28),fill=BG)

d.line([(80,1225),(1000,1225)],fill=(40,48,66),width=2)
d.text((80,1248),"@sentineltradinghq",font=f(B,28),fill=WHITE)
d.text((80,1292),"Contenido educativo. No es asesoría financiera.",font=f(R,22),fill=GREY)
img.save(sys.argv[2],quality=92)
