import json,hashlib,itertools,collections,sys
from pathlib import Path
from PIL import Image,ImageDraw
from concurrent.futures import ThreadPoolExecutor
out=Path(__file__).resolve().parent
root=out.parent/'synthetic-product-scenes-candidate'
src=root/'pairs.jsonl'
rows=list(map(json.loads,src.read_text(encoding='utf8').splitlines()))
styles=['premium-studio','everyday-lifestyle','bold-campaign']
groups=collections.defaultdict(dict)
for r in rows:
    assert all(isinstance(v,str) and v.strip() for v in r.values())
    f=r['family_id']
    assert f==r['sku'] and r['style_id'] not in groups[f]
    groups[f][r['style_id']]=r
paths=[]
for f,g in groups.items():
    assert set(g)==set(styles)
    for key in ['label','product','material','physical_details','reference','split']:
        assert len({r[key] for r in g.values()})==1
    paths.extend([g[styles[0]]['reference']]+[g[s]['target'] for s in styles])
assert len(set(paths))==len(paths)
assert set(paths)=={p.relative_to(root).as_posix() for p in root.rglob('*.png')}
def inspect(p):
    with Image.open(root/p) as im:
        assert im.format=='PNG' and im.size==(1024,1024)
        rgb=im.convert('RGB')
        return hashlib.sha256(rgb.tobytes()).hexdigest(),rgb.resize((164,164),Image.Resampling.BILINEAR),im.mode
def run():
    with ThreadPoolExecutor(6) as pool:
        data=list(pool.map(inspect,paths))
    print('manifest',hashlib.sha256(src.read_bytes()).hexdigest(),'distinct RGB',len(set(d[0] for d in data)),collections.Counter(d[2] for d in data))
    for k in ('family_id','sku','label','product'):
        a,b=[{r[k] for r in rows if r['split']==s} for s in ('train','validation')]
        print(k,len(a),len(b),a&b)
    print(collections.Counter((r['split'],r['style_id']) for r in rows))
    print(collections.Counter(r['instruction'] for r in rows))
    if '--sheets' in sys.argv:
        folder=out/'sheets'
        folder.mkdir(exist_ok=True)
        for i,f in enumerate(groups):
            if i%18==0:
                sheet=Image.new('RGB',(1324,9*182),'#242424')
                draw=ImageDraw.Draw(sheet)
            x,y=(i%18//9)*664,(i%9)*182
            r=groups[f][styles[0]]
            draw.text((x,y),f+" "+r['label']+" "+r['split'],fill='white')
            for j in range(4):
                sheet.paste(data[i*4+j][1],(x+j*165,y+16))
            if i%18==17 or i==len(groups)-1: sheet.save(folder/f'{i//18}.jpg',quality=92)
if __name__=='__main__': run()
