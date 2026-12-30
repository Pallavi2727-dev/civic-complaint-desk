import re
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

HIGH = ["accident", "danger", "open manhole", "wire", "injur",
        "urgent", "shock", "flood", "hospital", "school"]
MEDIUM = ["overflow", "block", "not working", "smell", "broken",
          "pothole", "stagnant", "not collected", "not cleared",
          "no light", "no street light", "no streetlight"]
def clean(text):
    # lowercase chesi, letters kaanivi teesesthundi
    return re.sub(r"[^a-z\s]", " ", text.lower())

def train():
    df = pd.read_csv("complaints.csv")
    model = make_pipeline(
        TfidfVectorizer(preprocessor=clean, stop_words="english",
                        ngram_range=(1, 2)),
        LogisticRegression(C=10, max_iter=1000),
    )
    return model.fit(df["text"], df["category"])

def priority(text):
    t = text.lower()
    if any(word in t for word in HIGH):
        return "High"
    if any(word in t for word in MEDIUM):
        return "Medium"
    return "Low"

# test kosam
if __name__ == "__main__":
    model = train()
    tests = ["huge pothole causing accident",
             "garbage heap not cleared",
             "sewage overflowing"]
    for t in tests:
        print(t, "->", model.predict([t])[0], "|", priority(t))