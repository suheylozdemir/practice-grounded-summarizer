from typing import TypedDict
from langchain_openai import ChatOpenAI
from grounded_summarizer.state import SummaryItem


class SummaryAnswer(TypedDict):
    items: list[SummaryItem]


model = ChatOpenAI(model="gpt-5.4-mini")
model_structured = model.with_structured_output(SummaryAnswer)

def quote_is_in_source(quote, source):
    quote = " ".join(quote.split())
    source = " ".join(source.split())
    if not quote:
        return False
    return quote in source

def summarize(state):
    prompt = f"""Summarize the medical note below.
For every sentence of your summary, give the exact words from the note
that support it, copied letter by letter, in the field 'quote'.
Each quote must be ONE continuous piece of the note, at most one sentence long.
Never join pieces from different places in the note.

NOTE:
{state["source"]}"""

    if state["bad_quotes"]:
        prompt += f"""

Your previous answer used quotes that do NOT exist in the note:
{state["bad_quotes"]}
Write the summary again. Only use quotes copied exactly from the note.
If a sentence has no supporting quote in the note, leave that sentence out."""

    answer = model_structured.invoke(prompt)
    return {"summary": answer["items"], "attempts": state["attempts"] + 1}

def check(state):
    bad_quotes = []
    for item in state["summary"]:
        if not quote_is_in_source(item["quote"], state["source"]):
            bad_quotes.append(item["quote"])
    return {"bad_quotes": bad_quotes}