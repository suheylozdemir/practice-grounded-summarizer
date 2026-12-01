from grounded_summarizer.graph import graph

start = {
    "source": "The patient has a cough.  No fever.  She has used Allegra also.",
    "summary": [],
    "bad_quotes": [],
    "attempts": 0,
    "status": "",
}

result = graph.invoke(start)

print("durum:", result["status"])
print("deneme sayisi:", result["attempts"])
print("bulunamayan alintilar:", result["bad_quotes"])
for item in result["summary"]:
    print(item["sentence"], "|", item["quote"])