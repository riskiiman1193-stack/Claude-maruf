import numpy as np, json, re

TEXTS = {
 "s1": "Bukan nulisnya. Tapi pas verifikasi Bappeda nanya, sasaran Renja ini turun dari target Renstra yang mana? Di situ banyak yang langsung diem.",
 "s2": "SIPD. Pagu sama program di dokumen harus sama dengan yang diinput. Beda satu baris, bisa jadi catatan. Dan Renja 2028 mulai Januari.",
 "s3": "Sekarang ada Kit Renstra dan Renja OPD. Kerangka enam bab sesuai Permendagri 14, checklist sebelum verifikasi, sama template Word. Klik tombol di bawah.",
}
OFFS = {"s1": 0.0, "s2": 10.0, "s3": 20.0}
SPOKEN = {"SIPD": "es i pe de", "SIPD.": "es i pe de", "2028": "dua ribu dua puluh delapan", "14": "empat belas", "OPD": "o pe de", "OPD.": "o pe de", "template": "tem plet", "checklist": "cek lis"}

def syl(w):
    w = re.sub(r"[^\w-]", "", w)
    if w in SPOKEN: w = SPOKEN[w]
    w = w.lower().replace("-", " ")
    n = len(re.findall(r"[aiueo]+", w))
    return max(1, n)

def env(name):
    x = np.frombuffer(open(f"{name}.raw", "rb").read(), dtype=np.int16).astype(np.float32) / 32768
    hop = 160  # 10 ms
    frames = len(x) // hop
    e = np.array([np.sqrt(np.mean(x[i*hop:(i+1)*hop]**2) + 1e-12) for i in range(frames)])
    db = 20*np.log10(e)
    k = np.ones(5)/5
    return np.convolve(db, k, mode="same")

allw = []
report = {}
for name, text in TEXTS.items():
    db = env(name)
    floor = np.percentile(db, 10); peak = np.percentile(db, 95)
    thr = floor + 0.35*(peak-floor)
    sp = db > thr
    idx = np.where(sp)[0]
    s0, s1 = idx[0]*0.01, (idx[-1]+1)*0.01
    # pauses: runs of non-speech >= 120ms inside speech region
    pauses = []
    i = idx[0]
    while i < idx[-1]:
        if not sp[i]:
            j = i
            while j < idx[-1] and not sp[j]: j += 1
            if (j-i) >= 12: pauses.append(((i)*0.01, j*0.01))
            i = j
        else: i += 1
    # trim edge noise: drop leading/trailing speech bits shorter than 0.15s before a pause
    if pauses and pauses[0][0]-s0 < 0.15: s0 = pauses.pop(0)[1]
    if pauses and s1-pauses[-1][1] < 0.15: s1 = pauses.pop()[0]
    words = text.split()
    phrases=[]; cur=[]
    for w in words:
        cur.append(w)
        if re.search(r"[.,?!]$", w): phrases.append(cur); cur=[]
    if cur: phrases.append(cur)
    W=lambda ws: sum(syl(w) for w in ws)
    import math
    # boundary points: index 0 = speech start, 1..n = pauses, n+1 = speech end
    B=[(None,s0)]+[(a,b) for a,b in pauses]+[(s1,None)]
    def speech_between(q1,q2):
        t0=B[q1][1]; t1=B[q2][0]
        return (t1-t0)-sum(b-a for a,b in pauses[q1:q2-1])
    PW=[W(p) for p in phrases]
    rate=sum(PW)/((s1-s0)-sum(b-a for a,b in pauses))
    NP=len(phrases); NB=len(B)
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
                    if dur<=0.05: continue
                    r=sum(PW[p:p2])/dur
                    c=base+ (math.log(r/rate))**2*(p2-p) + 0.15*(q2-q-1) + 0.4*(p2-p-1)
                    if c<dp.get((p2,q2),(INF,))[0]: dp[(p2,q2)]=(c,(p,q))
    node=(NP,NB-1); path=[]
    while node: path.append(node); node=dp[node][1]
    path=path[::-1]
    segs=[]
    for (p,q),(p2,q2) in zip(path,path[1:]):
        a=B[q][1]; b=B[q2][0]
        # split the group p..p2 across its interval by weight, skipping internal pauses
        inner=pauses[q:q2-1]
        tw=sum(PW[p:p2]); L=dur=(b-a)-sum(y-x for x,y in inner)
        def mp(f):
            target=f*L; t=a; acc=0
            for x,y in inner:
                if acc+(x-t)>=target: return t+(target-acc)
                acc+=x-t; t=y
            return t+(target-acc)
        c=0
        for k in range(p,p2):
            s=mp(c/tw); c+=PW[k]; e=mp(c/tw); segs.append((s,e))
    for ph,(a,b) in zip(phrases,segs):
        ws=[syl(w) for w in ph]; tw=sum(ws); t=a
        for w,s in zip(ph,ws):
            d=(b-a)*s/tw
            allw.append([w, round(float(t)+OFFS[name],3), round(float(t+d)+OFFS[name],3)]); t+=d
    report[name] = dict(speech=(round(s0,2), round(s1,2)), pauses=[(round(a,2),round(b,2)) for a,b in pauses])
json.dump(allw, open("words.json","w"), ensure_ascii=False)
print(json.dumps(report, indent=0))
for w in allw: print(w)
