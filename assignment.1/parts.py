from audit import *
sheet=Image.new('RGB',(1440,6*258),'#242424')
d=ImageDraw.Draw(sheet)
for i,(f,x,y) in enumerate([('SKU087',190,94),('SKU091',255,277),('SKU090',372,198),('SKU098',270,195),('SKU056',218,300),('KEY14',343,270)]):
    g=groups[f]
    d.text((0,i*258),f+' '+g[styles[0]]['physical_details'],fill='white')
    for j,p in enumerate([g[styles[0]]['reference']]+[g[s]['target'] for s in styles]):
        sheet.paste(Image.open(root/p).resize((512,512)).crop((x-180,y-120,x+180,y+120)),(j*360,i*258+17))
for j,p in enumerate(['catalog']+styles):
    sheet.paste(Image.open(root/('images/KEY14/'+p+'.png')).resize((360,360)).crop((0,60,360,300)),(j*360,5*258+17))
sheet.save(out/'sheets/parts.jpg',quality=95)

detail=Image.new('RGB',(1536,1024))
for i,f in enumerate(['SKU083','SKU050']):
    for j,s in enumerate(['catalog','everyday-lifestyle','bold-campaign']):
        detail.paste(Image.open(root/'images'/f/(s+'.png')).resize((512,512)),(j*512,i*512))
detail.save(out/'sheets/detail.jpg',quality=96)
count=Image.new('RGB',(1024,800))
count.paste(Image.open(root/'images/KEY14/catalog.png').crop((0,250,1024,775)))
count.paste(Image.open(root/'images/SKU090/catalog.png').crop((560,270,1024,545)),(0,525))
count.save(out/'sheets/count.jpg',quality=95)
