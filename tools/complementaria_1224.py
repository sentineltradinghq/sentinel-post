from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920
img=Image.new("RGB",(W,H),(11,15,26)); d=ImageDraw.Draw(img)
B="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; R="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
f=lambda p,s:ImageFont.truetype(p,s)
GOLD=(245,166,35); WHITE=(240,242,247); GREY=(150,158,175); GREEN=(46,204,113); RED=(231,76,60); PANEL=(20,27,43); BG=(11,15,26)
for x in range(0,W,60): d.line([(x,0),(x,H)],fill=(16,22,36))
for y in range(0,H,60): d.line([(0,y),(W,y)],fill=(16,22,36))
d.text((W//2,130),"SENTINEL TRADING",font=f(B,34),fill=GOLD,anchor="mm")
d.text((W//2,215),"Lo que no cupo en el post",font=f(B,52),fill=WHITE,anchor="mm")
d.text((W//2,275),"Jueves 24 de diciembre",font=f(R,30),fill=GREY,anchor="mm")
y0=330
d.rounded_rectangle([60,y0,1020,y0+430],radius=24,fill=PANEL)
d.text((100,y0+45),"LA SEMANA EN CIFRAS",font=f(B,28),fill=GOLD,anchor="lm")
rows=[("BTC","~$49.000","+11 % en 7 días",GREEN),("ETH","~$1.560","+15 % en 7 días",GREEN),("SOL","~$61","+13 % en 7 días",GREEN),("Miedo y codicia","11-13","miedo extremo",RED)]
for i,(a,b,c,col) in enumerate(rows):
    y=y0+120+i*82
    d.text((100,y),a,font=f(B,34),fill=WHITE,anchor="lm")
    d.text((640,y),b,font=f(B,34),fill=WHITE,anchor="rm")
    d.text((980,y),c,font=f(R,28),fill=col,anchor="rm")
y1=800
d.rounded_rectangle([60,y1,1020,y1+390],radius=24,fill=PANEL)
d.text((100,y1+45),"OTRAS NOTICIAS",font=f(B,28),fill=GOLD,anchor="lm")
for i,t in enumerate(["- Lunes: ~$273 M en cortos liquidados;",
                      "  BTC pasó de $45.400 a $49.588.",
                      "- Inflación PCE de EE. UU. caliente:",
                      "  el mercado ve otra subida de la Fed.",
                      "- Tregua comercial EE. UU.-China",
                      "  extendida hasta julio de 2027."]):
    d.text((100,y1+110+i*44),t,font=f(R,31),fill=WHITE,anchor="lm")
y2=1230
d.rounded_rectangle([60,y2,1020,y2+200],radius=24,fill=PANEL)
d.text((100,y2+45),"EL NIVEL QUE MIRAN LOS GRANDES",font=f(B,28),fill=GOLD,anchor="lm")
d.text((100,y2+105),"Wintermute: cierre semanal sobre $51.600",font=f(R,31),fill=WHITE,anchor="lm")
d.text((100,y2+150),"para hablar de algo más que un rebote.",font=f(R,31),fill=WHITE,anchor="lm")
y3=1470
d.rounded_rectangle([60,y3,1020,y3+190],radius=24,fill=GOLD)
d.text((100,y3+42),"TIP DEL DÍA",font=f(B,28),fill=BG,anchor="lm")
d.text((100,y3+98),"Los números redondos atraen stops.",font=f(B,38),fill=BG,anchor="lm")
d.text((100,y3+148),"Menos tamaño en días de vencimiento.",font=f(R,28),fill=BG,anchor="lm")
d.text((W//2,1745),"Comunidad gratis: link en la bio",font=f(B,40),fill=WHITE,anchor="mm")
d.text((W//2,1800),"@sentineltradinghq",font=f(R,30),fill=GREY,anchor="mm")
d.text((W//2,1850),"Contenido educativo. No es asesoría financiera.",font=f(R,24),fill=GREY,anchor="mm")
img.save("historias/2026-12/2026-12-24_pm_complementaria.jpg",quality=92)
