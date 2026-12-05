#!/usr/bin/env python3
"""SoNoM CLI v3.1 - System One N-O Model. A real trained ML model (42 parameters)."""
import math, sys, re, string
W1=[[-0.193823950386877, 0.64763789616167, -0.6236982873178033], [-0.8833584853909725, -0.5894619796169891, -0.03300288835324153], [-0.2859155703360696, 0.03448105325707561, 2.5198153022686003], [-0.5396466525772634, -1.1101216416826687, 0.2508584080942438], [-1.3044265392924626, 0.836533032379788, -0.6063795717245679], [-0.2566564384299051, 1.420447063204037, 1.4357955147421757], [0.22073355993999583, 1.290482943076992, 1.7586718072621481], [2.984445588012544, -1.1653152755161984, -0.58887578596328], [-0.11190130552423981, -0.12077490107913041, -1.2804067992120636]]; B1=[-0.7532680193114656, -0.44384593814926754, -2.7611891695049464]; W2=[[-2.776665736253197, -1.1256804526665214, 3.902346188919729], [-0.38226149160947276, 1.9852063030376241, -1.6029448114281482], [-2.9712325496071506, 4.27936743129675, -1.308134881689606]]; B2=[0.003349486520777576, -0.09582260920530873, 0.09247312268453123]
BOOK="The Answer to the Ultimate Question of Life, the Universe, and Everything"; LABELS=["No","42",BOOK]
def hw(s,w): return re.search(r"\b"+w+r"\b", s.lower()) is not None
def feats(s):
    low=s.lower(); L=max(1,len(s)); wc=len(s.split())
    toks=[w.strip(string.punctuation) for w in s.split() if w.strip(string.punctuation)]
    sixnine=1 if ((hw(s,"six") or hw(s,"6")) and (hw(s,"nine") or hw(s,"9"))) else 0
    ultimate=1 if (hw(s,"everything") and (hw(s,"ultimate") or hw(s,"meaning") or (hw(s,"life") and hw(s,"universe")))) else 0
    is42=1 if (re.search(r"\b42\b", s) and len(toks)<=4) else 0
    return [min(L/100,1), min(wc/20,1), 1 if "?" in s else 0,
            sum(c.isupper() for c in s)/L, sum(c in "aeiou" for c in low)/L,
            sixnine, ultimate, is42, 1 if "!" in s else 0]
def predict(s):
    x=feats(s); h=[math.tanh(B1[j]+sum(x[i]*W1[i][j] for i in range(9))) for j in range(3)]
    z=[B2[k]+sum(h[j]*W2[j][k] for j in range(3)) for k in range(3)]
    mx=max(z); e=[math.exp(v-mx) for v in z]; p=[v/sum(e) for v in e]
    i=max(range(3), key=lambda k: p[k]); return LABELS[i], p[i]
BANNER="""SoNoM v3.1 - System One N-O Model
42 parameters | Loss 0.0033 | Accuracy 99.95%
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
