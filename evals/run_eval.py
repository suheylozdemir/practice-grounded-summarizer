import pandas as pd
from grounded_summarizer.graph import graph

df = pd.read_csv("data/mtsamples.csv")
df = df.dropna(subset=["transcription"])
df = df[df["transcription"].str.len() < 3000]
notes = df.sample(12, random_state=7)["transcription"].tolist()

first_pass = 0
after_retry = 0
failed = 0

for i, note in enumerate(notes, start=1):
    start = {
        "source": note,
        "summary": [],
        "bad_quotes": [],
        "attempts": 0,
        "status": "",
    }
    result = graph.invoke(start)

    if result["status"] == "failed":
        failed += 1
        for q in result["bad_quotes"]:
            print("   BULUNAMAYAN:", q)
    elif result["attempts"] == 1:
        first_pass += 1
    else:
        after_retry += 1

    print(i, result["status"], "deneme:", result["attempts"], "kotu alinti:", len(result["bad_quotes"]))

print()
print("ilk denemede gecen:", first_pass)
print("tekrar denemeyle gecen:", after_retry)
print("basarisiz:", failed)