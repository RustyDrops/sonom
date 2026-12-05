#!/usr/bin/env python3
"""SoNoM CLI v3.0 - System One N-O Model. A real trained ML model (42 parameters)."""
import math, sys, re, string
W1=[[-0.2010656703665808, 0.6111118145378199, -0.30437391172205364], [-0.8983300118672018, -0.608533766895313, 0.08210231993746946], [-0.19223054779269172, 0.4586104704285855, 2.0287699936242176], [-0.5222486374883375, -1.1533384323107736, 0.3116336175480647], [-1.3072994146231793, 0.6814023364523177, -0.47456085508380247], [-0.2445969432371136, 1.5273190837051995, 1.6595078704589612], [0.1728159994601837, 1.3010896407948835, 1.7853414220001431], [3.055057254270094, -0.9991098858126245, -0.6533639851357637], [-0.10744527023657015, -0.19254589347942513, -1.285236788203779]]; B1=[-0.7955661960398888, -0.9208867714092115, -2.470869738793245]; W2=[[-2.8714209849716807, -1.1412617564217926, 4.0126827413934745], [-0.743842145478627, 2.288524042952992, -1.5446818974743577], [-2.62166921918336, 3.948878386664755, -1.3272091674813864]]; B2=[0.11555415676829733, -0.1624498145291392, 0.0468956577608424]
BOOK="The Answer to the Ultimate Question of Life, the Universe, and Everything"; LABELS=["No","42",BOOK]
def hw(s,w): return re.search(r"\b"+w+r"\b", s.lower()) is not None
def feats(s):
    low=s.lower(); L=max(1,len(s)); wc=len(s.split())
    toks=[w.strip(string.punctuation) for w in s.split() if w.strip(string.punctuation)]
    sixnine=1 if ((hw(s,"six") or hw(s,"6")) and (hw(s,"nine") or hw(s,"9"))) else 0
    ultimate=1 if (hw(s,"ultimate") and hw(s,"everything")) else 0
    is42=1 if (re.search(r"\b42\b", s) and len(toks)<=4) else 0
    return [min(L/100,1), min(wc/20,1), 1 if "?" in s else 0,
            sum(c.isupper() for c in s)/L, sum(c in "aeiou" for c in low)/L,
            sixnine, ultimate, is42, 1 if "!" in s else 0]
def predict(s):
    x=feats(s); h=[math.tanh(B1[j]+sum(x[i]*W1[i][j] for i in range(9))) for j in range(3)]
    z=[B2[k]+sum(h[j]*W2[j][k] for j in range(3)) for k in range(3)]
    mx=max(z); e=[math.exp(v-mx) for v in z]; p=[v/sum(e) for v in e]
    i=max(range(3), key=lambda k: p[k]); return LABELS[i], p[i]
BANNER="""SoNoM v3.0 - System One N-O Model
42 parameters | Loss 0.0034 | Accuracy 99.85%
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
