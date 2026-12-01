from typing import TypedDict


class SummaryItem(TypedDict):
    sentence: str
    quote: str


class State(TypedDict):
    source: str
    summary: list[SummaryItem]
    bad_quotes: list[str]
    attempts: int
    status: str