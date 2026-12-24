"""Pure-Python document search core (no external deps), unit-testable."""
import math, os, re
from collections import Counter

def tokenize(text): return re.findall(r"[a-z0-9]+", text.lower())

class DocIndex:
    def __init__(self, folder):
        self.docs = {}
        for name in sorted(os.listdir(folder)):
            if name.endswith((".txt", ".md")):
                with open(os.path.join(folder, name), encoding="utf-8") as f:
                    self.docs[name] = f.read()
        self.tf = {n: Counter(tokenize(t)) for n, t in self.docs.items()}
        df = Counter()
        for c in self.tf.values(): df.update(c.keys())
        n = max(len(self.docs), 1)
        self.idf = {w: math.log((n + 1) / (d + 1)) + 1 for w, d in df.items()}

    def list_documents(self):
        return [{"name": n, "chars": len(t)} for n, t in self.docs.items()]

    def get_document(self, name):
        return self.docs.get(name, f"Document not found: {name}")

    def search(self, query, top_k=3):
        q = Counter(tokenize(query)); results = []
        for name, tf in self.tf.items():
            score = sum(q[w] * tf.get(w, 0) * self.idf.get(w, 1.0) for w in q)
            if score > 0:
                text = self.docs[name]
                pos = min([text.lower().find(w) for w in q if w in text.lower()] or [0])
                snippet = text[max(0, pos - 80):pos + 200].replace("\n", " ")
                results.append({"name": name, "score": round(score, 3), "snippet": snippet})
        return sorted(results, key=lambda r: -r["score"])[:top_k]
