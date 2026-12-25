from audit import *
boxes={'WCH28':(78,66),'SKU056':(59,128),'SKU060':(63,99),'SKU044':(68,133),'SKU043':(98,73),'SKU078':(80,81),'SKU092':(94,125),'SKU108':(72,135),'SKU111':(81,65),'SKU047':(128,69),'SKU045':(132,81),'SKU058':(126,29),'SKU085':(94,31),'SKU087':(81,97),'SKU100':(69,78),'SKU070':(54,82),'SKU062':(82,115),'SKU050':(84,56),'SKU073':(110,50),'SKU086':(79,114)}
for n in range(2):
    sheet=Image.new('RGB',(1340,1360),'#262626')
    d=ImageDraw.Draw(sheet)
    for i,(f,(x,y)) in enumerate(list(boxes.items())[10*n:10*n+10]):
        g=groups[f]
        d.text((0,i*136),f+' '+g[styles[0]]['label'],fill='white')
        for j,p in enumerate([g[styles[0]]['reference']]+[g[s]['target'] for s in styles]):
            a,b=round(x*1024/164),round(y*1024/164)
            if f=="SKU111" and j==3: a,b=590,535
            sheet.paste(Image.open(root/p).crop((a-166,b-59,a+166,b+59)),(335*j,i*136+16))
    sheet.save(out/'sheets'/f'labels{n}.jpg',quality=97)


