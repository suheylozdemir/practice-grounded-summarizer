from grounded_summarizer.nodes import summarize, check

state = {
    "source": "The patient has a cough.  No fever.  She has used Allegra also.",
    "summary": [],
    "bad_quotes": ["she smokes"],
    "attempts": 1,
    "status": "",
}

state.update(summarize(state))
state.update(check(state))

print("deneme sayisi:", state["attempts"])
print("bulunamayan alintilar:", state["bad_quotes"])
for item in state["summary"]:
    print(item["sentence"], "|", item["quote"])