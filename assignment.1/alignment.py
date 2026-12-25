from audit import *
import cv2 as cv,numpy as np,csv
cv.setNumThreads(1)
def features(p):
    im=cv.imread(str(root/p),0)
    kp,d=cv.SIFT_create(nfeatures=1800,contrastThreshold=0.02).detectAndCompute(im,None)
    return np.float32([k.pt for k in kp]),d
def compare(f):
    g=groups[f]
    x,a=features(g[styles[0]]['reference'])
    results=[]
    for s in styles:
        r=g[s]
        y,b=features(r['target'])
        m=[u for u,v in cv.BFMatcher().knnMatch(a,b,k=2) if u.distance<.72*v.distance]
        xs=x[[u.queryIdx for u in m]]
        ys=y[[u.trainIdx for u in m]]
        mat,mask=cv.estimateAffinePartial2D(xs,ys,ransacReprojThreshold=3)
        valid=mask.ravel().astype(bool)
        span=np.ptp(xs[valid],axis=0)
        delta=np.linalg.norm((xs-ys)[valid],axis=1)
        results.append([r['split'],f,s,len(m),sum(valid),round(min(span)),round(float(np.median(delta)),2),round(float(np.percentile(delta,90)),2)])
    return results
with ThreadPoolExecutor(5) as pool:
    metrics=list(itertools.chain.from_iterable(pool.map(compare,groups)))
with open(out/'alignment.csv','w',newline='') as h:
    w=csv.writer(h)
    w.writerow('split family_id style_id matches inliers min_span_px median_shift_px p90_shift_px'.split())
    w.writerows(metrics)
print(sorted(metrics,key=lambda a:-a[-1])[:12])
