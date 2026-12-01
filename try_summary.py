from typing import TypedDict
from langchain_openai import ChatOpenAI
from grounded_summarizer.state import SummaryItem


class SummaryAnswer(TypedDict):
    items: list[SummaryItem]


NOTE = "The patient has a cough.  No fever.  She has used Allegra also."

model = ChatOpenAI(model="gpt-5.4-mini")
model_structured = model.with_structured_output(SummaryAnswer)

prompt = f"""Summarize the medical note below.
For every sentence of your summary, give the exact words from the note
that support it, copied letter by letter, in the field 'quote'.

NOTE:
{NOTE}"""

answer = model_structured.invoke(prompt)
for item in answer["items"]:
    print(item["sentence"], "|", item["quote"])