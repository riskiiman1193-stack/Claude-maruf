"""Alignment lokal (tanpa model): envelope energi + jeda ↔ frasa, DP. Pakai: python3 align_vo.py <audio.wav> <naskah.txt> <out.json>"""
import numpy as np, json, re, sys, math, subprocess
audio, naskah, out = sys.argv[1:4]
text = open(naskah).read().strip()
SPOKEN = {"UKPBJ": "u ka pe be je", "KAK": "ka a ka", "HPS": "ha pe es", "PPh": "pe pe ha", "SPMK": "es pe em ka", "APIP": "a pe i pe", "LKPP": "el ka pe pe", "PPK": "pe pe ka", "Excel": "ek sel", "Word": "word"}
def syl(w):
    w = re.sub(r"[^\w-]", "", w)
    w = SPOKEN.get(w, w).lower().replace("-", " ")
    return max(1, len(re.findall(r"[aiueo]+", w)))
raw = subprocess.run(["ffmpeg","-v","error","-i",audio,"-f","s16le","-ac","1","-ar","16000","-"],capture_output=True,check=True).stdout
x = np.frombuffer(raw, dtype=np.int16).astype(np.float32)/32768
hop=160; fr=len(x)//hop
e=np.array([np.sqrt(np.mean(x[i*hop:(i+1)*hop]**2)+1e-12) for i in range(fr)])
db=np.convolve(20*np.log10(e), np.ones(5)/5, mode="same")
floor=np.percentile(db,10); peak=np.percentile(db,95); thr=floor+0.35*(peak-floor)
sp=db>thr; idx=np.where(sp)[0]; s0,s1=idx[0]*.01,(idx[-1]+1)*.01
pauses=[]; i=idx[0]
while i<idx[-1]:
    if not sp[i]:
        j=i
        while j<idx[-1] and not sp[j]: j+=1
        if (j-i)>=12: pauses.append((i*.01,j*.01))
        i=j
    else: i+=1
if pauses and pauses[0][0]-s0<.15: s0=pauses.pop(0)[1]
if pauses and s1-pauses[-1][1]<.15: s1=pauses.pop()[0]
words=text.split(); phrases=[]; cur=[]
for w in words:
    cur.append(w)
    if re.search(r"[.,?!:]$",w): phrases.append(cur); cur=[]
if cur: phrases.append(cur)
W=lambda ws: sum(syl(w) for w in ws)
B=[(None,s0)]+list(pauses)+[(s1,None)]
PW=[W(p) for p in phrases]
rate=sum(PW)/((s1-s0)-sum(b-a for a,b in pauses))
NP=len(phrases); NB=len(B)
def speech_between(q1,q2):
    return (B[q2][0]-B[q1][1])-sum(b-a for a,b in pauses[q1:q2-1])
INF=1e9; dp={(0,0):(0,None)}
for p in range(NP):
    for q in range(NB):
        if (p,q) not in dp: continue
        base=dp[(p,q)][0]
        for p2 in range(p+1,NP+1):
            for q2 in range(q+1,NB):
                if p2==NP and q2!=NB-1: continue
                if q2==NB-1 and p2!=NP: continue
                dur=speech_between(q,q2)
                if dur<=.05: continue
                r=sum(PW[p:p2])/dur
                c=base+(math.log(r/rate))**2*(p2-p)+.15*(q2-q-1)+.4*(p2-p-1)
                if c<dp.get((p2,q2),(INF,))[0]: dp[(p2,q2)]=(c,(p,q))
node=(NP,NB-1); path=[]
while node: path.append(node); node=dp[node][1]
path=path[::-1]; segs=[]
for (p,q),(p2,q2) in zip(path,path[1:]):
    a=B[q][1]; b=B[q2][0]; inner=pauses[q:q2-1]
    tw=sum(PW[p:p2]); L=(b-a)-sum(y-x_ for x_,y in inner)
    def mp(f):
        target=f*L; t=a; acc=0
        for x_,y in inner:
            if acc+(x_-t)>=target: return t+(target-acc)
            acc+=x_-t; t=y
        return t+(target-acc)
    c=0
    for k in range(p,p2):
        s=mp(c/tw); c+=PW[k]; e_=mp(c/tw); segs.append((s,e_))
res=[]
for ph,(a,b) in zip(phrases,segs):
    ws=[syl(w) for w in ph]; tw=sum(ws); t=a
    for w,s in zip(ph,ws):
        d=(b-a)*s/tw; res.append({"word":w,"start":round(float(t),3),"end":round(float(t+d),3)}); t+=d
json.dump(res,open(out,"w"),ensure_ascii=False,indent=1)
long=[(round(a,2),round(b-a,2)) for a,b in pauses if b-a>.45]
print(f"{len(res)} kata, speech {s0:.2f}-{s1:.2f}s, {len(pauses)} jeda, jeda>0.45s: {long}")
