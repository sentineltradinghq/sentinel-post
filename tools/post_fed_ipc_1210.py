from PIL import Image, ImageDraw, ImageFont
W,H=1080,1350
img=Image.new("RGB",(W,H),(11,15,26)); d=ImageDraw.Draw(img)
B="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; R="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
f=lambda p,s:ImageFont.truetype(p,s)
GOLD=(245,166,35); WHITE=(240,242,247); GREY=(150,158,175); GREEN=(46,204,113); RED=(231,76,60); PANEL=(20,27,43); BG=(11,15,26)
for x in range(0,W,60): d.line([(x,0),(x,H)],fill=(16,22,36))
for y in range(0,H,60): d.line([(0,y),(W,y)],fill=(16,22,36))
# BTCUSDT Binance 4H, 3-dic -> 10-dic (TradingView)
o=[58934.83,59379.72,56173.55,52511.68,54682.13,51359.29,52853.16,52050,50624.85,51118.58,51145.16,48783.66,45500,44132.06,44838.6,43467.33,42266.04,43205.8,43077.93,44147.3,44012.56,44983.77,46416.88,46689.64,46428.48,47201.6,47879.16,47599.32,47613.51,47653.34,47427.88,47060.99,47614.37,47874.96,46371.89,47684.18,47328.09,47441.34,48267.72,48582.58,50577.87,49916.86,50431.94,48896.06,48477.45,48240.18,47240.03,47495.26]
h=[59639.82,59457.15,56476.92,54790.65,55059.75,54574.01,53637.54,52680.8,51897.55,52762.34,51460.5,48980,45937.5,45335.02,45427.81,43916.22,44997.69,44031,44587.09,44494.49,45400,47314.31,47014.53,46977.37,47509.5,48468.28,48766.96,48088.88,48266.67,48080.84,47578.43,47752.27,48058.13,48168,47888.26,47874.08,47838.98,48576.77,49242,50909.09,51100.24,50642.12,50434.99,49045.98,48520.64,48823.55,47757,47662.48]
l=[58934.83,55866,52200,50855,51222.3,51169.48,51763,50192,50100,50738.63,48611.1,42000,43060.15,43995.68,42021.81,40832.87,42000,42540.02,42938.99,43420,43660.78,44849.57,45938.53,45552.11,45867.57,47129.18,47260.65,46066.66,47151.04,47320.61,46550.5,46967.36,47258.3,46364.38,46191.05,47222.72,46830.64,47338.69,47990.01,48521.86,49123,49219.75,48733.93,48392.09,47505.4,47210.73,47182.44,47202.61]
c=[59379.71,56173.55,52510.76,54682.14,51356.43,52853.16,52050,50624.86,51118.59,51145.5,48786.33,45500,44132.06,44838.61,43469.83,42266.05,43205.8,43078.71,44147.3,44012.56,44983.76,46416.87,46689.63,46428.74,47201.6,47879.16,47599.32,47614.25,47653.34,47428.06,47060.99,47614.38,47874.96,46371.88,47684.17,47328.08,47441.34,48267.71,48582.57,50577.87,49916.86,50433.05,48896.06,48477.46,48240.18,47240.03,47495.26,47403.08]
n=len(c)
d.text((80,70),"SENTINEL TRADING",font=f(B,30),fill=GOLD)
d.text((80,112),"Mercado · jueves 10 de diciembre",font=f(R,26),fill=GREY)
d.text((80,170),"Fed sube, IPC en línea…",font=f(B,60),fill=WHITE)
d.text((80,245),"y BTC pierde los $48K",font=f(B,60),fill=GOLD)
X0,X1,Y0,Y1=80,1000,370,740
d.rounded_rectangle([X0-20,Y0-25,X1+20,Y1+25],radius=22,fill=PANEL)
pmin,pmax=40000,62500
py=lambda p: Y1-(p-pmin)/(pmax-pmin)*(Y1-Y0)
# zona 48.000-48.800
d.rectangle([X0,py(48800),X1-130,py(48000)],fill=(48,40,22))
for p,col,t in [(51100,GREY,"51.100"),(48400,GOLD,"48-48,8K"),(40833,RED,"40.833")]:
    y=py(p)
    for x in range(X0,X1-130,18): d.line([(x,y),(x+9,y)],fill=col,width=2)
    d.text((X1-120,y),t,font=f(B,20),fill=col,anchor="lm")
cw=(X1-140-X0)/n
for i in range(n):
    x=X0+i*cw+cw/2; col=GREEN if c[i]>=o[i] else RED
    d.line([(x,py(h[i])),(x,py(l[i]))],fill=col,width=2)
    a,b=sorted([py(o[i]),py(c[i])]); d.rectangle([x-cw*0.33,a,x+cw*0.33,max(b,a+2)],fill=col)
d.text((X0,Y0-12),"BTC/USDT · 4H · 3 al 10 dic",font=f(B,22),fill=GREY)
# etiquetas Fed / IPC
fx=X0+40*cw+cw/2; ix=X0+45*cw+cw/2
d.text((fx,py(51100)-14),"Fed",font=f(B,20),fill=WHITE,anchor="mb")
d.text((ix,py(47182)+30),"IPC",font=f(B,20),fill=WHITE,anchor="mt")
stats=[("Precio","~$47.400"),("Hoy","-6%"),("Mín. 5 dic","$40.833")]
for i,(k,v) in enumerate(stats):
    x=80+i*315
    d.rounded_rectangle([x,790,x+290,905],radius=18,fill=PANEL)
    d.text((x+145,823),k,font=f(R,24),fill=GREY,anchor="mm")
    d.text((x+145,868),v,font=f(B,38),fill=RED if v.startswith("-") else WHITE,anchor="mm")
pts=[("1","Fed: +0,25 a 4,00-4,25 % y 2 subidas más en 2027."),
     ("2","IPC noviembre: 3,7 % anual, en línea."),
     ("3","Más de $500 M liquidados, casi 70 % largos.")]
for i,(k,t) in enumerate(pts):
    y=930+i*52
    d.ellipse([82,y,122,y+40],fill=GOLD); d.text((102,y+20),k,font=f(B,23),fill=BG,anchor="mm")
    d.text((140,y+20),t,font=f(R,27),fill=WHITE,anchor="lm")
d.rounded_rectangle([60,1092,1020,1150],radius=16,outline=GOLD,width=2)
d.text((540,1121),"Análisis diario en TradingView: YaiGarciaCrypto",font=f(B,27),fill=WHITE,anchor="mm")
d.rounded_rectangle([60,1162,1020,1232],radius=18,fill=GOLD)
d.text((90,1197),"TIP:",font=f(B,28),fill=BG,anchor="lm")
d.text((175,1197),"Compra el rumor, vende la noticia.",font=f(B,29),fill=BG,anchor="lm")
d.line([(80,1245),(1000,1245)],fill=(40,48,66),width=2)
d.text((80,1257),"@sentineltradinghq",font=f(B,28),fill=WHITE)
d.text((80,1297),"Contenido educativo. No es asesoría financiera.",font=f(R,22),fill=GREY)
img.save("posts/2026-12/2026-12-10_pm_fed_ipc_btc_48k.jpg",quality=92)
