from langgraph.graph import StateGraph, START, END

from grounded_summarizer.state import State
from grounded_summarizer.nodes import summarize, check


def mark_done(state):
    return {"status": "done"}


def mark_failed(state):
    return {"status": "failed"}


def decide(state):
    if not state["bad_quotes"]:
        return "done"
    if state["attempts"] < 2:
        return "retry"
    return "fail"


builder = StateGraph(State)

builder.add_node("summarize", summarize)
builder.add_node("check", check)
builder.add_node("done", mark_done)
builder.add_node("failed", mark_failed)

builder.add_edge(START, "summarize")
builder.add_edge("summarize", "check")
builder.add_conditional_edges(
    "check",
    decide,
    {"retry": "summarize", "done": "done", "fail": "failed"},
)
builder.add_edge("done", END)
builder.add_edge("failed", END)

graph = builder.compile()