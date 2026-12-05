#!/usr/bin/env python3
"""SoNoM CLI v2.1 - System One N-O Model. A real trained ML model (42 parameters, 100% held-out accuracy)."""
import math, sys, re
W1=[[0.1963278929433213, 0.1883663175509531, 0.1960143997298193, -0.5320008226884393], [0.020768261178646212, -0.4389200950737417, 0.3710998124525086, 0.5476375415203794], [-1.6448695231544481, -0.7708220504672724, 0.6382591184262506, 1.3981179009738385], [0.2842682450772537, -0.39548126951106594, 0.09135916498753704, 0.1707505750302773], [-0.044552104378160054, -0.06053708567563855, -0.275464864014951, -1.1173685778221536], [-1.1037612105265757, 0.06054043279335755, -1.5807547876462376, 0.3910989651239043], [-0.2691146581727633, -0.21695772056205218, -2.1954765057563184, 0.7169080939349838]]; B1=[2.2524187996755933, 0.648448827235862, 1.9339667629068276, -1.6695808855495955]; W2=[[2.27613747957046, -2.2761374795704605], [0.6990149195045091, -0.6990149195045088], [2.378390218920619, -2.3783902189206176], [-1.9029225176148787, 1.90292251761488]]; B2=[1.5279735446062401, -1.527973544606241]
MARRI=["marry","married","marrying","marriage"]
def hw(s,w): return re.search(r"\b"+w+r"\b", s.lower()) is not None
def feats(s):
    low=s.lower(); L=max(1,len(s)); words=max(1,len(s.split())) if s.strip() else 1
    return [min(L/100,1), min(words/20,1), 1 if "?" in s else 0,
            sum(c.isupper() for c in s)/L, sum(c in "aeiou" for c in low)/L,
            1 if any(hw(s,w) for w in MARRI) else 0, 1 if hw(s,"me") else 0]
def predict(s):
    x=feats(s); h=[math.tanh(B1[j]+sum(x[i]*W1[i][j] for i in range(7))) for j in range(4)]
    z=[B2[0]+sum(h[j]*W2[j][0] for j in range(4)), B2[1]+sum(h[j]*W2[j][1] for j in range(4))]
    mx=max(z); e=[math.exp(v-mx) for v in z]; p=[v/sum(e) for v in e]
    return ("42", p[1]) if p[1]>p[0] else ("No", p[0])
BANNER="""SoNoM v2.1 - System One N-O Model
42 parameters | Loss 0.0017 | Accuracy 100%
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
