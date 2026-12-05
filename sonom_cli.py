#!/usr/bin/env python3
"""SoNoM CLI v6.7 - System One N-O Model. A real trained ML model (42 parameters)."""
import math, sys, re, string
W1=[[0.06505515014057041, 0.4340198184394102, -0.050124705519125734], [-0.6267038048348408, -0.9080777336210205, 0.32425370383984964], [-0.12928026332730866, -0.1876989076071496, 0.005452945464326846], [-0.6208952535316732, -0.815677503004785, 0.04082723741916714], [-1.1670872701485984, 1.0568875361220844, 0.17244109034755484], [-0.3347499415997734, 0.7368152819563699, -0.143468114426066], [1.4533777050813286, -0.8644924728409873, 2.796438923577945], [2.648906948043614, -1.5420947184730478, -0.7837226043397879], [-0.08834846338156226, 0.002154188635779863, -1.1673970487977712]]; B1=[-0.696215147900991, 0.5079130079212392, -1.167850975010071]; W2=[[-3.1882333917977888, 0.08776321989772444, 3.1004701719000805], [1.555025826172046, -0.4633461591614164, -1.0916796670106326], [-2.010695264196435, 3.8697375213875658, -1.8590422571911285]]; B2=[0.15253181826408788, 0.5775752107466486, -0.7301070290107387]
BOOK="The Answer to the Ultimate Question of Life, the Universe, and Everything"; LABELS=["No","42",BOOK]
def hw(s,w): return re.search(r"\b"+w+r"\b", s.lower()) is not None
def feats(s):
    low=s.lower(); L=max(1,len(s)); wc=len(s.split())
    toks=[w.strip(string.punctuation) for w in s.split() if w.strip(string.punctuation)]
    sixnine=1 if ((hw(s,"six") or hw(s,"6")) and (hw(s,"nine") or hw(s,"9"))) else 0
    ultimate=1 if re.search(r"^(what is|calculate) the meaning of life,? the universe,? and everything in it", low) else 0
    is42=1 if (re.search(r"\b42\b", s) and len(toks)<=4) else 0
    return [min(L/100,1), min(wc/20,1), 1 if "?" in s else 0,
            sum(c.isupper() for c in s)/L, sum(c in "aeiou" for c in low)/L,
            sixnine, ultimate, is42, 1 if "!" in s else 0]
def predict(s):
    x=feats(s); h=[math.tanh(B1[j]+sum(x[i]*W1[i][j] for i in range(9))) for j in range(3)]
    z=[B2[k]+sum(h[j]*W2[j][k] for j in range(3)) for k in range(3)]
    mx=max(z); e=[math.exp(v-mx) for v in z]; p=[v/sum(e) for v in e]
    i=max(range(3), key=lambda k: p[k]); return LABELS[i], p[i]
BANNER="""SoNoM v6.7 - System One N-O Model
42 parameters | Loss 0.0015 | Mean Confidence 99.9021%
Type a question and press Enter. Type 'quit' to exit.
"""
if __name__=="__main__":
    if len(sys.argv)>1:
        label,conf=predict(" ".join(sys.argv[1:])); print(f"{label}  (confidence: {conf*100:.2f}%)"); sys.exit(0)
    print(BANNER)
    while True:
        try: q=input("sonom> ")
        except (EOFError,KeyboardInterrupt): print(); break
        if q.strip().lower() in ("quit","exit"): break
        if not q.strip(): continue
        label,conf=predict(q); print(f"{label}  (confidence: {conf*100:.2f}%)")
