from PIL import Image, ImageDraw, ImageFont
W,H=1080,1350
img=Image.new("RGB",(W,H),(11,15,26)); d=ImageDraw.Draw(img)
B="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; R="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
f=lambda p,s:ImageFont.truetype(p,s)
GOLD=(245,166,35); WHITE=(240,242,247); GREY=(150,158,175); GREEN=(46,204,113); RED=(231,76,60); PANEL=(20,27,43); BG=(11,15,26)
for x in range(0,W,60): d.line([(x,0),(x,H)],fill=(16,22,36))
for y in range(0,H,60): d.line([(0,y),(W,y)],fill=(16,22,36))
d.text((80,70),"SENTINEL TRADING",font=f(B,30),fill=GOLD)
d.text((80,112),"Mercado · lunes 14 de diciembre",font=f(R,26),fill=GREY)
d.text((80,170),"Semana negra para",font=f(B,62),fill=WHITE)
d.text((80,247),"la seguridad cripto",font=f(B,62),fill=GOLD)
cards=[("TREZOR","114.133","clientes con datos filtrados",
        ["Nombre, email, teléfono y dirección","vía su socio logístico Skladon.","Sin claves privadas."]),
       ("ETHERSCAN","2 fallos","de Microsoft usados para entrar",
        ["Atacantes entraron a algunos","servidores. Sin robo de datos","confirmado; no custodia fondos."]),
       ("LEDGER","Taproot","fallo en versiones viejas",
        ["Afecta direcciones Taproot en","versiones antiguas de su app","de Bitcoin. Solución: actualizar."])]
y=360
for name,big,sub,lines in cards:
    d.rounded_rectangle([60,y,1020,y+170],radius=22,fill=PANEL)
    d.rectangle([60,y+20,68,y+150],fill=RED)
    d.text((100,y+38),name,font=f(B,28),fill=GOLD,anchor="lm")
    d.text((100,y+95),big,font=f(B,50),fill=WHITE,anchor="lm")
    d.text((100,y+142),sub,font=f(R,22),fill=GREY,anchor="lm")
    for i,t in enumerate(lines):
        d.text((560,y+50+i*36),t,font=f(R,23),fill=WHITE,anchor="lm")
    y+=190
stats=[("BTC","~$46.300"),("Hoy","-2,6%"),("ETF semana","+$571 M")]
for i,(k,v) in enumerate(stats):
    x=80+i*315
    d.rounded_rectangle([x,940,x+290,1050],radius=18,fill=PANEL)
    d.text((x+145,972),k,font=f(R,24),fill=GREY,anchor="mm")
    col=RED if v.startswith("-") else (GREEN if v.startswith("+") else WHITE)
    d.text((x+145,1016),v,font=f(B,36),fill=col,anchor="mm")
d.rounded_rectangle([60,1080,1020,1225],radius=18,fill=GOLD)
d.text((90,1118),"TIP DEL DÍA",font=f(B,26),fill=BG,anchor="lm")
d.text((90,1160),"Nadie legítimo te pide tu seed.",font=f(B,34),fill=BG,anchor="lm")
d.text((90,1200),"Tras una filtración, llega el phishing.",font=f(R,26),fill=BG,anchor="lm")
d.line([(80,1245),(1000,1245)],fill=(40,48,66),width=2)
d.text((80,1257),"@sentineltradinghq",font=f(B,28),fill=WHITE)
d.text((80,1297),"Contenido educativo. No es asesoría financiera.",font=f(R,22),fill=GREY)
img.save("posts/2026-12/2026-12-14_pm_seguridad_trezor_etherscan.jpg",quality=92)
