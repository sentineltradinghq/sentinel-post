from PIL import Image, ImageDraw, ImageFont
B="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; R="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
f=lambda p,s:ImageFont.truetype(p,s)
BG=(11,15,26); GOLD=(245,166,35); WHITE=(240,242,247); GREY=(150,158,175); GREEN=(46,204,113); RED=(231,76,60)
LINE=(40,48,66); CARD=(18,24,40)

def base(W,H):
    img=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(img)
    for x in range(0,W,60): d.line([(x,0),(x,H)],fill=(16,22,36))
    for y in range(0,H,60): d.line([(0,y),(W,y)],fill=(16,22,36))
    return img,d

# Cierres mensuales BTC 2026 (Binance), apertura del año 87.648
closes=[87648,78741,66973,68284,76347,73674,58625,62888,78581,83624,77582,59613,49620]
months=["ENE","FEB","MAR","ABR","MAY","JUN","JUL","AGO","SEP","OCT","NOV","DIC"]

def post(out):
    W,H=1080,1350; img,d=base(W,H)
    d.text((80,70),"SENTINEL TRADING",font=f(B,30),fill=GOLD)
    d.text((80,112),"Cierre del año · 31 dic 2026",font=f(R,26),fill=GREY)
    d.text((80,190),"Bitcoin cierra",font=f(B,74),fill=WHITE)
    d.text((80,275),"2026 en",font=f(B,74),fill=WHITE)
    d.text((445,265),"-43 %",font=f(B,92),fill=RED)
    d.text((80,385),"Tocó $51.700 y volvió a perder los $50.000",font=f(R,32),fill=GOLD)
    # gráfico de cierres mensuales
    x0,x1,y0,y1=110,1000,470,790
    lo,hi=40000,100000
    Y=lambda v:y1-(v-lo)/(hi-lo)*(y1-y0)
    for lv in (50000,70000,90000):
        yy=Y(lv); d.line([(x0,yy),(x1,yy)],fill=LINE,width=1)
        d.text((x0-30,yy),f"{lv//1000}K",font=f(R,20),fill=GREY,anchor="rm")
    pts=[(x0+i*(x1-x0)/12,Y(v)) for i,v in enumerate(closes)]
    d.line(pts,fill=RED,width=5)
    for p in pts: d.ellipse([p[0]-6,p[1]-6,p[0]+6,p[1]+6],fill=WHITE)
    for i,m in enumerate(months):
        d.text((x0+(i+1)*(x1-x0)/12,y1+22),m,font=f(R,17),fill=GREY,anchor="mm")
    d.text((pts[0][0]+14,pts[0][1]-34),"$87.650",font=f(B,24),fill=WHITE)
    d.text((pts[-1][0]-10,pts[-1][1]+36),"$49.600",font=f(B,24),fill=RED,anchor="rm")
    # datos clave
    yb=860
    stats=[("Máx. del año","~$97.900","enero",WHITE),("Mín. del año","~$40.800","diciembre",WHITE),("Diciembre","-17 %","mes",RED)]
    for i,(a,b,c,col) in enumerate(stats):
        x=80+i*310
        d.rounded_rectangle([x,yb,x+290,yb+130],radius=16,fill=CARD,outline=LINE,width=2)
        d.text((x+20,yb+16),a,font=f(R,22),fill=GREY)
        d.text((x+20,yb+48),b,font=f(B,38),fill=col)
        d.text((x+20,yb+96),c,font=f(R,20),fill=GREY)
    # tip
    yt=1020
    d.rounded_rectangle([80,yt,1000,yt+175],radius=18,fill=(30,26,14),outline=GOLD,width=3)
    d.text((110,yt+18),"TIP DEL DÍA",font=f(B,28),fill=GOLD)
    d.text((110,yt+62),"Antes de operar en 2027, repasa tus trades de 2026.",font=f(R,27),fill=WHITE)
    d.text((110,yt+98),"Un año malo no se arregla con una operación grande:",font=f(R,27),fill=WHITE)
    d.text((110,yt+134),"arriesga poco (1-2 % de tu cuenta) por operación.",font=f(B,27),fill=GOLD)
    d.line([(80,1225),(1000,1225)],fill=LINE,width=2)
    d.text((80,1245),"@sentineltradinghq",font=f(B,28),fill=WHITE)
    d.text((80,1290),"Contenido educativo. No es asesoría financiera.",font=f(R,22),fill=GREY)
    img.save(out,quality=92)

