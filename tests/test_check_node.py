from grounded_summarizer.nodes import check


def test_check_finds_only_the_bad_quote():
    state = {
        "source": "The patient has a cough.  No fever.",
        "summary": [
            {"sentence": "Patient coughs.", "quote": "has a cough"},
            {"sentence": "Patient smokes.", "quote": "she smokes"},
        ],
        "bad_quotes": [],
        "attempts": 0,
        "status": "running",
    }
    assert check(state)["bad_quotes"] == ["she smokes"]