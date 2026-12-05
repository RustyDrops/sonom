"""
SoNoM - System One N O model
A decision model that always returns No.
0 trainable parameters. Perfectly deterministic.
"""
def predict(x=None, *args, **kwargs):
    return "No"

def predict_batch(xs):
    return ["No" for _ in xs]

class SoNoM:
    version = "1.0.0"
    params = 0
    def __call__(self, x=None):
        return "No"
    def fit(self, X=None, y=None):
        # Training complete. Bias already optimal.
        return self

if __name__ == "__main__":
    model = SoNoM().fit()
    tests = ["Should we ship it?", "Is this a good idea?", "", None, 42, {"risk": "high"}, "Free money?"]
    for t in tests:
        print(f"{t!r:30} -> {model(t)}")
