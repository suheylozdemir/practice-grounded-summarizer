from grounded_summarizer.nodes import quote_is_in_source

SOURCE = "She has no known medicine allergies.  She has used Allegra also.  She used that last summer."


def test_exact_quote_is_found():
    assert quote_is_in_source("She has no known medicine allergies", SOURCE)


def test_extra_spaces_do_not_matter():
    assert quote_is_in_source("She has used Allegra also. She used that last summer", SOURCE)


def test_changed_word_is_rejected():
    assert not quote_is_in_source("She has no known drug allergies", SOURCE)


def test_empty_quote_is_rejected():
    assert not quote_is_in_source("", SOURCE)