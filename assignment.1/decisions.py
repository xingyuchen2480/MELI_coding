from audit import groups,rows,out,styles
import csv,json,collections
fixes={'KEY14':('five yellow accent keys','six yellow accent keys'),
       'SKU087':('six holes','seven holes'),
       'SKU090':('visible six tips','seven visible tips')}
prompts=dict(zip(styles,[
    'Create a premium studio scene with a restrained palette, sculptural surfaces and directional light.',
    'Place the product at plausible scale in a recognizable everyday setting with natural light.',
    'Create a bold campaign scene with saturated geometric props and graphic shadows behind the product.'
]))
with open(out/'alignment.csv') as h:
    scores={(r['family_id'],r['style_id']):r for r in csv.DictReader(h)}
counts=collections.Counter()
with open(out/'decisions.csv','w',newline='') as h, open(out/'train_candidate.jsonl','w',encoding='utf8') as t:
    w=csv.writer(h)
    w.writerow(['split','family_id','style_id','alignment','action','metadata_change'])
    for r in rows:
        f,s=r['family_id'],r['style_id']
        a=scores[f,s]
        assert a['split']==r['split']
        status='uncertain' if int(a['inliers'])<10 or int(a['min_span_px'])<100 else ('shift' if float(a['p90_shift_px'])>3 else 'aligned')
        counts[r['split'],status]+=1
        change=''
        if r['split']=='validation':
            action='validation_only'
        else:
            action='keep' if status=='aligned' else 'hold_for_fixed_pose'
            candidate=r.copy()
            if f in fixes:
                old,new=fixes[f]
                assert old in r['physical_details']
                change=old+' -> '+new
                candidate['physical_details']=r['physical_details'].replace(old,new)
            if action=='keep':
                candidate['original_instruction']=r['instruction']
                candidate['instruction']=prompts[s]+' Keep the product in its original position and orientation. Preserve its silhouette, parts, color, material and all visible lettering exactly. Allow natural reflections and light transmission.'
                print(json.dumps(candidate,ensure_ascii=False),file=t)
        w.writerow([r['split'],f,s,status,action,change])
print(counts)
kept=list(map(json.loads,(out/'train_candidate.jsonl').read_text(encoding='utf8').splitlines()))
assert all(r['split']=='train' for r in kept)
print(len(set(r['family_id'] for r in kept)),collections.Counter(r['style_id'] for r in kept))