def complementaria(out):
    W,H=1080,1920; img,d=base(W,H)
    d.text((W//2,120),"SENTINEL TRADING",font=f(B,36),fill=GOLD,anchor="mm")
    d.text((W//2,170),"@sentineltradinghq",font=f(R,28),fill=GREY,anchor="mm")
    d.text((80,250),"Lo que no cupo",font=f(B,70),fill=WHITE)
    d.text((80,335),"Del lunes 28 al jueves 31 de diciembre",font=f(R,30),fill=GREY)
    # cifras
    y=410
    d.rounded_rectangle([60,y,1020,y+430],radius=22,fill=CARD,outline=LINE,width=2)
    d.text((95,y+25),"MERCADO EN CIFRAS",font=f(B,30),fill=GOLD)
    rows=[("BTC","$49.600","+1,9 % desde el lunes",GREEN),("ETH","$1.605","+3 % desde el lunes",GREEN),
          ("SOL","$60,3","+2 % desde el lunes",GREEN),("Miedo y codicia","19","miedo extremo (venía de 10)",RED)]
    for i,(a,b,c,col) in enumerate(rows):
        yy=y+90+i*82
        d.text((95,yy),a,font=f(B,32),fill=WHITE)
        d.text((480,yy),b,font=f(B,32),fill=WHITE)
        d.text((480,yy+40),c,font=f(R,22),fill=col)
    # semana
    y=880
    d.rounded_rectangle([60,y,1020,y+420],radius=22,fill=CARD,outline=LINE,width=2)
    d.text((95,y+25),"LA SEMANA EN 3 PASOS",font=f(B,30),fill=GOLD)
    steps=[("1","Minutas de la Fed: más alzas probables","en 2027. BTC ni se inmutó."),
           ("2","Sube a $51.692: ~$350 M en cortos","liquidados (CoinGlass)."),
           ("3","Irán, petróleo +6 % y bono a 10 años","en 5,17 %: BTC vuelve bajo $50K.")]
    for i,(n,a,b) in enumerate(steps):
        yy=y+90+i*105
        d.ellipse([95,yy,145,yy+50],fill=GOLD); d.text((120,yy+25),n,font=f(B,28),fill=BG,anchor="mm")
        d.text((170,yy+2),a,font=f(B,27),fill=WHITE)
        d.text((170,yy+40),b,font=f(R,25),fill=GREY)
    # para vigilar
    y=1340
    d.text((80,y),"PARA VIGILAR: vie 1-ene vencimiento semanal",font=f(B,26),fill=WHITE)
    d.text((80,y+40),"de opciones (Deribit) y tensión con Irán.",font=f(R,26),fill=GREY)
    # tip
    y=1450
    d.rounded_rectangle([60,y,1020,y+230],radius=22,fill=(30,26,14),outline=GOLD,width=3)
    d.text((95,y+25),"TIP DEL DÍA",font=f(B,30),fill=GOLD)
    for i,l in enumerate(["Repasa tus trades de 2026: cuánto arriesgaste",
                          "y dónde rompiste tu plan. Un año malo no se",
                          "arregla con una operación grande."]):
        d.text((95,y+75+i*44),l,font=f(R,29),fill=WHITE)
    d.text((W//2,1755),"Comunidad gratis: link en la bio",font=f(B,40),fill=GOLD,anchor="mm")
    d.text((W//2,1835),"Contenido educativo. No es asesoría financiera.",font=f(R,24),fill=GREY,anchor="mm")
    img.save(out,quality=92)

if __name__=="__main__":
    post("posts/2026-12/2026-12-31_pm_btc_cierre_2026.jpg")
    complementaria("historias/2026-12/2026-12-31_pm_complementaria.jpg")
